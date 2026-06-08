# PHASE C1C — LOGGING HELPER SPECIFICATION

Status: Final specification before coding.

## Objective

Define the exact logger interface before implementation.

## Function

LogTradeRuntimeState()

## Purpose

Capture runtime state only.

The helper must not:
- modify variables,
- modify state flags,
- submit trades,
- call Sleep(),
- change control flow.

## Required parameters

- string CheckpointID
- string ScenarioID
- datetime Timestamp
- string Symbol
- string Side
- int RetryCounter
- int SplitCounter
- double RequestedVolume
- double ChunkVolume
- double ExecutedVolume
- double RemainingVolume
- int Retcode
- long OrderTicket
- long DealTicket
- double Spread
- bool bo_5
- bool bo_6
- bool bo_10
- bool bo_11
- datetime da_27
- datetime da_28
- string ReasonCode

## Output format

### Experts Log

[CheckpointID]
[ScenarioID]
[Timestamp]
[Symbol]
[Side]
[Retcode]
[RequestedVolume]
[ExecutedVolume]
[RemainingVolume]

### CSV format

Timestamp,
CheckpointID,
ScenarioID,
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
da_28,
ReasonCode

## Compile control

#ifdef ENABLE_PHASE_C_LOGGING

LogTradeRuntimeState(...)

#endif

## File output

Suggested file:
- PhaseC_RuntimeLog.csv

One record per checkpoint.

## Validation rule

Logger output must be identical regardless of:
- BUY
- SELL
- Success
- Retry
- Fatal
- Partial Fill
- Split Execution

The helper is data capture only.
No behavior changes are permitted.

## Implementation sequence after this specification

### Phase C1D
Create:
- LogTradeRuntimeState()
- PhaseC_RuntimeLog.csv writer
- ENABLE_PHASE_C_LOGGING

### Phase C1E
Compile with logging helper present but no checkpoints inserted yet.

Acceptance:
- 0 errors
- 0 warnings
- identical runtime behavior

### Phase C1F
Insert checkpoints A–I one group at a time:
1. A + B
2. C + D
3. E + F
4. G + H
5. I

Compile after each group.

### Phase C2
Run runtime validation in this order:
1. BUY success
2. SELL success
3. BUY split
4. SELL split

before moving to retry/fatal/partial-fill scenarios.

This is the lowest-risk path because it validates the instrumentation framework before testing the more complex execution branches.
