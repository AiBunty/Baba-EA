# 03 CSV SCHEMA SPECIFICATION

Status: Frozen specification artifact for Phase C.

## Column order

1. Timestamp
2. CheckpointID
3. ScenarioID
4. Symbol
5. Side
6. RetryCounter
7. SplitCounter
8. RequestedVolume
9. ChunkVolume
10. ExecutedVolume
11. RemainingVolume
12. Retcode
13. OrderTicket
14. DealTicket
15. Spread
16. bo_5
17. bo_6
18. bo_10
19. bo_11
20. da_27
21. da_28
22. ReasonCode

## Data types

- Timestamp: datetime
- CheckpointID: string
- ScenarioID: string
- Symbol: string
- Side: string
- RetryCounter: int
- SplitCounter: int
- RequestedVolume: double
- ChunkVolume: double
- ExecutedVolume: double
- RemainingVolume: double
- Retcode: int
- OrderTicket: long
- DealTicket: long
- Spread: double
- bo_5 / bo_6 / bo_10 / bo_11: bool
- da_27 / da_28: datetime
- ReasonCode: string

## Null handling

- Empty string for unavailable text values
- 0 for numeric placeholders when data is unavailable
- false for unavailable booleans

## Timestamp format

Use the platform timestamp format already used by TimeCurrent() for runtime logs.

## Boolean format

Use 1 / 0 or true / false consistently in the CSV export.

## Retcode format

Use integer retcode as returned by the trade API snapshot.

## CSV header definition

Timestamp,CheckpointID,ScenarioID,Symbol,Side,RetryCounter,SplitCounter,RequestedVolume,ChunkVolume,ExecutedVolume,RemainingVolume,Retcode,OrderTicket,DealTicket,Spread,bo_5,bo_6,bo_10,bo_11,da_27,da_28,ReasonCode

## Expected row example

2026.06.07 12:00:00,A_PRE_SEND,BUY_SUCCESS,EURUSD,BUY,0,0,1.00,1.00,0.00,1.00,0,0,0,0.0,0,0,0,0,0,0,PRE_SEND
