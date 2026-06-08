# BABA.MQL4 - MASTER OF TRUTH LOGIC REFERENCE
## Complete Core Logic Extraction & Verification Checklist

**Date:** June 7, 2026  
**Version:** 2.12 (MQL4)  
**Purpose:** Master reference for all perfect logic that MUST be identical in MQL5 versions

---

## 1. VERSION & STRUCTURE INFORMATION

### Version Details
```
Version: 2.12
Language: MQL4 (strict mode)
Copyright: Valeriia Mishchenko
Include: Canvas.mqh
Timeframe: M15 (Global_21_in = 15)
Base Magic Number: 84570 (Global_24_in)
UID Range: 0-9
```

### Core Enumerations (MUST MATCH IN MQL5)

**LotSizingEnum:**
```
FixedLots = 0         // Fixed lot from LotSizingValueFixed
LotsBalance = 1       // Dynamic: Balance / LotSizingValueDynamic * 0.01
LotsEquity = 2        // Dynamic: Equity / LotSizingValueDynamic * 0.01
HighRiskPreset = 3    // Deposit load: 1.0% (80% annual)
MidRiskPreset = 4     // Deposit load: 0.5% (40% annual)
LowRiskPreset = 5     // Deposit load: 0.25% (20% annual) [DEFAULT]
LotsDepositLoad = 6   // Deposit load: Custom % (LeYAvmEd7...)
ExtremeRiskPreset = 7 // Deposit load: 1.5% (120% annual)
```

**AllowBuySellEnum:**
```
AllowBuySell0 = 0     // Both buy and sell allowed
AllowBuy1 = 1         // Buy only
AllowSell2 = 2        // Sell only
```

**TP/SL Action Enums (for drawdown/limit handling):**
```
CloseStopTradingFor24h = 0      // Close trades & stop for 24h
CloseStopTradingUntilRestart = 1
IgnoreNewSignals = 2
IgnoreNewUntilRestart = 3
```

**Drawdown Calculation Enum:**
```
TheAccount = 0        // Calculate on entire account
ThisStrategy = 1      // Calculate only this strategy
```

---

## 2. INPUT PARAMETERS (MASTER REFERENCE)

### Risk & Money Management Section
| Parameter | Type | Default | MQL4 Line | Purpose |
|-----------|------|---------|-----------|---------|
| AllowOpeningNewGrid | bool | true | ~49 | Allow new grid entries |
| LotSizingMethod | LotSizingEnum | 5 | ~50 | Select lot sizing method (0-7) |
| LotSizingValueFixed | double | 0.01 | ~51 | Fixed lot size (if method 0) |
| LotSizingValueDynamic | double | 10000 | ~52 | Divisor for balance/equity methods |
| LeYAvmEd7AJTmNuQjxb9ShBRBUCGNFUcTi | double | 0.25 | ~53 | Deposit load % (method 6, or methods 3-7) |
| FixedInitialDeposit | bool | false | ~54 | Use fixed deposit (tester only) |
| MaximumLot | double | 100 | ~55 | Hard limit on lot size |
| AutoSplit | bool | false | ~56 | Split large orders into smaller ones |
| MaximumSpread | double | 10 | ~57 | Don't trade if spread > this (pips) |
| MaximumSlippage | int | 10 | ~58 | Max slippage for order execution (pips) |
| MaximumSymbols | int | 2 | ~59 | Max symbols to trade simultaneously |
| AllowHedging | bool | true | ~60 | Allow buy+sell simultaneously |
| AllowTradingOnHolidays | bool | false | ~61 | Trade on holidays |
| AllowToBuySell | AllowBuySellEnum | 0 | ~62 | Buy only (1), Sell only (2), or Both (0) |
| MinimumFreeMargin | double | 0 | ~63 | Min free margin % threshold (0=disabled) |
| MaximumDrawdown | double | 100 | ~64 | Max floating drawdown % |
| MaximumDrawdownMoney | double | 0 | ~65 | Max floating drawdown in USD (0=disabled) |
| MaximumDrawdownAction | eMaxDrawdownAction | 0 | ~66 | What to do on max drawdown |
| DrawdownCalculation | eDrawdownCalculation | 1 | ~67 | Calculate on account or this strategy |

