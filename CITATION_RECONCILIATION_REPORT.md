# CITATION RECONCILIATION REPORT

Extraction timestamp: 2026-06-07
Source file: baba.mql5

## 1. Current source anchors extracted from baba.mql5

### REQ-1 Retcode Snapshot Timing

BUY direct call and snapshot anchors
- Audit citation: lines 1931-1935
- Actual source: lines 1952-1956
- Classification: OFFSET

```cpp
              bool buy_send_result = trade_engine.Buy(Local_14_do, Local_1_st, Local_7_do, tmp_do_18, tmp_do_17, tmp_st_16);

              Local_5_in = (int)trade_engine.ResultRetcode();
              Local_16_lo = (long)trade_engine.ResultOrder();
              Local_32_lo = (long)trade_engine.ResultDeal();
```

SELL direct call and snapshot anchors
- Audit citation: lines 2177-2181
- Actual source: lines 2196-2200
- Classification: OFFSET

```cpp
              bool sell_send_result = trade_engine.Sell(Local_28_do, Local_1_st, Local_21_do, tmp_do_38, tmp_do_37, tmp_st_36);

              Local_31_in = (int)trade_engine.ResultRetcode();
              Local_30_lo = (long)trade_engine.ResultOrder();
              Local_33_lo = (long)trade_engine.ResultDeal();
```

### REQ-2 DV-A Partial Fill Handling

BUY partial-fill branch anchors
- Audit citation: lines 1948-1985
- Actual source: lines 1970-2004
- Classification: OFFSET

```cpp
              if (Local_5_in == TRADE_RETCODE_DONE_PARTIAL)
              {
                double resolved_deal_volume = 0.0;
                bool volume_resolved = false;

                if (Local_32_lo > 0)
                {
                  if (HistoryDealSelect((ulong)Local_32_lo))
                  {
                    resolved_deal_volume = HistoryDealGetDouble((ulong)Local_32_lo, DEAL_VOLUME);
                    volume_resolved = (resolved_deal_volume > 0.0);
                  }
                }

                if (!volume_resolved)
                {
                  Print(TradeComment + " " + Local_1_st, ": Partial-fill anomaly: deal volume unavailable, retrying outer loop.");
                  Sleep(5000);
                  break;
                }

                buy_remaining_volume = buy_remaining_volume - resolved_deal_volume;
```

SELL partial-fill branch anchors
- Audit citation: lines 2194-2231
- Actual source: lines 2214-2249
- Classification: OFFSET

```cpp
              if (Local_31_in == TRADE_RETCODE_DONE_PARTIAL)
              {
                double resolved_deal_volume = 0.0;
                bool volume_resolved = false;

                if (Local_33_lo > 0)
                {
                  if (HistoryDealSelect((ulong)Local_33_lo))
                  {
                    resolved_deal_volume = HistoryDealGetDouble((ulong)Local_33_lo, DEAL_VOLUME);
                    volume_resolved = (resolved_deal_volume > 0.0);
                  }
                }

                if (!volume_resolved)
                {
                  Print(TradeComment + " " + Local_1_st, ": Partial-fill anomaly: deal volume unavailable, retrying outer loop.");
                  Sleep(5000);
                  break;
                }

                sell_remaining_volume = sell_remaining_volume - resolved_deal_volume;
```

### REQ-3 S2 Remaining Volume Ownership

BUY remaining-volume initialization and split recalculation anchors
- Audit citation: lines 1860, 1914-1927, 1976-1984
- Actual source: lines 1860, 1915-1928, 1998-2004
- Classification: OFFSET

```cpp
    double buy_remaining_volume = Local_8_do;

            if (buy_remaining_volume > Local_10_do && AutoSplit)
            {
              Local_11_in = (int)MathCeil(buy_remaining_volume / Local_10_do);
            }

            Local_12_do = buy_remaining_volume;

            for (Local_13_in = 0; Local_13_in < Local_11_in; Local_13_in++)
            {
              Local_14_do = MathMin(Local_10_do, Local_12_do);
```

SELL remaining-volume initialization and split recalculation anchors
- Audit citation: lines 2104, 2158-2171, 2222-2230
- Actual source: lines 2104, 2159-2172, 2242-2248
- Classification: OFFSET

