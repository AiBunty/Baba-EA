# 07 PHASE C1D IMPLEMENTATION RULES

Status: Frozen specification artifact for Phase C.

## Rules

1. Do not change trade behavior.
2. Do not change split-volume logic.
3. Do not change retry or fatal branches.
4. Do not change partial-fill handling.
5. Instrument only under ENABLE_PHASE_C_LOGGING.
6. Implement logging helper first.
7. Add checkpoints incrementally one path at a time.
8. Validate compile state after each instrumentation step.
9. Keep runtime logs read-only for proof collection.
10. Revert or remove all logging code after validation if the user asks for a clean implementation.

## Acceptance criteria

- No behavior change is introduced.
- All instrumentation is compile-guarded.
- Every checkpoint is traceable to a scenario and a checkpoint definition.
- The raw runtime log remains the source of truth for Phase C evidence.
