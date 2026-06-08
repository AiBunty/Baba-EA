# 04 SCENARIO DEFINITIONS

Status: Frozen specification artifact for Phase C.

## Scenario list

1. BUY_SUCCESS
2. SELL_SUCCESS
3. BUY_SPLIT
4. SELL_SPLIT
5. BUY_SPREAD_REJECT
6. SELL_SPREAD_REJECT
7. BUY_RETRYABLE
8. SELL_RETRYABLE
9. BUY_FATAL
10. SELL_FATAL
11. BUY_PARTIAL
12. SELL_PARTIAL

## Scenario details

### BUY_SUCCESS
- Purpose: verify successful BUY execution path
- Preconditions: normal market conditions, no spread rejection, no fatal retcode
- Expected outcome: DONE path reached, bo_10 / bo_11 set, remaining volume reaches zero
- Expected checkpoints: A, B, C, G/H as applicable, I
- Expected flags: bo_5 false after success, bo_10 / bo_11 true

### SELL_SUCCESS
- Purpose: verify successful SELL execution path
- Preconditions: normal market conditions, no spread rejection, no fatal retcode
- Expected outcome: DONE path reached, bo_10 / bo_11 set, remaining volume reaches zero
- Expected checkpoints: A, B, C, G/H as applicable, I
- Expected flags: bo_6 false after success, bo_10 / bo_11 true

### BUY_SPLIT
- Purpose: verify split BUY chunking and decrement behavior
- Preconditions: RequestedVolume exceeds AutoSplit threshold
- Expected outcome: multiple chunks, Sleep(500) path used, remaining-volume tracking is preserved
- Expected checkpoints: A, B, H, I
- Expected flags: split counter increments, flag activation remains consistent

### SELL_SPLIT
- Purpose: verify split SELL chunking and decrement behavior
- Preconditions: RequestedVolume exceeds AutoSplit threshold
- Expected outcome: multiple chunks, Sleep(500) path used, remaining-volume tracking is preserved
- Expected checkpoints: A, B, H, I
- Expected flags: split counter increments, flag activation remains consistent

### BUY_SPREAD_REJECT
- Purpose: verify BUY high-spread rejection path
- Preconditions: spread exceeds allowed threshold
- Expected outcome: rejection path occurs, Sleep(5000) invoked, retry continues
- Expected checkpoints: A, G, I
- Expected flags: no success activation expected

### SELL_SPREAD_REJECT
- Purpose: verify SELL high-spread rejection path
- Preconditions: spread exceeds allowed threshold
- Expected outcome: rejection path occurs, Sleep(5000) invoked, retry continues
- Expected checkpoints: A, G, I
- Expected flags: no success activation expected

### BUY_RETRYABLE
- Purpose: verify BUY retryable retcode path
- Preconditions: retcode is retryable such as PRICE_CHANGED / REQUOTE / TIMEOUT
- Expected outcome: Sleep(5000), retry counter increments, signal preserved
- Expected checkpoints: A, B, E, G, I
- Expected flags: bo_5 remains active until termination

### SELL_RETRYABLE
- Purpose: verify SELL retryable retcode path
- Preconditions: retcode is retryable such as PRICE_CHANGED / REQUOTE / TIMEOUT
- Expected outcome: Sleep(5000), retry counter increments, signal preserved
- Expected checkpoints: A, B, E, G, I
- Expected flags: bo_6 remains active until termination

### BUY_FATAL
- Purpose: verify BUY fatal retcode termination path
- Preconditions: retcode is fatal such as INVALID_VOLUME / INVALID_PRICE / NO_MONEY
- Expected outcome: fatal branch clears bo_5 and exits retry path
- Expected checkpoints: A, B, F, G, I
- Expected flags: bo_5 false, outer retry terminates

### SELL_FATAL
- Purpose: verify SELL fatal retcode termination path
- Preconditions: retcode is fatal such as INVALID_VOLUME / INVALID_PRICE / NO_MONEY
- Expected outcome: fatal branch clears bo_6 and exits retry path
- Expected checkpoints: A, B, F, G, I
- Expected flags: bo_6 false, outer retry terminates

### BUY_PARTIAL
- Purpose: verify BUY DONE_PARTIAL handling
- Preconditions: partial fill occurs and deal volume is available
- Expected outcome: resolved_deal_volume captured, remaining volume decremented, retry continues
- Expected checkpoints: A, B, D, G, I
- Expected flags: bo_10 / bo_11 persist as expected

### SELL_PARTIAL
- Purpose: verify SELL DONE_PARTIAL handling
- Preconditions: partial fill occurs and deal volume is available
- Expected outcome: resolved_deal_volume captured, remaining volume decremented, retry continues
- Expected checkpoints: A, B, D, G, I
- Expected flags: bo_10 / bo_11 persist as expected
