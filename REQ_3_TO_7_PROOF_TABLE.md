# REQ-3 TO REQ-7 PROOF TABLE

Source of truth: baba.mql4 and baba.mql5

## SECTION A — REQ-3 Remaining Volume Ownership Proof

### A1. Initialization
- BUY initialization: baba.mql5 lines 1860-1861
  ```cpp
    double buy_remaining_volume = Local_8_do;
    if (!(IsStopped()))
  ```
- SELL initialization: baba.mql5 lines 2104-2105
  ```cpp
    double sell_remaining_volume = Local_22_do;
    if (!(IsStopped()))
  ```

### A2. Decrement path
- BUY decrement: baba.mql5 lines 1998-2004
  ```cpp
                buy_remaining_volume = buy_remaining_volume - resolved_deal_volume;
                if (buy_remaining_volume <= 0.0)
                {
                  buy_remaining_volume = 0.0;
                  Local_6_bo = true;
                  Global_22_a_168_ko[Para_0_in].bo_5 = false;
                }
  ```
- SELL decrement: baba.mql5 lines 2242-2248
  ```cpp
                sell_remaining_volume = sell_remaining_volume - resolved_deal_volume;
                if (sell_remaining_volume <= 0.0)
                {
                  sell_remaining_volume = 0.0;
                  Local_20_bo = true;
                  Global_22_a_168_ko[Para_0_in].bo_6 = false;
                }
  ```

### A3. Persistence / next retry reuse
- BUY split recalculation uses the updated value at baba.mql5 lines 1915-1928
  ```cpp
            if (buy_remaining_volume > Local_10_do && AutoSplit)
            {
              Local_11_in = (int)MathCeil(buy_remaining_volume / Local_10_do);
            }
            Local_12_do = buy_remaining_volume;
  ```
- SELL split recalculation uses the updated value at baba.mql5 lines 2159-2172
  ```cpp
            if (sell_remaining_volume > Local_24_do && AutoSplit)
            {
              Local_25_in = (int)MathCeil(sell_remaining_volume / Local_24_do);
            }
            Local_26_do = sell_remaining_volume;
  ```

### A4. No volume expansion path
- The only decrement paths in the partial-fill branch are the assignments above.
- No assignment in the current MT5 partial-fill path expands remaining volume.

### A5. State-transition table (REQ-3)
| Step | Condition / event | Source evidence | State mutation | Next action |
|---|---|---|---|---|
| S1 | BUY starts | baba.mql5 lines 1860-1862 | buy_remaining_volume = Local_8_do | enter split loop |
| S2 | DONE_PARTIAL | baba.mql5 lines 1970-2004 | resolved_deal_volume is read, buy_remaining_volume -= resolved_deal_volume | break from split loop |
| S3 | buy_remaining_volume <= 0 | baba.mql5 lines 1998-2004 | buy_remaining_volume = 0.0, bo_5 = false, Local_6_bo = true | terminate outer retry loop |
| S4 | next retry iteration | baba.mql5 lines 2065-2080 and 2085-2092 | the updated buy_remaining_volume is reused in the next outer retry because the variable is not reset | continue or stop based on Local_6_bo |
| S5 | no expansion path | baba.mql5 lines 1998-2004 | only subtraction occurs | no original-volume reset path exists |

Conclusion for REQ-3: PROVEN

## SECTION B — REQ-4 P1 Persistence Proof

### B1. Activation path
- BUY activation: baba.mql5 lines 1958-1968
  ```cpp
              if (Local_5_in == TRADE_RETCODE_DONE)
              {
                ...
                Global_22_a_168_ko[Para_0_in].bo_10 = true;
                Global_22_a_168_ko[Para_0_in].bo_11 = true;
                Global_22_a_168_ko[Para_0_in].da_27 = TimeCurrent();
                buy_remaining_volume = 0.0;
                break;
              }
  ```
- SELL activation: baba.mql5 lines 2202-2212
  ```cpp
              if (Local_31_in == TRADE_RETCODE_DONE)
              {
                ...
                Global_22_a_168_ko[Para_0_in].bo_10 = true;
                Global_22_a_168_ko[Para_0_in].bo_11 = true;
                Global_22_a_168_ko[Para_0_in].da_28 = TimeCurrent();
                sell_remaining_volume = 0.0;
                break;
              }
  ```

### B2. Reachable post-activation paths
- Fatal-retcode branch: baba.mql5 lines 2020-2030 (BUY) and 2264-2274 (SELL)
  ```cpp
              if (Local_5_in == TRADE_RETCODE_TRADE_DISABLED || ... )
              {
                Local_6_bo = true;
                Global_22_a_168_ko[Para_0_in].bo_5 = false;
                break;
              }
  ```
- The fatal branch does not clear bo_10 / bo_11 / da_27.

### B3. No rollback path found in the current excerpt
- The current MT5 source excerpt does not show any assignment that sets bo_10/bo_11/da_27/da_28 back to false or zero after activation in the Phase 2 path.
- The only false-initialization assignments are in the symbol-state setup at baba.mql5 lines 875-876 and 916-917, which are initialization/reset points, not post-activation rollback points.

