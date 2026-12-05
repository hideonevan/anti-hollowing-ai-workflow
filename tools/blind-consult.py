#!/usr/bin/env python3
"""
blind-consult.py — Privacy-guarded, graceful-fallback CLI to consult an
independent second-brain model in-place over SSH (zero token copy).

Exit codes:
  0  = OK / AVAILABLE
  1  = INVALID_INPUT / PAYLOAD_TOO_LARGE
  2  = BLOCKED_LEAK_GUARD (sanitize sensitive terms before retrying)
  10 = FALLBACK_OFFLINE (remote host unreachable / asleep / SSH error)
  11 = FALLBACK_RATE_LIMITED (quota or 429 — gracefully degrade to dual-model)
  12 = FALLBACK_TIMEOUT (remote inference exceeded --timeout)

Environment variables:
  BLIND_CONSULT_HOST         SSH host alias (default: "second-mac")
  BLIND_CONSULT_REMOTE_BIN   Remote CLI binary name (default: "claude")
  BLIND_CONSULT_BLOCK_REGEX  Optional extra pipe-separated regex to block locally
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import time
from pathlib import Path

DEFAULT_HOST = "second-mac"
DEFAULT_REMOTE_BIN = "claude"
MAX_PAYLOAD_BYTES = 120_000

# Baseline local privacy/leak guard patterns. Extend via BLIND_CONSULT_BLOCK_REGEX
# or edit directly for your organization's internal domains, paths, and codenames.
BASE_FORBIDDEN_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("private_domain", re.compile(r"(?:corp\.example\.com|internal\.git|intranet\.local)", re.I)),
    ("private_storage", re.compile(r"(?:/mnt/internal-fs|/mnt/corp-data)", re.I)),
    (
        "secret_token",
        re.compile(
            r"(?:sk-ant-[A-Za-z0-9_-]{10,}|sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{20,}|glpat-[A-Za-z0-9_-]{15,}|BEGIN [A-Z ]*PRIVATE KEY)"
        ),
    ),
]

MODE_PREAMBLES: dict[str, str] = {
    "plan": (
        "You are an independent Principal Systems Architect performing a BLIND review.\n"
        "Respond strictly from the user's original goal and objective constraints below:\n"
        "1. Identify the top 2–3 hidden traps or unexamined assumptions.\n"
        "2. Propose your optimal design and key tradeoffs (compare alternatives if close).\n"
        "3. Tag every unverified assumption explicitly as [ASSUMPTION].\n"
        "4. Be concise and direct.\n\n"
    ),
    "paper": (
        "You are a rigorous systems conference (SOSP/OSDI/ATC) reviewer and technical editor.\n"
        "1. List logical jumps, overclaims, notation drift, or likely reviewer attacks.\n"
        "2. Provide 2–3 sharper rewrite candidates for critical passages with tradeoffs.\n"
        "3. Never fabricate numbers or experimental claims.\n\n"
    ),
    "arbiter": (
        "You are an independent red-team debugging arbiter.\n"
        "1. Challenge the current hypothesis most likely to suffer from tunnel vision.\n"
        "2. Rank the Top-3 root causes by likelihood.\n"
        "3. Design 1 minimal, low-cost experiment that cleanly falsifies/confirms #1.\n"
        "4. Tag unverified assumptions explicitly as [ASSUMPTION].\n\n"
    ),
}

RATE_LIMIT_RE = re.compile(
    r"(?:rate[ _-]?limit|429|usage limit|too many requests|overloaded|credit balance|quota|unauthorized|401|authentication_error|limit reached|hit your limit)",
    re.I,
)


def log_status(status: str, elapsed: float, detail: str = "") -> None:
    msg = f"[blind-consult] STATUS={status} elapsed={elapsed:.1f}s"
    if detail:
        msg += f" detail={detail}"
    print(msg, file=sys.stderr)


def compile_forbidden_patterns() -> list[tuple[str, re.Pattern[str]]]:
    patterns = list(BASE_FORBIDDEN_PATTERNS)
    extra = os.environ.get("BLIND_CONSULT_BLOCK_REGEX", "").strip()
    if extra:
        patterns.append(("custom_block_regex", re.compile(extra, re.I)))
    return patterns


def scan_for_leaks(text: str) -> list[tuple[str, str]]:
    hits: list[tuple[str, str]] = []
    for name, pat in compile_forbidden_patterns():
        m = pat.search(text)
        if m:
            snippet = m.group(0)
            if name == "secret_token":
                snippet = snippet[:10] + "...<REDACTED>"
            hits.append((name, snippet))
    return hits


def ssh_base_cmd(host: str, connect_timeout: int = 3) -> list[str]:
    return [
        "ssh",
        "-o", "BatchMode=yes",
        "-o", f"ConnectTimeout={connect_timeout}",
        "-o", "ServerAliveInterval=15",
        "-o", "ServerAliveCountMax=3",
        "-o", "LogLevel=ERROR",
        host,
    ]


def probe_remote(host: str, remote_bin: str) -> tuple[bool, str]:
    remote_check = f"zsh -lc 'command -v {remote_bin} >/dev/null 2>&1 || exit 21'"
    try:
        proc = subprocess.run(
            ssh_base_cmd(host, connect_timeout=3) + [remote_check],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=8,
        )
    except subprocess.TimeoutExpired:
        return False, "ssh_probe_timeout"
    except OSError as exc:
        return False, f"ssh_os_error:{exc}"

    if proc.returncode == 0:
        return True, "ok"
    if proc.returncode == 21:
        return False, f"remote_cli_missing:{remote_bin}"
    err = (proc.stderr or "").strip().splitlines()
    return False, err[-1][:120] if err else f"ssh_rc_{proc.returncode}"


def build_payload(args: argparse.Namespace) -> str:
    parts: list[str] = []
    if args.mode in MODE_PREAMBLES:
        parts.append(MODE_PREAMBLES[args.mode])

    if args.prompt_file:
        parts.append(Path(args.prompt_file).read_text(encoding="utf-8"))
    elif args.prompt:
        parts.append(args.prompt)
    elif not sys.stdin.isatty():
        parts.append(sys.stdin.read())
    else:
        raise ValueError("Provide --prompt, --prompt-file, or stdin.")

    for cf in args.context_file or []:
        p = Path(cf)
        content = p.read_text(encoding="utf-8")
        parts.append(f"\n\n--- Context File: {p.name} ---\n{content}")

    payload = "".join(parts)
    if len(payload.encode("utf-8")) > MAX_PAYLOAD_BYTES:
        raise ValueError(
            f"Payload size ({len(payload.encode('utf-8'))} B) exceeds cap ({MAX_PAYLOAD_BYTES} B)."
        )
    return payload


def run_consult(host: str, remote_bin: str, payload: str, timeout: int, model: str | None) -> tuple[int, str, str]:
    model_flag = f' --model "{model}"' if model else ""
    remote_script = (
        'zsh -lc \'set -euo pipefail; '
        'TMP=$(mktemp /tmp/blind-consult-XXXXXX.txt); '
        'trap "rm -f \\"$TMP\\"" EXIT; '
        'cat > "$TMP"; '
        'cd /tmp; '
        f'{remote_bin} -p{model_flag} --output-format text "$(cat "$TMP")" < /dev/null\''
    )
    try:
        proc = subprocess.run(
            ssh_base_cmd(host, connect_timeout=4) + [remote_script],
            input=payload,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        return proc.returncode, proc.stdout, proc.stderr
    except subprocess.TimeoutExpired:
        return 124, "", "consult_timeout"
    except OSError as exc:
        return 255, "", f"ssh_os_error:{exc}"


def main() -> int:
    t0 = time.monotonic()
    parser = argparse.ArgumentParser(
        description="Privacy-guarded graceful-fallback blind consultation CLI over SSH."
    )
    parser.add_argument("--check", action="store_true", help="Run a fast 3s reachability probe only.")
    parser.add_argument("--mode", choices=["plan", "paper", "arbiter", "raw"], default="plan")
    parser.add_argument("--prompt", type=str, help="Inline prompt text.")
    parser.add_argument("--prompt-file", type=str, help="Read prompt text from file.")
    parser.add_argument("--context-file", action="append", help="Optional sanitized context file(s).")
    parser.add_argument("--model", type=str, default=None, help="Optional remote model alias.")
    parser.add_argument("--timeout", type=int, default=180, help="Hard timeout in seconds (default 180).")
    parser.add_argument("--out", type=str, help="Optional file path to save response.")
    args = parser.parse_args()

    host = os.environ.get("BLIND_CONSULT_HOST", DEFAULT_HOST)
    remote_bin = os.environ.get("BLIND_CONSULT_REMOTE_BIN", DEFAULT_REMOTE_BIN)

    if args.check:
        ok, reason = probe_remote(host, remote_bin)
        elapsed = time.monotonic() - t0
        if ok:
            log_status("AVAILABLE", elapsed)
            print("AVAILABLE")
            return 0
        log_status("FALLBACK_OFFLINE", elapsed, reason)
        print(f"UNAVAILABLE:{reason}")
        return 10

    try:
        payload = build_payload(args)
    except Exception as exc:
        log_status("INVALID_INPUT", time.monotonic() - t0, str(exc))
        return 1

    leaks = scan_for_leaks(payload)
    if leaks:
        summary = ", ".join(f"{k}={v}" for k, v in leaks)
        log_status("BLOCKED_LEAK_GUARD", time.monotonic() - t0, summary)
        print(
            f"BLOCKED_LEAK_GUARD: Matched {summary}. Sanitize input before retrying.",
            file=sys.stderr,
        )
        return 2

    ok, reason = probe_remote(host, remote_bin)
    if not ok:
        log_status("FALLBACK_OFFLINE", time.monotonic() - t0, reason)
        return 10

    rc, stdout, stderr = run_consult(host, remote_bin, payload, timeout=args.timeout, model=args.model)
    elapsed = time.monotonic() - t0
    combined = f"{stdout}\n{stderr}"

    if rc == 124:
        log_status("FALLBACK_TIMEOUT", elapsed, f"exceeded_{args.timeout}s")
        return 12
    if rc == 255:
        log_status("FALLBACK_OFFLINE", elapsed, stderr.strip()[:120] or "ssh_disconnected")
        return 10
    if RATE_LIMIT_RE.search(combined) and (rc != 0 or len(stdout.strip()) < 200):
        log_status("FALLBACK_RATE_LIMITED", elapsed, (stderr or stdout).strip()[:160])
        return 11
    if rc != 0 or not stdout.strip():
        log_status("FALLBACK_OFFLINE", elapsed, f"remote_rc={rc}:{(stderr or stdout).strip()[:140]}")
        return 10

    out_text = stdout.strip()
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(out_text + "\n", encoding="utf-8")

    log_status("OK", elapsed, f"chars={len(out_text)}")
    print(out_text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