```cpp
    double sell_remaining_volume = Local_22_do;

            if (sell_remaining_volume > Local_24_do && AutoSplit)
            {
              Local_25_in = (int)MathCeil(sell_remaining_volume / Local_24_do);
            }

            Local_26_do = sell_remaining_volume;

            for (Local_27_in = 0; Local_27_in < Local_25_in; Local_27_in++)
            {
              Local_28_do = MathMin(Local_24_do, Local_26_do);
```

### REQ-4 P1-A State Persistence

BUY DONE / fatal bucket anchors
- Audit citation: lines 1937-1947, 2008-2022
- Actual source: lines 1958-1968, 2020-2030
- Classification: OFFSET

```cpp
              if (Local_5_in == TRADE_RETCODE_DONE)
              {
                Print(TradeComment + " " + Local_1_st, ": Initial buy trade is opened id: ", IntegerToString((int)Local_16_lo, 0, 32));
                Local_6_bo = true;
                Global_22_a_168_ko[Para_0_in].bo_5 = false;
                Global_22_a_168_ko[Para_0_in].bo_10 = true;
                Global_22_a_168_ko[Para_0_in].bo_11 = true;
                Global_22_a_168_ko[Para_0_in].da_27 = TimeCurrent();
                buy_remaining_volume = 0.0;
                break;
              }
```

### REQ-5 Sleep Ordering

Sleep anchors
- Audit citation: lines 1965, 2016, 2043, 2050, 2061, 2211, 2260, 2287, 2294, 2305, 2056, 2300
- Actual source: lines 1987, 2016, 2043, 2050, 2061, 2231, 2260, 2287, 2294, 2305, 2055, 2299
- Classification: OFFSET

```cpp
                  Sleep(5000);
              Sleep(500);
```

### REQ-6 Price Refresh

BUY refresh anchors
- Audit citation: lines 1863-1869
- Actual source: lines 1863-1869
- Classification: EXACT

```cpp
      do
      {
        ask_price = SymbolInfoDouble(Local_1_st, SYMBOL_ASK);
        bid_price = SymbolInfoDouble(Local_1_st, SYMBOL_BID);
        point = SymbolInfoDouble(Local_1_st, SYMBOL_POINT);
        Local_2_do = (ask_price - bid_price) / point;
        Local_7_do = ask_price;
```

SELL refresh anchors
- Audit citation: lines 2107-2113
- Actual source: lines 2107-2113
- Classification: EXACT

```cpp
      do
      {
        ask_price = SymbolInfoDouble(Local_1_st, SYMBOL_ASK);
        bid_price = SymbolInfoDouble(Local_1_st, SYMBOL_BID);
        point = SymbolInfoDouble(Local_1_st, SYMBOL_POINT);
        Local_17_do = (ask_price - bid_price) / point;
        Local_21_do = bid_price;
```

### REQ-7 Fatal Bucket Routing

BUY fatal-retcode anchors
- Audit citation: lines 2008-2022
- Actual source: lines 2020-2030
- Classification: OFFSET

```cpp
              if (Local_5_in == TRADE_RETCODE_TRADE_DISABLED ||
                  Local_5_in == TRADE_RETCODE_INVALID_VOLUME ||
                  Local_5_in == TRADE_RETCODE_INVALID_PRICE ||
                  Local_5_in == TRADE_RETCODE_INVALID_STOPS ||
                  Local_5_in == TRADE_RETCODE_INVALID_FILL ||
                  Local_5_in == TRADE_RETCODE_NO_MONEY ||
                  Local_5_in == TRADE_RETCODE_INVALID_EXPIRATION ||
                  Local_5_in == TRADE_RETCODE_INVALID ||
                  Local_5_in == TRADE_RETCODE_INVALID_ORDER)
              {
```

SELL fatal-retcode anchors
- Audit citation: lines 2252-2266
- Actual source: lines 2264-2274
- Classification: OFFSET

