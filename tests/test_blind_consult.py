from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "blind-consult.py"


class BlindConsultTests(unittest.TestCase):
    def _run(self, *args: str, env_overrides: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
        env = dict(os.environ)
        env["BLIND_CONSULT_HOST"] = "nonexistent-blind-host-for-unit-test.invalid"
        if env_overrides:
            env.update(env_overrides)
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            env=env,
            capture_output=True,
            text=True,
            timeout=15,
        )

    def test_blocks_private_domain_before_ssh(self) -> None:
        proc = self._run("--mode", "plan", "--prompt", "Inspect https://corp.example.com/rfc/123")
        self.assertEqual(proc.returncode, 2)
        self.assertIn("BLOCKED_LEAK_GUARD", proc.stderr)
        self.assertIn("private_domain", proc.stderr)

    def test_blocks_private_storage_path_before_ssh(self) -> None:
        proc = self._run("--mode", "plan", "--prompt", "Read /mnt/internal-fs/checkpoints/step10")
        self.assertEqual(proc.returncode, 2)
        self.assertIn("private_storage", proc.stderr)

    def test_blocks_secret_tokens_and_redacts_output(self) -> None:
        fake_secret = "sk-ant-oat01-secretvalue9876543210"
        proc = self._run("--mode", "plan", "--prompt", f"Use key {fake_secret}")
        self.assertEqual(proc.returncode, 2)
        self.assertIn("<REDACTED>", proc.stderr)
        self.assertNotIn("secretvalue9876543210", proc.stderr)

    def test_blocks_custom_env_regex(self) -> None:
        proc = self._run(
            "--mode",
            "arbiter",
            "--prompt",
            "Check ProjectCodenameX failure logs",
            env_overrides={"BLIND_CONSULT_BLOCK_REGEX": r"ProjectCodenameX"},
        )
        self.assertEqual(proc.returncode, 2)
        self.assertIn("custom_block_regex", proc.stderr)

    def test_blocks_oversized_payload(self) -> None:
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as tf:
            tf.write("A" * 130_000)
            tmp_path = tf.name
        try:
            proc = self._run("--mode", "raw", "--prompt", "review", "--context-file", tmp_path)
            self.assertEqual(proc.returncode, 1)
            self.assertIn("INVALID_INPUT", proc.stderr)
        finally:
            Path(tmp_path).unlink(missing_ok=True)

    def test_graceful_fallback_when_host_offline(self) -> None:
        proc = self._run("--mode", "plan", "--prompt", "Design a clean Megatron PP2 benchmark.")
        self.assertEqual(proc.returncode, 10)
        self.assertIn("STATUS=FALLBACK_OFFLINE", proc.stderr)

    def test_check_flag_returns_offline_code(self) -> None:
        proc = self._run("--check")
        self.assertEqual(proc.returncode, 10)
        self.assertTrue(proc.stdout.startswith("UNAVAILABLE:"))


if __name__ == "__main__":
    unittest.main()
