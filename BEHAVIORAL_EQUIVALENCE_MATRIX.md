# MT4 → MT5 BEHAVIORAL EQUIVALENCE MATRIX

Status: Phase B draft for equivalence analysis only.
Source references: baba.mql4 and baba.mql5

## Purpose

This matrix compares the current MT4 execution path in lizong_33 with the current MT5 Phase 2 path, using the existing source evidence and the reconciled line anchors already extracted from baba.mql5.

It does not claim full behavioral equivalence. Its purpose is to identify where the paths are aligned, where they diverge, and where runtime proof is still required.

## Scenario matrix

| # | Scenario | MT4 path (current source evidence) | MT5 path (current source evidence) | Differences | Expected equivalence status |
|---|---|---|---|---|---|
| 1 | Successful BUY | MT4 sends via OrderSend(...), then checks Local_16_lo < 0; on success it prints open order, sets bo_5/bo_10/bo_11/da_27, then decrements Local_12_do and sleeps 500. See baba.mql4 lines 4181-4213. | MT5 sends via trade_engine.Buy(...), snapshots ResultRetcode/ResultOrder/ResultDeal immediately, and on TRADE_RETCODE_DONE sets bo_5/bo_10/bo_11/da_27, resets remaining volume, breaks. See baba.mql5 lines 1952-1968. | MT4 uses OrderSend + GetLastError; MT5 uses CTrade + retcode snapshot. The success outcome is structurally similar but the API path differs. | Likely equivalent; runtime proof still needed. |
| 2 | Successful SELL | MT4 sends via OrderSend(..., MODE_SELL), then checks Local_30_lo < 0; on success it sets bo_6/bo_10/bo_11/da_28 and decrements Local_26_do. See baba.mql4 lines 4423-4455. | MT5 sends via trade_engine.Sell(...), snapshots ResultRetcode/ResultOrder/ResultDeal immediately, and on TRADE_RETCODE_DONE sets bo_6/bo_10/bo_11/da_28, resets remaining volume, breaks. See baba.mql5 lines 2196-2212. | Same structural pattern, different execution API. | Likely equivalent; runtime proof still needed. |
| 3 | Spread rejection BUY | MT4 checks spread condition before entering split logic; if spread too high, prints rejection and sleeps 5000. See baba.mql4 lines 4198-4219. | MT5 checks spread condition in the BUY loop and on high spread prints rejection and sleeps 5000. See baba.mql5 lines 1912-1913 and 2061. | The MT4 and MT5 branch logic are aligned in intent and delay behavior. | Likely equivalent. |
| 4 | Spread rejection SELL | MT4 rejects high spread before SELL split path, prints message, sleeps 5000. See baba.mql4 lines 4430-4461. | MT5 rejects high spread before SELL split path, prints message, sleeps 5000. See baba.mql5 lines 2154-2155 and 2305. | Same high-spread rejection behavior. | Likely equivalent. |
| 5 | Retryable error BUY | MT4 uses GetLastError-driven failure branch; fatal errors set bo_5=false and break, while generic send failure sleeps 5000. See baba.mql4 lines 4181-4201. | MT5 uses retcode-based branching: retryable retcodes such as REQUOTE/PRICE_CHANGED/PRICE_OFF/TIMEOUT/MARKET_CLOSED sleep 5000 and break. See baba.mql5 lines 1989-2016. | MT4 error classification is GetLastError-based; MT5 is retcode-based. This is a material API difference, not just a naming difference. | Needs runtime proof; not yet proven equivalent. |
| 6 | Retryable error SELL | MT4 uses GetLastError failure branch for SELL path; generic failure sleeps 5000. See baba.mql4 lines 4423-4443. | MT5 uses SELL retcode branches with Sleep(5000) and break for retryable retcodes. See baba.mql5 lines 2233-2260. | Same structural gap as BUY: MT4 is error-code based, MT5 is retcode based. | Needs runtime proof. |
| 7 | Fatal error BUY | MT4 fatal errors are detected via GetLastError values 148/139/134/133/128/64/6/4/3/2/1; it clears bo_5 and breaks. See baba.mql4 lines 4188-4201. | MT5 fatal retcodes are explicit TRADE_RETCODE_* values; the fatal branch sets Local_6_bo=true and bo_5=false and breaks. See baba.mql5 lines 2020-2030. | MT4 uses numeric error codes; MT5 uses symbolic retcodes. The control outcome is similar but the classification mechanism differs. | Likely equivalent in outcome, but proof still needed. |
| 8 | Fatal error SELL | MT4 fatal SELL errors are detected via numeric GetLastError values and clear bo_6. See baba.mql4 lines 4430-4443. | MT5 fatal SELL retcodes clear bo_6 and break. See baba.mql5 lines 2264-2274. | Same difference as BUY: error-code source vs retcode source. | Likely equivalent in outcome, but proof still needed. |
| 9 | Split execution BUY | MT4 computes Local_11_in from Local_8_do / Local_10_do, loops over split chunks, normalizes volume, sends each OrderSend, then decrements Local_12_do and sleeps 500. See baba.mql4 lines 4115-4213. | MT5 computes Local_11_in from buy_remaining_volume / Local_10_do, loops over split chunks, normalizes volume, sends each trade_engine.Buy, snapshots retcode/order/deal, then decrements buy_remaining_volume and sleeps 500. See baba.mql5 lines 1915-2055. | The split arithmetic and chunking structure are aligned. The biggest difference is the trade API and retcode handling. | Strong candidate for equivalence; runtime proof still required. |
| 10 | Split execution SELL | MT4 computes split count from Local_22_do / Local_24_do, loops over chunks, draws SELL orders, then decrements Local_26_do and sleeps 500. See baba.mql4 lines 4365-4455. | MT5 computes split count from sell_remaining_volume / Local_24_do, loops over chunks, sends each trade_engine.Sell, snapshots retcode/order/deal, then decrements sell_remaining_volume and sleeps 500. See baba.mql5 lines 2159-2299. | Same structural split logic; API and retcode differences remain. | Strong candidate for equivalence; runtime proof still required. |
| 11 | Partial fill BUY | The current MT4 source excerpt does not contain an explicit partial-fill branch for OrderSend results. It uses a simple success/failure model around OrderSend and GetLastError. See baba.mql4 lines 4181-4213. | MT5 has an explicit TRADE_RETCODE_DONE_PARTIAL branch that resolves deal volume with HistoryDealSelect/HistoryDealGetDouble, handles unresolvable volume with Sleep(5000)+break, and decrements buy_remaining_volume. See baba.mql5 lines 1970-2004. | The MT5 partial-fill branch is an intentional MT5-native enhancement, not a defect. MT4 does not show an equivalent path in the current excerpt. | Intentional MT5 extension; not an unresolved divergence blocker. |
| 12 | Partial fill SELL | The current MT4 source excerpt does not contain an explicit partial-fill branch. See baba.mql4 lines 4423-4455. | MT5 has an explicit SELL partial-fill branch with deal-volume resolution, anomaly handling, and sell_remaining_volume decrement. See baba.mql5 lines 2214-2248. | The MT5 partial-fill branch is an intentional MT5-native enhancement, not a defect. MT4 does not show an equivalent path in the current excerpt. | Intentional MT5 extension; not an unresolved divergence blocker. |

## Key observations

1. The MT4 and MT5 code share the same high-level structure for:
   - spread gating,
   - split order sizing,
   - retry loop termination,
   - sleep-based retry pacing,
   - basic BUY/SELL order initiation.

2. The current MT5 implementation contains explicit partial-fill handling that is not visible in the current MT4 excerpt. That is the strongest current evidence of a path-level mismatch.

3. The MT4 path relies on OrderSend + GetLastError; the MT5 path relies on CTrade + ResultRetcode/ResultOrder/ResultDeal. These are different execution mechanisms, so runtime instrumentation is still required before claiming equivalence.

## Next evidence step

The next useful proof step is not more MT5 coding; it is runtime-side execution comparison under the 12 scenarios above, with logs capturing retcode, remaining volume, split size, retry count, spread, state flags, and timestamps.