### Strategy Settings Section
| Parameter | Type | Default | MQL4 Line | Purpose |
|-----------|------|---------|-----------|---------|
| Symbols | string | "AUDNZD,AUDCAD,NZDCAD" | ~69 | Trading symbols (comma-separated) |
| HourToStartTrading | int | 0 | ~70 | Start trading hour (broker time) |
| HourToStopTrading | int | 23 | ~71 | Stop trading hour (broker time) |
| BollingerBandsPeriod | int | 35 | ~72 | Bollinger Bands period |
| RSI_Period | int | 20 | ~73 | RSI period |
| RSI_Value | int | 15 | ~74 | RSI threshold (< 35 for buy, > 65 for sell) |

### TakeProfit Settings Section
| Parameter | Type | Default | MQL4 Line | Purpose |
|-----------|------|---------|-----------|---------|
| InitialTP | double | 10 | ~77 | TP for initial trade (pips) |
| WeightedTP | bool | true | ~78 | Use weighted average TP |
| GridTP | double | 0 | ~79 | TP for grid trades (0 = use InitialTP) |
| BreakEvenAfterThisLevel | int | 0 | ~80 | Break-even after level N (0=disabled) |
| HideTP | bool | false | ~81 | Don't set TP (broker-side) |
| Use_OPO_Method | bool | false | ~82 | Use One-Passes-Other for TP management |
| OPO_TimeFrame | ENUM_TIMEFRAMES | 15 | ~83 | Timeframe for OPO method |
| SmartTP | bool | false | ~84 | Use smart TP logic |
| DoNotAdjustTPUnlessNewGrid | bool | false | ~85 | Only adjust TP on new grid |

### StopLoss Settings Section
| Parameter | Type | Default | MQL4 Line | Purpose |
|-----------|------|---------|-----------|---------|
| GridSL | double | 0 | ~88 | SL pips (0 = 1000 pips) |
| HideSL | bool | false | ~89 | Don't set SL (broker-side) |

### Grid Settings Section
| Parameter | Type | Default | MQL4 Line | Purpose |
|-----------|------|---------|-----------|---------|
| TradeDistance | int | 35 | ~92 | Distance between grid levels (pips) |
| SmartDistance | bool | true | ~93 | Adjust distance based on volatility |
| TradeMultiplier_2nd | double | 1.0 | ~94 | Lot multiplier for level 2 |
| TradeMultiplier_3rd | double | 2.0 | ~95 | Lot multiplier for levels 3-5 |
| TradeMultiplier_6th | double | 1.5 | ~96 | Lot multiplier for levels 6+ |
| MaximumTrades | int | 9 | ~97 | Max grid levels |
| GridLevelToStart | int | 1 | ~98 | Which level to start (1=initial) |
| KeepOriginalProfitLotSize | bool | false | ~99 | Keep original profit level lot size |

### Additional Settings Section
| Parameter | Type | Default | MQL4 Line | Purpose |
|-----------|------|---------|-----------|---------|
| TradeComment | string | "Waka" | ~102 | Order comment |
| UID | int | 0 | ~103 | Unique identifier (0-9) |
| ShowPanel | bool | true | ~104 | Display dashboard panel |

---

## 3. MAGIC NUMBER ENCODING SCHEME (CRITICAL)

### Magic Number Formula
```
Base_ID = Global_24_in (84570) + UID (0-9)
String_Length = StringLen(IntegerToString(Base_ID, 0, ' '))

BUY Initial (Level 0):
  Magic = 10^(String_Length + 2) + Base_ID * 100 + Level
  
BUY Grid (Level 1+):
  Magic = 10^(String_Length + 2) + Base_ID * 100 + Level
  
SELL Initial (Level 0):
  Magic = 10^(String_Length + 2) * 2 + Base_ID * 100 + Level
  
SELL Grid (Level 1+):
  Magic = 10^(String_Length + 2) * 2 + Base_ID * 100 + Level
```

### Magic Number Detection
**Function: lizong_21(symbol, Para_1_in, Para_2_in)**
- Para_1_in: Level (-1 for any, 0+ for specific)
- Para_2_in: 1=BUY, -1=SELL, 0=EITHER
- Uses OrderSelect loop to find matching magic numbers
- Returns: true if position exists, false otherwise

**Function: lizong_22(symbol, Para_1_in, Para_2_in)**
- Returns: Weighted average entry price for matching orders
- Calculation: SUM(entry_price * lots) / SUM(lots)

---

## 4. LOT SIZING LOGIC (ALL 8 METHODS - EXACT FORMULAS)

