# 01 CHECKPOINT MAPPING

Status: Frozen specification artifact for Phase C.

This file defines the exact checkpoint map for runtime validation.

## Checkpoint A — PRE_SEND
- Source block: immediately before trade_engine.Buy(...) and trade_engine.Sell(...)
- Trigger condition: trade attempt enters the BUY/SELL execution block
- Variables captured: RequestedVolume, ChunkVolume, RemainingVolume, RetryCounter, SplitCounter, Spread, Symbol, Side
- Expected control-flow state: execution has not yet called the trade function

## Checkpoint B — POST_SNAPSHOT
- Source block: immediately after ResultRetcode(), ResultOrder(), ResultDeal()
- Trigger condition: trade API returns a retcode/order/deal snapshot
- Variables captured: Retcode, OrderTicket, DealTicket, RequestedVolume, ChunkVolume, RemainingVolume
- Expected control-flow state: retcode/order/deal values are available for branching

## Checkpoint C — DONE
- Source block: inside TRADE_RETCODE_DONE
- Trigger condition: trade request completes successfully
- Variables captured: bo_5, bo_6, bo_10, bo_11, da_27, da_28, RemainingVolume
- Expected control-flow state: success path reached, flags activated, remaining volume settled

## Checkpoint D — DONE_PARTIAL
- Source block: inside TRADE_RETCODE_DONE_PARTIAL
- Trigger condition: partial fill is returned
- Variables captured: resolved_deal_volume, RemainingVolume, bo_10, bo_11, da_27, da_28
- Expected control-flow state: partial-fill path reached, remaining volume decremented, retry loop may continue

## Checkpoint E — RETRYABLE
- Source block: inside retryable-retcode branch
- Trigger condition: retryable retcode is returned
- Variables captured: Retcode, RetryCounter, RemainingVolume
- Expected control-flow state: the branch is retryable and must preserve the signal

## Checkpoint F — FATAL
- Source block: inside fatal-retcode branch
- Trigger condition: fatal retcode is returned
- Variables captured: Retcode, bo_5, bo_6, RemainingVolume
- Expected control-flow state: fatal branch clears the signal and terminates retry behavior

## Checkpoint G — PRE_SLEEP_5000
- Source block: immediately before every Sleep(5000)
- Trigger condition: retry delay is about to occur
- Variables captured: ReasonCode, Retcode, RetryCounter
- Expected control-flow state: pause point before retry path continues

## Checkpoint H — PRE_SLEEP_500
- Source block: immediately before every Sleep(500)
- Trigger condition: split-loop chunk is about to continue
- Variables captured: ChunkVolume, RemainingVolume, SplitCounter
- Expected control-flow state: split-loop pacing point

## Checkpoint I — TERMINATION
- Source block: immediately before outer retry loop exit or successful completion exit
- Trigger condition: outer loop is terminating
- Variables captured: FinalRetcode, FinalRemainingVolume, FinalStateFlags
- Expected control-flow state: final state is about to be committed to the caller
