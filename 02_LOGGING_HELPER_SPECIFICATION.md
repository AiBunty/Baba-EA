# 02 LOGGING HELPER SPECIFICATION

Status: Frozen specification artifact for Phase C.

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

## Experts log format

[CheckpointID]
[ScenarioID]
[Timestamp]
[Symbol]
[Side]
[Retcode]
[RequestedVolume]
[ExecutedVolume]
[RemainingVolume]

## CSV format

Timestamp,CheckpointID,ScenarioID,Symbol,Side,RetryCounter,SplitCounter,RequestedVolume,ChunkVolume,ExecutedVolume,RemainingVolume,Retcode,OrderTicket,DealTicket,Spread,bo_5,bo_6,bo_10,bo_11,da_27,da_28,ReasonCode

## Compile-flag requirements

#ifdef ENABLE_PHASE_C_LOGGING
LogTradeRuntimeState(...)
#endif

## Read-only instrumentation rules

- No trade logic changes
- No retry logic changes
- No Sleep() changes
- No volume-management changes
- No partial-fill changes
- No state-flag changes
- Logging only