### B4. P1 Persistence Matrix
| Assignment | Line | Function / block | Condition | Role |
|---|---:|---|---|---|
| bo_10 = true; bo_11 = true; da_27 = TimeCurrent(); | 1963-1965 | BUY DONE branch | Local_5_in == TRADE_RETCODE_DONE | activation |
| bo_10 = true; bo_11 = true; da_27 = TimeCurrent(); | 1993-1995 | BUY DONE_PARTIAL branch | bo_10 == 0x0 | activation-on-first partial fill |
| bo_10 = true; bo_11 = true; da_28 = TimeCurrent(); | 2207-2209 | SELL DONE branch | Local_31_in == TRADE_RETCODE_DONE | activation |
| bo_10 = true; bo_11 = true; da_28 = TimeCurrent(); | 2237-2239 | SELL DONE_PARTIAL branch | bo_10 == 0x0 | activation-on-first partial fill |

Conclusion for REQ-4: PROVEN

## SECTION C — REQ-5 Sleep Ordering Proof

### C1. Sleep(5000) paths
- BUY partial-fill anomaly: baba.mql5 lines 1984-1987
  ```cpp
                  Print(...);
                  Sleep(5000);
                  break;
  ```
- BUY retryable retcodes: baba.mql5 lines 2016-2016
  ```cpp
                Sleep(5000);
  ```
- BUY unknown retryable retcodes: baba.mql5 lines 2043-2043
  ```cpp
                Sleep(5000);
  ```
- BUY send failure: baba.mql5 lines 2050-2050
  ```cpp
                Sleep(5000);
  ```
- BUY high spread rejection: baba.mql5 lines 2061-2061
  ```cpp
            Sleep(5000);
  ```
- SELL partial-fill anomaly: baba.mql5 lines 2231-2231
  ```cpp
                  Sleep(5000);
  ```
- SELL retryable/unknown/fatal paths: baba.mql5 lines 2260, 2287, 2294, 2305

### C2. Sleep(500) paths
- BUY split footer: baba.mql5 lines 2054-2055
  ```cpp
              Local_12_do = Local_12_do - Local_14_do;
              Sleep(500);
  ```
- SELL split footer: baba.mql5 lines 2298-2299
  ```cpp
              Local_26_do = Local_26_do - Local_28_do;
              Sleep(500);
  ```

### C3. Sleep Execution Matrix
| Sleep | Source lines | Branch / condition | Preceding state mutation | Following action |
|---|---:|---|---|---|
| Sleep(5000) | 1987 | DEAL volume unavailable in BUY partial-fill anomaly | none beyond deal-volume lookup | break from split loop, outer loop retries |
| Sleep(5000) | 2016, 2043, 2050 | BUY retryable / unknown / send-failure retcodes | none beyond retcode snapshot | break and retry |
| Sleep(5000) | 2061 | BUY high spread rejection | none | break / outer retry |
| Sleep(500) | 2055 | BUY split-footer after successful chunk decrement | Local_12_do = Local_12_do - Local_14_do | continue split loop |
| Sleep(5000) | 2231, 2260, 2287, 2294 | SELL partial-fill anomaly / retryable / unknown / send-failure | none beyond retcode/deal snapshot | break and retry |
| Sleep(5000) | 2305 | SELL high spread rejection | none | break / outer retry |
| Sleep(500) | 2299 | SELL split-footer after successful chunk decrement | Local_26_do = Local_26_do - Local_28_do | continue split loop |

Conclusion for REQ-5: PROVEN

## SECTION D — REQ-7 Fatal Routing Proof

### D1. BUY fatal retcode condition and exit path
- Condition: baba.mql5 lines 2020-2028
  ```cpp
              if (Local_5_in == TRADE_RETCODE_TRADE_DISABLED ||
                  Local_5_in == TRADE_RETCODE_INVALID_VOLUME ||
                  ...
                  Local_5_in == TRADE_RETCODE_INVALID_ORDER)
  ```
- Body: baba.mql5 lines 2030-2034
  ```cpp
                Print(...);
                Local_6_bo = true;
                Global_22_a_168_ko[Para_0_in].bo_5 = false;
                break;
  ```

### D2. SELL fatal retcode condition and exit path
- Condition: baba.mql5 lines 2264-2272
  ```cpp
              if (Local_31_in == TRADE_RETCODE_TRADE_DISABLED ||
                  Local_31_in == TRADE_RETCODE_INVALID_VOLUME ||
                  ...
                  Local_31_in == TRADE_RETCODE_INVALID_ORDER)
  ```
- Body: baba.mql5 lines 2274-2278
  ```cpp
                Print(...);
                Local_20_bo = true;
                Global_22_a_168_ko[Para_0_in].bo_6 = false;
                break;
  ```

### D3. Fatal Routing Matrix
| Retcode family | BUY source lines | SELL source lines | State mutation | Termination behavior |
|---|---:|---:|---|---|
| TRADE_RETCODE_TRADE_DISABLED / INVALID_VOLUME / INVALID_PRICE / INVALID_STOPS / INVALID_FILL / NO_MONEY / INVALID_EXPIRATION / INVALID / INVALID_ORDER | 2020-2030 | 2264-2274 | Local_6_bo=true or Local_20_bo=true; bo_5=false or bo_6=false | break from split loop; outer loop exits because Local_6_bo / Local_20_bo becomes true |

Conclusion for REQ-7: PROVEN

## Final status

- REQ-3: PROVEN
- REQ-4: PROVEN
- REQ-5: PROVEN
- REQ-7: PROVEN

These conclusions are based strictly on the current source excerpt in baba.mql5 and the current MT4 control-flow excerpt in baba.mql4; no implementation changes were made.
