# Phase 0: Bootstrap & Baseline Grounding — Design Specification

- **Status**: `READY_FOR_EXEC_PLAN`
- **Author**: Architect Hub
- **Date**: YYYY-MM-DD
- **Context Sync**: `../../00_PROJECT_CONTEXT.md`
- **Authorization Note**: Design specification only; does not authorize compute allocation, mutations, or git push.

## 1. Objective
- Establish a clean, reproducible read-only baseline and verify all environment assumptions before modifying any code.

## 2. Tasks
- **P0-A (Read-Only Grounding)**: Verify repository commit SHA, dependencies, dataset hashes, and hardware availability.
- **P0-B (Baseline Measurement)**: Run `<N>` warmup + `<M>` measured steady-state iterations and archive raw logs under `evidence/`.

## 3. Acceptance Gates
1. Zero dirty diffs on locked repositories.
2. Reproducible baseline metrics with explicit denominators archived in `evidence/baseline.json`.
3. Core source reading anchors (`<= 200` lines) documented in `EXEC_PLAN.md` for human mastery review.
