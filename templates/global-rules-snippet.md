# Global Collaboration Rules Snippet

> Drop this concise snippet into your global agent instructions (`GEMINI.md`, `CLAUDE.md`, or `AGENTS.md`) and adjust paths to match your setup.

- **Multi-Agent Engineering Protocol (`multi-agent-collab`)**:
  For multi-step engineering, distributed systems, or research validation tasks, load `skills/multi-agent-collab/SKILL.md` first and enforce P0/P1 tiered review blocking, max-2-round convergence cap, tiered executor reasoning effort (`high` routine / `max` core & safety-critical), mechanical ratchet tests on every corrected bug, and whole-class sweep on omissions.
  0. **Optional Blind Second-Brain (`blind-consult.py`, default ON with graceful fallback)**: Invoke ONLY at (1) major architecture/design blind dual-draft (`--mode plan`, never feed the hub's draft), (2) paper/doc critique (`--mode paper`), or (3) hard bug arbitration (`--mode arbiter`). Never send private company code, internal paths, codenames, or credentials. On offline/timeout/429 (exit `10/11/12`), gracefully degrade to dual-model mode and log status in the decision board.
  1. **`Co-Pilot` (Default)**: Align direction in 3–5 lines before heavy design; begin every review/update with a `<= 15`-line **Transparent Decision Board** (exact files/lines, every autonomous decision/tradeoff/P1 item/L1 auto-heal/blind-merge rationale, and Ask-First List decisions); halt after each step.
  2. **`Autopilot` (Explicit Opt-In Only)**: Require an approved 1-page Pre-Authorization Sheet locking allowed/forbidden compute, budget/deadline caps, conditional unlock chain, iteration cap, and immutable safety red lines; verify clean resource release and deliver a 1-page Return Brief on exit.
- **Human Mastery Gate (Anti-Hollowing, Default ON)**:
  Before handing off designs or reviews touching core distributed engines, kernels, schedulers, or algorithms, attach a non-blocking **Human Mastery Gate**: (1) 1–2 exact source anchors (`<= 200` lines total), (2) 1 whiteboard sketch/math prompt, and (3) 3 reviewer/maintainer-level questions (no spoilers). Auto-exempt routine ops, CI, and boilerplate configs.
- **Feynman Explainer (Default ON)**:
  When explaining unfamiliar systems or frameworks, follow `skills/feynman-explainer/SKILL.md`: context & pain point first → 1 concrete example end-to-end → single-track `<= 6`-node plain-verb flow → 10–25 critical lines with inline annotations → two-beat interaction (confirm comprehension before asking hard questions).
