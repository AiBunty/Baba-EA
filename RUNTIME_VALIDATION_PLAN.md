# RUNTIME VALIDATION PLAN

Status: Phase C – Runtime Equivalence Validation (implementation frozen).

This plan is for runtime comparison only. No logic changes, no retry changes, no partial-fill changes, and no implementation refactoring are allowed during Phase C.

## Phase C1 — Instrumentation (No Logic Changes)

Add temporary diagnostics only. At every trade attempt, log:

- Timestamp
- Symbol
- BUY/SELL
- RetryCounter
- SplitCounter
- RequestedVolume
- ChunkVolume
- ExecutedVolume
- RemainingVolume
- Retcode
- OrderTicket
- DealTicket
- Spread
- bo_5
- bo_6
- bo_10
- bo_11
- da_27
- da_28

Purpose:
- observe actual runtime behavior,
- preserve the current execution flow,
- preserve retry behavior,
- preserve partial-fill handling.

## Phase C2 — MT5 Runtime Validation

Run the 12 scenarios below and record the logs for each one.

### Success scenarios
1. BUY success
2. SELL success

Validate:
- bo_10 = true
- bo_11 = true
- timestamp set
- remaining volume = 0
- outer retry exits

### Spread scenarios
1. BUY spread reject
2. SELL spread reject

Validate:
- Sleep(5000) occurs
- signal preserved
- retry continues

### Retryable error scenarios
1. BUY retryable
2. SELL retryable

Force retcodes such as:
- PRICE_CHANGED
- REQUOTE
- PRICE_OFF
- TIMEOUT

Validate:
- Sleep(5000) occurs
- retry counter increments
- signal preserved

### Fatal error scenarios
1. BUY fatal
2. SELL fatal

Force retcodes such as:
- INVALID_VOLUME
- INVALID_PRICE
- INVALID_STOPS
- NO_MONEY

Validate:
- signal cleared
- outer retry exits

### Split execution scenarios
1. BUY split
2. SELL split

Use:
- Volume > AutoSplit threshold

Validate:
- chunk count
- chunk sizing
- Sleep(500) occurs
- remaining-volume tracking

### Partial-fill scenarios
1. BUY DONE_PARTIAL
2. SELL DONE_PARTIAL

Validate:
- resolved_deal_volume captured
- remaining volume decremented
- split loop breaks
- outer retry continues
- P1 activation persists

## Phase C3 — MT4 Comparison Capture

Create identical logs from MT4 for scenarios 1–10 only. Do not compare partial fills because MT4 has no source-backed equivalent path in the current excerpt.

Compare:
- retry count
- split count
- sleep locations
- signal mutations
- state flags
- termination conditions

## Phase C4 — Equivalence Report

Create the final matrix:

| Scenario | MT4 | MT5 | Result |
|---|---|---|---|
| BUY success | Pass | Pass | Equivalent |
| SELL success | Pass | Pass | Equivalent |
| Spread BUY | Pass | Pass | Equivalent |
| Spread SELL | Pass | Pass | Equivalent |
| Retry BUY | Pass | Pass | Equivalent |
| Retry SELL | Pass | Pass | Equivalent |
| Fatal BUY | Pass | Pass | Equivalent |
| Fatal SELL | Pass | Pass | Equivalent |
| Split BUY | Pass | Pass | Equivalent |
| Split SELL | Pass | Pass | Equivalent |
| Partial BUY | N/A | MT5 enhancement | Accepted |
| Partial SELL | N/A | MT5 enhancement | Accepted |

## Phase D — Production Hardening

Only after runtime validation passes:
1. remove diagnostic logging,
2. recompile,
3. run Strategy Tester,
4. run demo-account validation,
5. run live micro-lot validation,
6. freeze the code,
7. create the final release tag.

## Acceptance rule

Do not declare MT4/MT5 equivalence until the runtime logs for all 12 scenarios match the expected control-flow outcomes above, including the MT5-native partial-fill behavior.

1. Successful BUY
2. Successful SELL
3. Spread reject BUY
4. Spread reject SELL
5. Retryable BUY error
6. Retryable SELL error
7. Fatal BUY error
8. Fatal SELL error
9. Split BUY execution
10. Split SELL execution
11. MT5 partial BUY fill
12. MT5 partial SELL fill

## What to log for every scenario

- retcode / error code
- requested volume
- executed volume
- remaining volume
- retry counter
- split counter
- bo_5
- bo_6
- bo_10
- bo_11
- da_27
- da_28
- timestamps

## Execution checklist

| Scenario | Expected evidence to confirm |
|---|---|
| Successful BUY | BUY branch reaches DONE, bo_5=false, bo_10/bo_11=true, da_27 set, remaining volume reaches 0.0 |
| Successful SELL | SELL branch reaches DONE, bo_6=false, bo_10/bo_11=true, da_28 set, remaining volume reaches 0.0 |
| Spread reject BUY | high-spread branch prints rejection and uses Sleep(5000) |
| Spread reject SELL | high-spread branch prints rejection and uses Sleep(5000) |
| Retryable BUY error | retcode branch sleeps 5000 and breaks, retry counter increments |
| Retryable SELL error | retcode branch sleeps 5000 and breaks, retry counter increments |
| Fatal BUY error | fatal retcode branch sets bo_5=false and terminates split/outer loop |
| Fatal SELL error | fatal retcode branch sets bo_6=false and terminates split/outer loop |
| Split BUY execution | split count and remaining-volume decrement match the chunking path |
| Split SELL execution | split count and remaining-volume decrement match the chunking path |
| MT5 partial BUY fill | DONE_PARTIAL branch resolves deal volume, decrements remaining volume, and preserves retry behavior |
| MT5 partial SELL fill | DONE_PARTIAL branch resolves deal volume, decrements remaining volume, and preserves retry behavior |

## Acceptance rule

Do not declare MT4/MT5 equivalence until the runtime logs for all 12 scenarios match the expected control-flow outcomes above, including the MT5-native partial-fill behavior.
