# REBUILT FORENSIC EVIDENCE

Extraction timestamp: 2026-06-07
Source file: baba.mql5

## REQ-1 Retcode Snapshot Timing

BUY current source excerpt (lines 1952-1956)
```cpp
              bool buy_send_result = trade_engine.Buy(Local_14_do, Local_1_st, Local_7_do, tmp_do_18, tmp_do_17, tmp_st_16);

              Local_5_in = (int)trade_engine.ResultRetcode();
              Local_16_lo = (long)trade_engine.ResultOrder();
              Local_32_lo = (long)trade_engine.ResultDeal();
```

SELL current source excerpt (lines 2196-2200)
```cpp
              bool sell_send_result = trade_engine.Sell(Local_28_do, Local_1_st, Local_21_do, tmp_do_38, tmp_do_37, tmp_st_36);

              Local_31_in = (int)trade_engine.ResultRetcode();
              Local_30_lo = (long)trade_engine.ResultOrder();
              Local_33_lo = (long)trade_engine.ResultDeal();
```

## REQ-2 DV-A Partial Fill Handling

BUY current source excerpt (lines 1970-1988)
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
```

SELL current source excerpt (lines 2214-2232)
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
```

## REQ-3 S2 Remaining Volume Ownership

BUY current source excerpt (lines 1860, 1915-1928, 1998-2004)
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

                buy_remaining_volume = buy_remaining_volume - resolved_deal_volume;
```

SELL current source excerpt (lines 2104, 2159-2172, 2242-2248)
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

                sell_remaining_volume = sell_remaining_volume - resolved_deal_volume;
```

## REQ-4 P1-A State Persistence

BUY current source excerpt (lines 1958-1968, 2020-2030)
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

## REQ-5 Sleep Ordering

Current source excerpts (lines 1987, 2055, 2231, 2299)
```cpp
                  Sleep(5000);
              Sleep(500);
```

## REQ-6 Price Refresh

BUY current source excerpt (lines 1863-1869)
```cpp
      do
      {
        ask_price = SymbolInfoDouble(Local_1_st, SYMBOL_ASK);
        bid_price = SymbolInfoDouble(Local_1_st, SYMBOL_BID);
        point = SymbolInfoDouble(Local_1_st, SYMBOL_POINT);
        Local_2_do = (ask_price - bid_price) / point;
        Local_7_do = ask_price;
```

SELL current source excerpt (lines 2107-2113)
```cpp
      do
      {
        ask_price = SymbolInfoDouble(Local_1_st, SYMBOL_ASK);
        bid_price = SymbolInfoDouble(Local_1_st, SYMBOL_BID);
        point = SymbolInfoDouble(Local_1_st, SYMBOL_POINT);
        Local_17_do = (ask_price - bid_price) / point;
        Local_21_do = bid_price;
```

## REQ-7 Fatal Bucket Routing

BUY current source excerpt (lines 2020-2030)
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

## REQ-8 No Wrapper Leakage

Direct BUY/SELL current excerpts (lines 1952, 2196)
```cpp
              bool buy_send_result = trade_engine.Buy(Local_14_do, Local_1_st, Local_7_do, tmp_do_18, tmp_do_17, tmp_st_16);
              bool sell_send_result = trade_engine.Sell(Local_28_do, Local_1_st, Local_21_do, tmp_do_38, tmp_do_37, tmp_st_36);
```
