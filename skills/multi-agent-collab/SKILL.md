---
name: multi-agent-collab
description: >-
  Tri-model / Dual-agent Architect-Executor collaboration protocol over a shared
  project directory, combining a stable Architect Hub, a rigorous Executor, and an
  optional blind second-brain consultant (default ON with graceful degradation).
  Designed for systems engineering, distributed ML/AI-Infra, and research
  validation without sacrificing human mastery.
---

# Multi-Agent Engineering Collaboration Protocol

Mount this skill in **both** your Architect Hub and your Executor from a single source of truth (e.g., via symlink) so both agents obey the exact same file contract, state machine, and verification gates.

Document templates live in [references/templates.md](./references/templates.md).

---

## 1. Shared Project Directory Contract

Every multi-step project owns one self-contained directory `<PROJECT_DIR>` isolated from production/frozen baselines:

```text
<PROJECT_DIR>/
├── 00_PROJECT_CONTEXT.md        # Master brief: goals, architecture, invariants (Architect-owned)
├── PROGRESS.md                  # Live status board & verified numbers ledger (co-maintained)
├── phases/
│   └── phase<N>_<slug>/
│       ├── DESIGN.md            # Step 1: Architect's design & acceptance criteria
│       ├── EXEC_PLAN.md         # Step 2: Executor's read-only grounded execution plan
│       ├── REVIEW.md            # Step 3: Architect's review verdict (APPROVED / CHANGES_REQUESTED)
│       ├── RESULTS.md           # Step 4: Executor's 5-line executive summary + structured evidence
│       └── evidence/            # Immutable raw JSON, logs, SHAs, profiles, auto_heals.json
└── src/                         # Optional isolated prototypes / analysis scripts
```

---

## 2. Five-Step State Machine

1. **Context Sync + Design (Architect Hub)**
   - Create or update `00_PROJECT_CONTEXT.md` so the Executor never depends on chat history.
   - Write `phases/phase<N>_<slug>/DESIGN.md` (`Status: READY_FOR_EXEC_PLAN`) covering objectives, math/system invariants, fair comparison baselines, quantitative acceptance gates, and stop/pivot criteria.
   - Explicitly note: `DESIGN.md` is a design specification, **not** resource or compute authorization.

2. **Grounded Execution Plan (Executor)**
   - Read `00_PROJECT_CONTEXT.md`, `PROGRESS.md`, and `DESIGN.md` first.
   - Perform **read-only** grounding against live repositories, data, and hardware.
   - Write `phases/phase<N>_<slug>/EXEC_PLAN.md` (`Status: READY_FOR_REVIEW`) with exact files/SHAs, concrete commands, isolation strategy, test plan, resource checklist, rollback plan, and **Core Source Reading Anchors (`<= 200` lines)** whenever modifying core system internals.
   - **HARD STOP**: Never execute mutations, compute jobs, or pushes until Step 3 yields `APPROVED` and Step 4 obtains explicit human resource authorization.

3. **Plan Review (Architect Hub)**
   - Audit `EXEC_PLAN.md` against `DESIGN.md` across five axes: invariants, baseline/denominator fairness, hidden side effects, resource isolation, and gate completeness.
   - Write `REVIEW.md` (`APPROVED`, `APPROVED_WITH_CONDITIONS`, or `CHANGES_REQUESTED`) applying **P0/P1 Tiered Blocking** and the **Max-2-Round Cap** (§3.2).

4. **Authorized Execution & Evidence Delivery (Human + Executor)**
   - Confirm explicit human approval for compute allocation, shared-storage mutations, or `git push` / PR actions.
   - Execute per `EXEC_PLAN.md`, applying **Class L1 Self-Heal vs. Class L2 Hard Stop** (§3.1).
   - Write `RESULTS.md` (`COMPLETED` / `PARTIAL` / `BLOCKED`) starting with a **5-line plain-language summary** (folding SHAs and ops telemetry into the appendix). Archive raw artifacts under `evidence/`.
   - Update `PROGRESS.md` with freshly verified facts only.

5. **Audit & Synthesis (Architect Hub)**
   - Inspect raw files in `evidence/` (never trust summaries blindly), update `PROGRESS.md`, and present the **Transparent Decision Board** (§4).

---

## 3. Hard Invariants, Blind Consultation & Guardrails

### 3.0 Optional Blind Second-Brain Mode (Default ON + Graceful Degradation)
- **Stable Spine**: Your reliable primary hub always owns context and human interaction; your rigorous executor always owns implementation and cluster execution.
- **3 High-Leverage Trigger Gates ONLY**:
  1. **Major `DESIGN.md` / Architecture Blind Dual-Draft (`--mode plan`)**: Send ONLY the user's raw goal + sanitized objective constraints — **NEVER feed the hub's own draft or preference**. Require `[ASSUMPTION]` tagging on unverified claims. Verify all points against live code/data and report **Consensus / Adopted / Rejected (+ reason) / Open Tradeoffs** in the Transparent Decision Board.
  2. **Paper / Technical Doc Critique (`--mode paper`)**: Independent reviewer critique and rewrite options; cross-check all numbers against disk evidence.
  3. **Hard Bug / Deadlock Red-Team Arbitration (`--mode arbiter`)**: Send sanitized minimal symptoms/logs to break tunnel vision.
- **Privacy & Graceful Degradation**: Run a local privacy/leak preflight BEFORE sending any network request (blocking private domains, internal paths, codenames, and credentials). If the consultant is offline, timed out, or rate-limited (`429`), **gracefully degrade** to dual-model mode with zero error and disclose the status in one line of the Transparent Decision Board. Never attempt to bypass rate limits.

