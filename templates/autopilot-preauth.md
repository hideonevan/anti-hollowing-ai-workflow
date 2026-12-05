# Unattended Autopilot Pre-Authorization Sheet

> Fill and explicitly approve this 1-page contract before enabling unattended / overnight `Autopilot` mode.

- **Execution Window**: `YYYY-MM-DD HH:MM` → `YYYY-MM-DD HH:MM` *(Hard return deadline)*
- **Allowed Compute (Explicit Allowlist)**: `<node / pod / partition IDs>`
- **Forbidden Compute (Hard Denylist)**: `<colleague / shared / production nodes — enforced by physical harness>`
- **Hard Compute & Time Budget**:
  - Total budget cap: `<= <N> GPU·h`
  - Single-run watchdog timeout: `<= <M> min`
- **Target Execution Chain & Conditional Unlocks**:
  1. **Stage A**: `<task description>` → persist raw metrics & summary immediately upon arm completion.
  2. **Stage B (Conditional)**: Unlock ONLY IF Stage A passes `<exact quantitative gate>`.
  3. **Stage C (Optional)**: Unlock ONLY IF remaining budget `>= <K> GPU·h` and `>= 60 min` before hard deadline.
- **Auto-Iteration Cap**:
  - Max `<= 3` Class L1 self-heal attempts per distinct peripheral error (logged to `evidence/auto_heals.json`).
  - Max `<= 8` total autonomous dispatches across the entire away window.
- **Immutable Red Lines (Instant Class L2 Hard Stop)**:
  - NEVER release/terminate cluster reservations or kill container `PID 1`.
  - NEVER `git push`, auto-merge PRs, or edit unauthorized production repositories.
  - NEVER delete existing checkpoints or loosen numerical/fairness gates.
  - ALWAYS verify clean GPU/process release and restore baseline idle/keepalive health upon completion or any stop.
- **Return Deliverable**: 1-page Return Brief summarizing key metrics, `GPU·h` spent, cleanup receipt, all `auto_heals.json` entries, and open decisions.