### Function: lizong_34(string Para_0_st, bool Para_1_bo)
**Purpose:** Calculate lot size based on selected method and symbol

### Method 0: FixedLots
```
resultLot = LotSizingValueFixed
Local_13_do = 0.0 (flag to skip balance/equity methods)
```
**Behavior:** Uses input parameter directly, no calculation

---

### Method 1: LotsBalance
```
Local_13_do = LotSizingValueDynamic (flag: positive value)
Local_12_do = Local_7_do / Local_13_do
Local_11_do = MathRound(Local_12_do * 0.01 / Local_2_do) * Local_2_do
```
**Formula:**
```
lot = ROUND(balance / LotSizingValueDynamic * 0.01 / minLotStep) * minLotStep
```
**Variables:**
- Local_7_do = Balance (AccountInfoDouble: ACCOUNT_BALANCE)
- Local_13_do = LotSizingValueDynamic (10000 default)
- Local_2_do = minLotStep (SymbolInfoDouble: SYMBOL_VOLUME_STEP)

---

### Method 2: LotsEquity
```
Local_13_do = -LotSizingValueDynamic (flag: negative value)
Local_12_do = Local_8_do / (-(Local_13_do))
Local_11_do = MathRound(Local_12_do * 0.01 / Local_2_do) * Local_2_do
```
**Formula:**
```
lot = ROUND(equity / LotSizingValueDynamic * 0.01 / minLotStep) * minLotStep
```
**Variables:**
- Local_8_do = Equity (AccountInfoDouble: ACCOUNT_EQUITY)
- Same as Method 1, but uses equity instead of balance

---

### Method 3: HighRiskPreset (1.0% Deposit Load)
```
if (Local_9_do > 0 && Local_10_do > 0) {
  Local_11_do = FLOOR(100 / Local_10_do * Local_6_do / Local_9_do / 100.0 / Local_2_do) * Local_2_do
} else {
  Error: "Can't calculate lot size, no leverage/margin data"
}
```
**Formula:**
```
lot = FLOOR(100 / marginRequired * balance / leverage * 1.0 / 100 / minLotStep) * minLotStep
```
**Variables:**
- Local_10_do = SYMBOL_MARGIN_INITIAL (margin required per lot)
- Local_6_do = ACCOUNT_BALANCE
- Local_9_do = ACCOUNT_LEVERAGE
- Local_2_do = SYMBOL_VOLUME_STEP
- Load% = 1.0 (hardcoded)

---

### Method 4: MidRiskPreset (0.5% Deposit Load)
```
if (Local_9_do > 0 && Local_10_do > 0) {
  Local_11_do = FLOOR(100 / Local_10_do * Local_6_do / Local_9_do * 0.5 / 100.0 / Local_2_do) * Local_2_do
} else {
  Error: "Can't calculate lot size"
}
```
**Formula:**
```
lot = FLOOR(100 / marginRequired * balance / leverage * 0.5 / 100 / minLotStep) * minLotStep
```
**Only difference from Method 3:** Multiplier is 0.5 instead of 1.0

---

### Method 5: LowRiskPreset (0.25% Deposit Load) [DEFAULT]
```
if (Local_9_do > 0 && Local_10_do > 0) {
  Local_11_do = FLOOR(100 / Local_10_do * Local_6_do / Local_9_do * 0.25 / 100.0 / Local_2_do) * Local_2_do
} else {
  Error: "Can't calculate lot size"
}
```
**Formula:**
```
lot = FLOOR(100 / marginRequired * balance / leverage * 0.25 / 100 / minLotStep) * minLotStep
```
**Only difference from Method 3:** Multiplier is 0.25 instead of 1.0

---

### Method 6: LotsDepositLoad (Custom % Deposit Load)
```
if (LeYAvmEd7... > 0 && Local_9_do > 0 && Local_10_do > 0) {
  Local_11_do = FLOOR(100 / Local_10_do * Local_6_do / Local_9_do * LeYAvmEd7... / 100.0 / Local_2_do) * Local_2_do
} else {
  Error: "Can't calculate lot size"
}
```
**Formula:**
```
lot = FLOOR(100 / marginRequired * balance / leverage * customPercent / 100 / minLotStep) * minLotStep
```
**Special:** Uses input parameter `LeYAvmEd7AJTmNuQjxb9ShBRBUCGNFUcTi` for custom load percentage

