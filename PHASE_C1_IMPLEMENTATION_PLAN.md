# PHASE C1 IMPLEMENTATION PLAN

Status: Logging-only instrumentation plan for Phase C.

## Objective

Add runtime diagnostics without changing execution behavior.

## Rules

- No trade logic changes.
- No retry logic changes.
- No Sleep() changes.
- No volume-management changes.
- No partial-fill changes.
- No state-flag changes.
- Logging only.

## Step 1 — Create runtime logging helper

Create a dedicated helper function:

LogTradeRuntimeState(...)

The helper must only:
- format runtime values,
- write to the Experts log,
- optionally write CSV.

The helper must not:
- modify variables,
- modify state flags,
- call trading functions,
- call Sleep(),
- affect control flow.

## Step 2 — Insert logging checkpoints

Checkpoint A:
- immediately before Buy() / Sell() execution.

Checkpoint B:
- immediately after ResultRetcode(), ResultOrder(), ResultDeal() snapshots.

Checkpoint C:
- inside the DONE branch.

Checkpoint D:
- inside the DONE_PARTIAL branch.

Checkpoint E:
- inside the retryable-retcode branch.

Checkpoint F:
- inside the fatal-retcode branch.

Checkpoint G:
- immediately before Sleep(5000).

Checkpoint H:
- immediately before Sleep(500).

Checkpoint I:
- at outer-loop termination.

## Step 3 — CSV output format

Timestamp,
Symbol,
Side,
RetryCounter,
SplitCounter,
RequestedVolume,
ChunkVolume,
ExecutedVolume,
RemainingVolume,
Retcode,
OrderTicket,
DealTicket,
Spread,
bo_5,
bo_6,
bo_10,
bo_11,
da_27,
da_28

One record per checkpoint.

## Step 4 — Validation build

Compile with:
- 0 errors
- 0 warnings

Run:
- Strategy Tester
- Demo account

Do not run live validation yet.

## Deliverables

1. Runtime instrumented build.
2. Sample log output.
3. Sample CSV output.
4. Updated runtime comparison matrix populated with actual observations.
