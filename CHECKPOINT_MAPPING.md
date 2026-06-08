# CHECKPOINT MAPPING SPECIFICATION

Status: Required before logger implementation.

This file defines the exact insertion points for every runtime checkpoint in the current MT5 Phase 2 path only.
No code changes are made in this document.

## CHECKPOINT A — PRE_SEND

### BUY
Immediately before:
- trade_engine.Buy(...)

### SELL
Immediately before:
- trade_engine.Sell(...)

### Capture
- RequestedVolume
- ChunkVolume
- RemainingVolume
- RetryCounter
- SplitCounter
- Spread
- Symbol
- Side

## CHECKPOINT B — POST_SNAPSHOT

### BUY
Immediately after:
- ResultRetcode()
- ResultOrder()
- ResultDeal()

### SELL
Immediately after:
- ResultRetcode()
- ResultOrder()
- ResultDeal()

### Capture
- Retcode
- OrderTicket
- DealTicket
- RequestedVolume
- ChunkVolume
- RemainingVolume

## CHECKPOINT C — DONE

### BUY
Inside:
- TRADE_RETCODE_DONE

### SELL
Inside:
- TRADE_RETCODE_DONE

### Capture
- bo_5
- bo_6
- bo_10
- bo_11
- da_27
- da_28
- RemainingVolume

## CHECKPOINT D — DONE_PARTIAL

### BUY
Inside:
- TRADE_RETCODE_DONE_PARTIAL

### SELL
Inside:
- TRADE_RETCODE_DONE_PARTIAL

### Capture
- resolved_deal_volume
- RemainingVolume
- bo_10
- bo_11
- da_27
- da_28

## CHECKPOINT E — RETRYABLE

### BUY
Inside the retryable-retcode branch.

### SELL
Inside the retryable-retcode branch.

### Capture
- Retcode
- RetryCounter
- RemainingVolume

## CHECKPOINT F — FATAL

### BUY
Inside the fatal-retcode branch.

### SELL
Inside the fatal-retcode branch.

### Capture
- Retcode
- bo_5
- bo_6
- RemainingVolume

## CHECKPOINT G — PRE_SLEEP_5000

Immediately before every:
- Sleep(5000)

### Capture
- ReasonCode
- Retcode
- RetryCounter

## CHECKPOINT H — PRE_SLEEP_500

Immediately before every:
- Sleep(500)

### Capture
- ChunkVolume
- RemainingVolume
- SplitCounter

## CHECKPOINT I — TERMINATION

Immediately before:
- outer retry loop exit
- successful completion exit

### Capture
- FinalRetcode
- FinalRemainingVolume
- FinalStateFlags

## Source anchors referenced by this mapping

- BUY execution block: baba.mql5 lines 1880–2065
- SELL execution block: baba.mql5 lines 2065–2355
- DONE / DONE_PARTIAL / retryable / fatal branches in the current MT5 Phase 2 path

## Implementation discipline

1. Create CHECKPOINT_MAPPING.md
2. Create LogTradeRuntimeState() specification
3. Create CSV schema specification
4. Create ENABLE_PHASE_C_LOGGING compile flag
5. Implement logger helper only
6. Compile with 0 errors / 0 warnings
7. Insert checkpoints A–I
8. Recompile
9. Execute Phase C runtime tests