---

### Method 7: ExtremeRiskPreset (1.5% Deposit Load)
```
if (Local_9_do > 0 && Local_10_do > 0) {
  Local_11_do = FLOOR(100 / Local_10_do * Local_6_do / Local_9_do * 1.5 / 100.0 / Local_2_do) * Local_2_do
} else {
  Error: "Can't calculate lot size"
}
```
**Formula:**
```
lot = FLOOR(100 / marginRequired * balance / leverage * 1.5 / 100 / minLotStep) * minLotStep
```
**Only difference from Method 3:** Multiplier is 1.5 instead of 1.0 (highest risk)

---

### Lot Sizing Final Adjustments (ALL METHODS)

**After method calculation:**

1. **Apply minimum lot:**
   ```
   if (resultLot < minLot)
     resultLot = minLot
   ```

2. **Apply maximum lot:**
   ```
   if (resultLot > MaximumLot)
     resultLot = MaximumLot
   ```

3. **Apply symbol maximum:**
   ```
   if (resultLot > symbolMaxLot)
     resultLot = symbolMaxLot
   ```

4. **Normalize to symbol's VOLUME_STEP:**
   ```
   if (symbolVolumeStep ~= 0.001)   // 0.001001 to 0.000999
     resultLot = NormalizeDouble(resultLot, 3)
   if (symbolVolumeStep ~= 0.01)    // 0.010001 to 0.009999
     resultLot = NormalizeDouble(resultLot, 2)
   if (symbolVolumeStep ~= 0.1)     // 0.100001 to 0.099999
     resultLot = NormalizeDouble(resultLot, 1)
   if (symbolVolumeStep ~= 1.0)     // 1.000001 to 0.999999
     resultLot = NormalizeDouble(resultLot, 0)
   ```

---

## 5. GRID PROGRESSION & LOT MULTIPLIERS

### Function: lizong_36(symbol, baseLot, level, previousLot)
**Purpose:** Calculate actual lot size for grid level N with multipliers

### Multiplier Logic
```
Level 1 (2nd trade):     multiplier = TradeMultiplier_2nd (1.0)
Level 2-4 (3rd-5th):     multiplier = accumulate TradeMultiplier_3rd (2.0 each)
Level 5+ (6th+):         multiplier = accumulate TradeMultiplier_6th (1.5 each)
```

### Example Progression (Default Multipliers)
```
Level 1: baseLot * 1.0 = 1.0
Level 2: 1.0 * 2.0 = 2.0
Level 3: 2.0 * 2.0 = 4.0
Level 4: 4.0 * 2.0 = 8.0
Level 5: 8.0 * 1.5 = 12.0
Level 6: 12.0 * 1.5 = 18.0
Level 7: 18.0 * 1.5 = 27.0
Level 8: 27.0 * 1.5 = 40.5
Level 9: 40.5 * 1.5 = 60.75
```

### GridLevelToStart Special Logic
**If GridLevelToStart > 1:**
- Only apply multipliers starting from specified level
- Levels before GridLevelToStart use standard multiplier logic
- Levels at/after GridLevelToStart use different calculation

---

## 6. GRID ENTRY TRIGGER LOGIC

### Function: lizong_37(int symbolIndex)
**Purpose:** Check conditions for grid entry and place orders

### BUY Grid Entry Logic
```
if (lizong_21(symbol, 0, 1))  // Initial BUY exists
{
  entry_price = lizong_24(symbol, 0, 1)  // Get weighted entry
  
  for (level = 1; level <= MaximumTrades - 1; level++)
  {
    grid_distance = TradeDistance * level  // 35, 70, 105... pips
    point_multiplier = symbol_point * 10   // Convert pips to price
    price_distance = grid_distance * point_multiplier
    
    // Check if price has moved down enough
    if (current_bid_price < entry_price - price_distance)
    {
      // Check grid level doesn't already exist
      if (!lizong_21(symbol, level, 1))
      {
        // Calculate lot for this level
        lot = lizong_36(symbol, baseLot, level, prevLot)
        
        // Place BUY order
        if (AutoSplit && lot > maxLot)
          Split lot into multiple orders
        else
          Place single order
      }
    }
  }
}
```

