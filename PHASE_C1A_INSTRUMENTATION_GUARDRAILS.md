# PHASE C1A INSTRUMENTATION GUARDRAILS

Status: Mandatory before any logging insertion.

## Objective

Ensure runtime instrumentation cannot alter MT5 execution behavior.

## Rule 1 — Read-only instrumentation

All logging code must be read-only.

Forbidden:
- assignment to existing variables,
- modification of state flags,
- additional trade requests,
- additional Sleep() calls,
- additional break/continue statements,
- additional returns,
- additional exception handling paths.

## Rule 2 — No evaluation side effects

Logging arguments must not:
- call trade functions,
- call order-modification functions,
- call position-modification functions.

Only capture values already available in scope.

## Rule 3 — Dedicated compile flag

All instrumentation should be wrapped in:

#ifdef ENABLE_PHASE_C_LOGGING
LogTradeRuntimeState(...)
#endif

This allows:
- instrumented build,
- production build

to be generated from identical source.

## Rule 4 — Checkpoint identification

Every log entry must include:

CheckpointID

Values:
- A_PRE_SEND
- B_POST_SNAPSHOT
- C_DONE
- D_DONE_PARTIAL
- E_RETRYABLE
- F_FATAL
- G_SLEEP_5000
- H_SLEEP_500
- I_TERMINATION

## Rule 5 — Scenario identification

Every test run must include:

ScenarioID

Values:
- BUY_SUCCESS
- SELL_SUCCESS
- BUY_SPREAD_REJECT
- SELL_SPREAD_REJECT
- BUY_RETRYABLE
- SELL_RETRYABLE
- BUY_FATAL
- SELL_FATAL
- BUY_SPLIT
- SELL_SPLIT
- BUY_PARTIAL
- SELL_PARTIAL

## Rule 6 — Baseline capture

Before the first runtime test, record:
- source checksum,
- EX5 checksum,
- MT5 build,
- broker server,
- account type,
- test timestamp.

Store in:
BASELINE_SOURCE_HASH.md

## Rule 7 — Removal criteria

Instrumentation may be removed only after:
- Scenario 1–12 complete,
- runtime comparison matrix complete,
- equivalence report complete,
- release approval granted.

## Deliverables

1. Instrumented source
2. Instrumented EX5
3. Runtime logs
4. CSV exports
5. Runtime comparison matrix
6. Equivalence report
7. Baseline source-hash record

## Execution order

1. Freeze source hash.
2. Add logging helper.
3. Add checkpoints A–I.
4. Compile (0 errors, 0 warnings).
5. Run Strategy Tester scenarios.
6. Run Demo scenarios.
7. Populate runtime comparison matrix.
8. Produce equivalence report.
9. Decide whether any behavioral gap still exists.
10. Only then consider production hardening.

At this stage, do not change any trading logic. The evidence package is mature enough that the highest-value activity is generating runtime proof, not modifying the MT5 implementation.
