# Document Templates for `multi-agent-collab`

Keep sections concrete and omit empty boilerplate.

---

## 1. `00_PROJECT_CONTEXT.md`

```markdown
# <Project Title> — Master Context

> Owner: Architect Hub | Executor: Rigorous Executor | Last Updated: YYYY-MM-DD

## 1. Background & Ultimate Goal
- Target outcome / venue / deadline / quantitative success bar.

## 2. Core Problem & Prior Art
- What exists today, exact limitations, and our differentiation.

## 3. System Architecture & Non-Negotiable Invariants
- Core abstractions, mathematical/numerical invariants, and hard constraints.

## 4. Roadmap & Milestones
- Phase 0..N table with clear exit criteria.

## 5. Workspace, Compute & Governance Constraints
- Allowed vs. forbidden paths/branches/nodes, compute authorization rules.
```

---

## 2. `PROGRESS.md`

```markdown
# Progress & Verified Ledger

| Phase | Slug | Status | Design | Exec Plan | Review | Results | Key Takeaway |
|---|---|---|---|---|---|---|---|
| 0 | `phase0_bootstrap` | `READY_FOR_EXEC_PLAN` | [DESIGN.md](./phases/phase0_bootstrap/DESIGN.md) | — | — | — | ... |

## Verified Facts & Numbers Ledger
- `[YYYY-MM-DD | Phase X | evidence/<file>]` Exact metric, denominator, scope, commit/file SHA.

## Open Decisions / Blockers
- ...
```

---

## 3. `phases/phase<N>_<slug>/DESIGN.md`

```markdown
# Phase <N>: <Title> — Design Specification

- **Status**: `READY_FOR_EXEC_PLAN`
- **Author**: Architect Hub
- **Date**: YYYY-MM-DD
- **Context Sync**: `../../00_PROJECT_CONTEXT.md`
- **Authorization Note**: Design specification only; does not authorize compute allocation, job submission, or git push.

## 1. Objective & Questions
- Exact technical questions this phase must answer.

## 2. Technical Design & Invariants
- Algorithms, interfaces, equations, and numerical/system invariants.

## 3. Tasks & Fair Baselines
- Numbered tasks (`P<N>-A`, `P<N>-B`, ...), each with exact inputs, comparison baselines, metrics, and required raw files under `evidence/`.

## 4. Acceptance Gates & Stop/Pivot Criteria
- Quantitative thresholds that define PASS vs. PIVOT.

## 5. Out of Scope / Locked Constraints
- What the Executor must NOT touch.
```

---

## 4. `phases/phase<N>_<slug>/EXEC_PLAN.md`

```markdown
# Phase <N>: <Title> — Execution Plan

- **Status**: `READY_FOR_REVIEW`
- **Author**: Executor
- **Date**: YYYY-MM-DD
- **Implements**: `./DESIGN.md`

## 1. Read-Only Codebase & Environment Grounding
- Repo path, commit SHA, dirty status, target datasets, hardware status.
- **Core Source Reading Anchors (<= 200 lines)** *(for core system phases)*: exact file paths + line ranges for human mastery review.

## 2. Concrete Step-by-Step Plan
- Files to create/modify, commands to run, isolation strategy, expected files under `evidence/`.

## 3. Verification & Measurement Protocol
- Unit/regression tests, warmup vs. measured steps, profiler separation, numerical error checks.

## 4. Resource Checklist & Rollback Plan (Requires Human Authorization)
- Compute needed, estimated wall-time, cleanup & restoration verification steps.

## 5. Risks, Gaps & Questions for Review
- Any design assumptions that conflicted with live code/environment.
```

---

## 5. `phases/phase<N>_<slug>/REVIEW.md`

```markdown
# Phase <N>: <Title> — Plan Review

- **Status**: `APPROVED` | `APPROVED_WITH_CONDITIONS` | `CHANGES_REQUESTED`
- **Reviewer**: Architect Hub
- **Date**: YYYY-MM-DD
- **Review Round**: 1 / 2 (max 2 rounds before human escalation)

## 1. Verdict Summary
- Short decision and rationale.

## 2. P0 Blocking Issues (if `CHANGES_REQUESTED`)
1. ...

## 3. P1 Non-Blocking Notes (Logged Transparently, Does Not Block)
1. ...

## 4. Authorized L1 Self-Heal Scope & L2 Hard Stops
- **L1 Self-Heal** (max 3 retries/issue, log to `evidence/auto_heals.json`): isolated launcher/port/path/env glitches.
- **L2 Hard Stop**: safety/cluster red lines, OOM/hardware errors, scientific/hyperparameter changes, unauthorized repo edits, or budget cap.

## 5. Items Requiring Explicit Human Authorization
- ...
```

---

## 6. `phases/phase<N>_<slug>/RESULTS.md`

```markdown
# Phase <N>: <Title> — Execution Results

- **Status**: `COMPLETED` | `PARTIAL` | `BLOCKED`
- **Executor**: Executor
- **Date**: YYYY-MM-DD
- **Approved Plan**: `./EXEC_PLAN.md` + `./REVIEW.md`

## 0. 5-Line Plain-Language Summary
- **Verdict**: Did it succeed? Core outcome in 1 sentence.
- **Key Numbers**: 1–2 headline A/B metrics with denominators.
- **L1 Self-Heals**: Minor peripheral fixes logged in `evidence/auto_heals.json` (or "None").
- **Open L2 / Decisions**: Items needing human adjudication (or "Ready for next phase").
- **Resource Cleanup Receipt**: Compute released / idle baseline verified / 0 leftovers.

## 1. Quantitative Results & Gate Status
- Tables with exact denominators, warmup vs. steady-state separation, profiler on/off separation.

## 2. Deviations, Negative Findings & Unverified Boundaries
- Honest caveats and failure modes observed.

## 3. Appendix: Evidence Index, SHAs & Ops Telemetry
- Links under `evidence/`, commit SHAs, file SHA-256s, resource receipts.
```
