# 05 CHECKPOINT DEFINITIONS

Status: Frozen specification artifact for Phase C.

## Checkpoint map

- A = pre-send snapshot
- B = post-send result snapshot
- C = DONE success path
- D = DONE_PARTIAL path
- E = retryable retcode path
- F = fatal retcode path
- G = spread rejection path
- H = split chunk path
- I = terminal summary / exit path

## Purpose

Each checkpoint is a runtime observation point. It must capture the current state and emit to the configured logging sink when ENABLE_PHASE_C_LOGGING is defined.

## Logging obligation

Each checkpoint must record:
- current timestamp,
- current scenario id,
- current symbol and side,
- retry & split counters,
- requested / chunk / executed / remaining volume,
- current retcode and deal/order ticket snap,
- current spread,
- current bo_5 / bo_6 / bo_10 / bo_11 values,
- current da_27 / da_28 values,
- reason code.

## Non-goals

- No behavior changes
- No correction of logic
- No attempt to infer causality beyond the emitted events