### 3.1 Class L1 (Self-Heal) vs. Class L2 (Hard Stop) & Ratchet Rule
- **Class L1 — Peripheral Glitch (MUST self-heal in place, max 3 tries per distinct issue, log to `evidence/auto_heals.json`)**:
  - Strictly scoped to isolated experiment directories, launcher/wrapper scripts, and offline validators (ZERO edits to locked production repos, ZERO changes to scientific hyperparameters/metrics).
  - Examples: free port collisions, Unix socket path truncation, missing standard NIC/env vars, run-tag formatting, offline metadata stubs.
- **Class L2 — True Hard Stop (MUST restore compute/resources immediately and halt for human adjudication)**:
  1. Cluster/safety red lines (reservation release risk, PID 1 risk, unauthorized node touch, fatal OOM/hardware errors, disk full);
  2. Required changes to model, dataset, hyperparameters, comparison baselines, or failed numerical gates;
  3. Root-cause fix requires editing an unauthorized production repo or exceeding approved compute/time budget;
  4. Same Class L1 issue still fails after **3** self-heal attempts.
- **Ratchet Rule (Mechanical Lock-In)**:
  - Whenever a human correction, review rejection, or genuine Class L2 code/harness bug is fixed, **lock the root cause into a mechanical check in the SAME fix/PR** (regression unit test, schema/type guard, or physical command harness rule). Never rely solely on prose reminders.

### 3.2 Lean Harness, Two-Tier Blocking, 2-Round Cap & Effort Tiering
- **Lean Harness**: Reuse minimal proven lease/cleanup primitives. Do NOT invent bloated multi-hundred-line custom state machines or synthetic virtual drills that add more failure surface than the experiment itself.
- **Two-Tier Review Blocking**:
  - **P0 Blocking (halts approval/merge)**: safety red lines, data/state corruption, numerical/metric invalidity, concrete reproducible crashes/deadlocks, or broken core invariants.
  - **P1 Non-Blocking (logged transparently & proceeds)**: style, naming, minor refactors, or deferred optimizations.
- **Max-2-Round Convergence Cap**: At most **2** review ping-pong rounds on the same issue; if still unresolved after Round 2, stop looping and surface both sides' evidence in the Transparent Decision Board for human adjudication.
- **Reasoning Effort Tiering**:
  - **`high` (default)**: routine engineering, packaging, CI/tests, configs, log inspection;
  - **`max` (escalated)**: core kernels, distributed communication/concurrency debugging, safety-critical cluster guards, and paper proofs / evaluation fairness audits.

### 3.3 Operating Modes: `Co-Pilot` (Default) vs. `Autopilot` (Explicit Opt-In)
1. **`Co-Pilot` (Default)**:
   - Align direction in **3–5 plain-language lines** (*pain point + 2–3 options/tradeoffs + recommendation*) before authoring heavy designs.
   - Always halt after the current step and present the **Transparent Decision Board**; never auto-advance silently.
2. **`Autopilot` (Explicit Opt-In for Unattended / Overnight Runs)**:
   - Requires explicit human sign-off on a **1-page Pre-Authorization Sheet** locking: (1) allowed vs. forbidden nodes, (2) hard compute/time budget, (3) conditional unlock chain, (4) max auto-iteration cap, (5) immutable red lines (no releasing reservations, no `git push`/auto-merge, no deleting checkpoints, no altering scientific gates).
   - On completion, budget cap, or any Class L2 stop: verify clean resource release and deliver a **1-page Return Brief**.

### 3.4 High-Signal Delivery & Anti-Hollowing Invariants
- **Ask-First List**: Explicit human approval is ALWAYS required before deleting data, stopping shared services/reservations, committing large compute budgets, sending external messages/PRs/`git push`, pivoting research/product direction, or rotating keys/permissions.
- **Whole-Class Fix & Clean Replacement**: When one missed occurrence is spotted, grep and fix all parallel occurrences in one pass; replace superseded logic cleanly instead of accumulating dead toggles.
- **Freshly Verified Facts Only**: Conclusions first; every number, date, and cluster status must be verified in the current turn. Never mix incompatible measurement scopes.
- **Zero Black-Box Rule**: Never hide engineering decisions behind an executive summary. Precisely report every autonomous decision, file/line touched, tradeoff, and L1 auto-heal so the human continuously builds first-principles mastery.

---

## 4. Mandatory `Co-Pilot` Output Structure

1. **`Transparent Decision Board` (`<= 15` lines at top)**:
   - **Actions taken**: exact files/lines edited or experiments run (conclusions & verified numbers first);
   - **Autonomous decisions & self-heals**: every assumption, tradeoff, P1 non-blocking item, blind-review merge choice (or graceful fallback status), and L1 entry from `evidence/auto_heals.json`;
   - **Open decisions**: concrete next-step choices for the human.
2. **`Human Mastery Gate` (default on for core system/kernel/distributed phases; auto-exempt routine ops/CI/configs)**:
   - **Core source anchors**: 1–2 exact files + line ranges (`<= 200` lines total);
   - **Whiteboard sketch prompt**: 1 sentence naming the tensor shape, collective comm, or memory ledger worth sketching by hand;
   - **3 hard questions**: SOSP reviewer / upstream maintainer perspective (no spoilers; optional and non-blocking).
3. **Structured Handoff Box** naming `<PROJECT_DIR>`, required read files, current status, exact next action, and explicit L1/L2 boundaries.