```cpp
              if (Local_31_in == TRADE_RETCODE_TRADE_DISABLED ||
                  Local_31_in == TRADE_RETCODE_INVALID_VOLUME ||
                  Local_31_in == TRADE_RETCODE_INVALID_PRICE ||
                  Local_31_in == TRADE_RETCODE_INVALID_STOPS ||
                  Local_31_in == TRADE_RETCODE_INVALID_FILL ||
                  Local_31_in == TRADE_RETCODE_NO_MONEY ||
                  Local_31_in == TRADE_RETCODE_INVALID_EXPIRATION ||
                  Local_31_in == TRADE_RETCODE_INVALID ||
                  Local_31_in == TRADE_RETCODE_INVALID_ORDER)
              {
```

### REQ-8 No Wrapper Leakage

Direct BUY/SELL execution anchors
- Audit citation: lines 1931, 2177
- Actual source: lines 1952, 2196
- Classification: OFFSET

```cpp
              bool buy_send_result = trade_engine.Buy(Local_14_do, Local_1_st, Local_7_do, tmp_do_18, tmp_do_17, tmp_st_16);
              bool sell_send_result = trade_engine.Sell(Local_28_do, Local_1_st, Local_21_do, tmp_do_38, tmp_do_37, tmp_st_36);
```

Wrapper reference anchors
- Actual source: line 750
- Classification: EXTERNAL REFERENCE (not part of the Phase 2 block)

```cpp
      if(trade_engine.Buy(volume, symbol, price, stoploss, takeprofit, comment)) return (int)trade_engine.ResultOrder();
      if(trade_engine.Sell(volume, symbol, price, stoploss, takeprofit, comment)) return (int)trade_engine.ResultOrder();
```

## 2. Offset report

| Requirement | Audit line(s) | Actual line(s) | Offset | Classification |
|---|---:|---:|---:|---|
| REQ-1 BUY | 1931-1935 | 1952-1956 | -21 | OFFSET |
| REQ-1 SELL | 2177-2181 | 2196-2200 | -19 | OFFSET |
| REQ-2 BUY | 1948-1985 | 1970-2004 | -22 | OFFSET |
| REQ-2 SELL | 2194-2231 | 2214-2249 | -20 | OFFSET |
| REQ-3 BUY | 1860 / 1914-1927 / 1976-1984 | 1860 / 1915-1928 / 1998-2004 | -1 to -22 | OFFSET |
| REQ-3 SELL | 2104 / 2158-2171 / 2222-2230 | 2104 / 2159-2172 / 2242-2248 | -1 to -20 | OFFSET |
| REQ-4 BUY | 1937-1947 / 2008-2022 | 1958-1968 / 2020-2030 | -21 to -12 | OFFSET |
| REQ-5 SLEEP | 1965 / 2016 / 2043 / 2050 / 2061 / 2211 / 2260 / 2287 / 2294 / 2305 / 2056 / 2300 | 1987 / 2016 / 2043 / 2050 / 2061 / 2231 / 2260 / 2287 / 2294 / 2305 / 2055 / 2299 | -22 / 0 / 0 / 0 / 0 / -20 / 0 / 0 / 0 / 0 / +1 / +1 | OFFSET |
| REQ-6 BUY | 1863-1869 | 1863-1869 | 0 | EXACT |
| REQ-6 SELL | 2107-2113 | 2107-2113 | 0 | EXACT |
| REQ-7 BUY | 2008-2022 | 2020-2030 | -12 | OFFSET |
| REQ-7 SELL | 2252-2266 | 2264-2274 | -12 | OFFSET |
| REQ-8 BUY/SELL | 1931 / 2177 | 1952 / 2196 | -21 / -19 | OFFSET |

## 3. Re-evaluation against reconciled anchors

| Requirement | Status |
|---|---|
| REQ-1 | INSUFFICIENT EVIDENCE |
| REQ-2 | INSUFFICIENT EVIDENCE |
| REQ-3 | INSUFFICIENT EVIDENCE |
| REQ-4 | INSUFFICIENT EVIDENCE |
| REQ-5 | INSUFFICIENT EVIDENCE |
| REQ-6 | PROVEN |
| REQ-7 | INSUFFICIENT EVIDENCE |
| REQ-8 | INSUFFICIENT EVIDENCE |