### SELL Grid Entry Logic
```
if (lizong_21(symbol, 0, -1))  // Initial SELL exists
{
  entry_price = lizong_24(symbol, 0, -1)
  
  for (level = 1; level <= MaximumTrades - 1; level++)
  {
    grid_distance = TradeDistance * level
    price_distance = grid_distance * point_multiplier
    
    // Check if price has moved up enough
    if (current_ask_price > entry_price + price_distance)
    {
      if (!lizong_21(symbol, level, -1))
      {
        lot = lizong_36(symbol, baseLot, level, prevLot)
        
        if (AutoSplit && lot > maxLot)
          Split lot
        else
          Place single order
      }
    }
  }
}
```

### Grid Entry Conditions (ALL MUST BE TRUE)
1. Initial position exists (level 0)
2. Price moved by grid distance
3. Grid level doesn't already exist
4. Global_22_a_168_ko[symbolIndex].bo_10 == false (not locked)

---

## 7. TAKE PROFIT CALCULATION

### Function: lizong_40(symbolIndex, closingPrice, direction, Para_3, gridLevel)
**Direction:** 1 = BUY, -1 = SELL

### TP Calculation Logic
```
TP_pips = InitialTP
TP_points = TP_pips * symbol_point * 10

if (direction == 1)  // BUY
  TP = closingPrice + TP_points
else                 // SELL
  TP = closingPrice - TP_points
  
return NormalizeDouble(TP, symbol_digits)
```

### Weighted TP Logic (If WeightedTP = true)
```
if (WeightedTP && initial_BUY_exists)
{
  // Calculate weighted average entry for all BUY levels
  total_weighted_entry = SUM(entry_price * lots)
  total_lots = SUM(lots)
  weighted_entry = total_weighted_entry / total_lots
  
  // Adjust TP from weighted entry instead of current level
  TP_adjustment = (TP - closing_price) * (current_level_lots / total_lots)
  TP_new = weighted_entry + TP_adjustment
}
```

### SmartTP Logic (If SmartTP = true)
```
If GridLevelToStart == 1 && initial_level_has_profit:
  {
    if (level_2_doesn't_exist)
      TP = entry + (TP_pips/100) * (level - 2) * symbol_point * 10
    else if (level_5_doesn't_exist)
      TP = entry + (TP_pips/100) * symbol_point * 10
    else
      TP = entry + (TP_pips/100 / 2) * symbol_point * 10
  }
```

---

## 8. STOP LOSS CALCULATION

### Function: lizong_41(symbolIndex, entryPrice, direction)
**Direction:** 1 = BUY, -1 = SELL

### SL Calculation Logic
```
SL_pips = (GridSL == 0) ? 1000 : GridSL
SL_points = SL_pips * symbol_point * 10

if (direction == 1)  // BUY
  SL = entryPrice - SL_points
else                 // SELL
  SL = entryPrice + SL_points
  
return NormalizeDouble(SL, symbol_digits)
```

### Special Cases
```
if (SL < 0)
  SL = 0 (prevent negative prices)
  
if (!HideSL)
  Set SL on broker
else
  SL = 0 (hidden)
```

---

## 9. POSITION MODIFICATION LOGIC

### Function: lizong_38 (BUY modification), lizong_39 (SELL modification)
**Purpose:** Update TP/SL after grid entries

### Modification Flow
```
1. Check DoNotAdjustTPUnlessNewGrid timing
2. Recalculate weighted entry if new grid level opened
3. Recalculate TP based on current logic
4. Recalculate SL based on current logic
5. Validate TP/SL changes (must differ by minimum)
6. Attempt OrderModify with retry logic
7. Sleep between retries (5 seconds)
8. Handle specific errors (132, 10018, 4756)
```

### Retry Logic
```
Max attempts = 5
Retry on:
  - Error 4 (TRADE_RETCODE_REQUOTE)
  - Error 129 (TRADE_RETCODE_INVALID_PRICE)
  - Error 132 (TRADE_RETCODE_TRADINGDISABLED)
  - Error 10018 (TRADE_RETCODE_MARKET_CLOSED)
  - Error 4756 (TRADE_RETCODE_TIMEOUT)

Sleep times:
  - Between attempts: 5 seconds
  - After critical error: 15 seconds
```

---

## 10. MAIN TRADING LOOP

### Function: OnTick()
**Execution Frequency:** Every tick

