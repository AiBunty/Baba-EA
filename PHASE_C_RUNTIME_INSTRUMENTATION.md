# PHASE C RUNTIME INSTRUMENTATION CONTRACT

Status: Phase C contract freeze (no logging inserted yet).

This document defines the instrumentation contract for runtime validation only.
No execution logic, retry policy, or partial-fill behavior may be changed while this contract is in force.

## Purpose

Freeze the data fields and source-of-truth mappings before any log statement is added.

## Priority rule for the next phase

The next proof step is not dashboard inventory or UI parity. The highest-priority blocker is lot-size / profile parity.

Use the MT4 dashboard object inventory only to confirm that the displayed lot label is reading the same lot-calculation path as the MT4 runtime value, not as a basis for UI redesign.

## Contract: fields and source-of-truth mapping

| Field | Source / derivation |
|---|---|
| Timestamp | TimeCurrent() |
| Symbol | Local_1_st |
| Side | BUY / SELL |
| RetryCounter | Local_3_in / Local_18_in |
| SplitCounter | Local_13_in / Local_27_in |
| RequestedVolume | Local_8_do / Local_22_do |
| RawLot | lizong_34() result before normalization |
| NormalizedLot | broker / symbol normalized lot actually used for the chunk |
| DisplayedLot | value shown in GraphicsV23 / Expected Lot label |
| FirstTradeLot | first order lot in the trade sequence |
| SecondGridLot | second grid lot in the trade sequence |
| ThirdGridLot | third grid lot in the trade sequence |
| ChunkVolume | Local_14_do / Local_28_do |
| ExecutedVolume | resolved trade volume or chunk volume actually sent |
| RemainingVolume | buy_remaining_volume / sell_remaining_volume |
| Retcode | Local_5_in / Local_31_in |
| OrderTicket | Local_16_lo / Local_30_lo |
| DealTicket | Local_32_lo / Local_33_lo |
| Spread | Local_2_do / Local_17_do |
| bo_5 | Global state |
| bo_6 | Global state |
| bo_10 | Global state |
| bo_11 | Global state |
| da_27 | Global state |
| da_28 | Global state |

## Contract rules

1. The instrumentation must record the current runtime values only.
2. No logic changes are permitted while this contract is active.
3. No retry, sleep, split, or partial-fill behavior may be altered.
4. Logging must be inserted only after this contract is frozen.

## Runtime sequence to use after contract freeze

### Group A — Safe paths
1. Successful BUY
2. Successful SELL
3. Split BUY
4. Split SELL

### Group B — Retry logic
1. Spread Reject BUY
2. Spread Reject SELL
3. Retryable BUY
4. Retryable SELL

### Group C — Termination logic
1. Fatal BUY
2. Fatal SELL

### Group D — MT5-native extensions
1. Partial BUY
2. Partial SELL

## Acceptance gate before logging insertion

The instrumentation contract is frozen only when all of the following are true:
- field names are fixed,
- source mappings are fixed,
- no additional logic changes are allowed,
- runtime comparison is the only next activity.