### Tick Loop Logic
```
FOR each symbol in symbol_list:
{
  // Check if new M15 bar
  if (iTime(symbol, M15) != last_M15_time)
  {
    last_M15_time = iTime(symbol, M15)
    
    // 1. Update indicators (Bollinger Bands, RSI)
    lizong_32(symbolIndex)
    
    if (IsTradeAllowed())
    {
      if (Terminal_can_trade && Expert_trading_allowed && (Testing || Optimization))
      {
        // 2. Check grid entry conditions
        lizong_37(symbolIndex)  // Place grid orders
        
        // 3. Close positions on TP/SL
        lizong_25(symbolIndex)  // BUY close logic
        lizong_26(symbolIndex)  // SELL close logic
      }
    }
  }
  
  // Check OPO TimeFrame (if configured)
  if (iTime(symbol, OPO_TimeFrame) != last_OPO_time)
  {
    last_OPO_time = iTime(symbol, OPO_TimeFrame)
    Global_22_a_168_ko[symbolIndex].bo_11 = false
  }
}

// 4. Update drawdown/limits
lizong_35()
```

### OnTimer() Function
**Frequency:** Every 5 seconds (if not testing)

```
if (IsTesting || IsOptimization)
  return  // Skip in backtest

FOR each symbol:
{
  // Pre-load indicator data
  iTime(symbol, M15)
  iTime(symbol, OPO_TimeFrame)
}

// Update dashboard
lizong_49(false)
```

---

## 11. INDICATOR SETUP & SIGNAL GENERATION

### Bollinger Bands
```
Period: 35 (BollingerBandsPeriod)
StandardDev: 2
Applied to: Close price
Used for: Initial grid signal detection
Condition: Close < Lower Band → BUY signal
           Close > Upper Band → SELL signal
```

### RSI
```
Period: 20 (RSI_Period)
Threshold: 15 (RSI_Value parameter)
BUY trigger:  RSI < 35
SELL trigger: RSI > 65
Confirmation: RSI < threshold (15) for additional confirmation
```

### ATR (Volatility)
```
Used for: SmartDistance volatility adjustment
Purpose: Vary grid distance based on market volatility
```

---

## 12. CRITICAL CONSTANTS & GLOBALS

| Global | Type | Value | Purpose |
|--------|------|-------|---------|
| Global_21_in | int | 15 | Working timeframe (M15) |
| Global_24_in | int | 84570 | Base magic number |
| Global_25_do | double | 0.0000001 | Near-zero threshold |
| Global_39_bo | bool | true | Auto-detect grid logic |
| AutoSplit | bool | false | Split large orders |
| KeepOriginalProfitLotSize | bool | false | Preserve level 1 lot |

---

## 13. CLOSING & POSITION MANAGEMENT

### Close Conditions
```
BUY Close (lizong_25):
  if (position_profit >= InitialTP)
    Close all lots

SELL Close (lizong_26):
  if (position_profit >= InitialTP)
    Close all lots

Manual Close (chart events):
  On chart click, toggle position (open/close)
```

### Position Detection
```
By Symbol: OrderSymbol() == target_symbol
By Level: (Magic / 100) % 100 == level
By Side: OrderType() == 0 (BUY) or 1 (SELL)
By Strategy: (Magic / 100) / 10000 == Base_ID
```

---

## 14. KEY FORMULAS & CONSTANTS

### Point/Pip Conversion
```
Point = 1 / 10^(symbol_digits)
Pips = Point * 10
Price_change = pips * Point * 10

Example (AUDCAD, 5 digits):
  Point = 0.00001
  10 pips = 10 * 0.00001 * 10 = 0.001
```

### Normalized Double Formatting
```
0.001 steps (3 decimals): NormalizeDouble(value, 3)
0.01 steps (2 decimals):  NormalizeDouble(value, 2)
0.1 steps (1 decimal):    NormalizeDouble(value, 1)
1.0 steps (0 decimals):   NormalizeDouble(value, 0)
```

---

## 15. ERROR HANDLING & LOGGING

### Print Statements Pattern
```
Print(TradeComment + " " + Symbol + ": " + Message)
```

### Error Codes Referenced
```
132: Trading disabled
10018: Market closed
4756: Timeout
137: Volume changed
1: No error
3: Mutual exclusion
12: Not enough money
13: No connection
```

---

**END OF MASTER REFERENCE**

This document represents the COMPLETE and PERFECT logic from baba.mql4 v2.12.
Every function, formula, and constant must match identically in MQL5 versions for logic parity certification.
