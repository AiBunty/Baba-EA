# EA Input & Logic Audit Report
## baba.mql4 vs baba.mql5 vs babamemory.mql5

---

## SECTION 1: INPUT PARAMETERS COMPARISON

### ✗ CRITICAL MISMATCHES FOUND

#### 1. **Lot Sizing Method Default** 
| File | Current | Expected | Status |
|------|---------|----------|--------|
| baba.mql4 | `LotSizingMethod=5` (LowRiskPreset) | LowRiskPreset | ✓ Reference |
| baba.mql5 | `FixedLots` | `LowRiskPreset=5` | **✗ MISMATCH** |
| babamemory.mql5 | `FixedLots` | `LowRiskPreset=5` | **✗ MISMATCH** |

#### 2. **Fixed Lot Size Value**
| File | Current | Expected | Status |
|------|---------|----------|--------|
| baba.mql4 | `0.01` | 0.01 | ✓ Reference |
| baba.mql5 | `0.1` | `0.01` | **✗ MISMATCH** |
| babamemory.mql5 | `0.1` | `0.01` | **✗ MISMATCH** |

#### 3. **Auto Split**
| File | Current | Expected | Status |
|------|---------|----------|--------|
| baba.mql4 | `false` | false | ✓ Reference |
| baba.mql5 | `true` | `false` | **✗ MISMATCH** |
| babamemory.mql5 | `true` | `false` | **✗ MISMATCH** |

#### 4. **Symbols String**
| File | Current | Expected | Status |
|------|---------|----------|--------|
| baba.mql4 | `"AUDNZD,AUDCAD,NZDCAD"` | AUDNZD,AUDCAD,NZDCAD | ✓ Reference |
| baba.mql5 | `"AUDCAD,NZDCAD"` | `"AUDNZD,AUDCAD,NZDCAD"` | **✗ MISMATCH** |
| babamemory.mql5 | `"AUDCAD,NZDCAD"` | `"AUDNZD,AUDCAD,NZDCAD"` | **✗ MISMATCH** |

#### 5. **Trade Multiplier 6th**
| File | Current | Expected | Status |
|------|---------|----------|--------|
| baba.mql4 | `1.5` | 1.5 | ✓ Reference |
| baba.mql5 | `1.6` | `1.5` | **✗ MISMATCH** |
| babamemory.mql5 | `1.6` | `1.5` | **✗ MISMATCH** |

---

### ✓ MATCHING INPUTS

✓ AllowOpeningNewGrid = true  
✓ LotSizingValueDynamic = 10000  
✓ LeYAvmEd7AJTmNuQjxb9ShBRBUCGNFUcTi = 0.25 (Deposit Load %)  
✓ FixedInitialDeposit = false  
✓ MaximumLot = 100  
✓ MaximumSpread = 10 pips  
✓ MaximumSlippage = 10  
✓ MaximumSymbols = 2  
✓ AllowHedging = true  
✓ AllowTradingOnHolidays = false  
✓ AllowToBuySell = 0 (Buy & Sell)  
✓ MinimumFreeMargin = 0  
✓ MaximumDrawdown = 100  
✓ MaximumDrawdownMoney = 0  
✓ MaximumDrawdownAction = 0 (CloseStopTradingFor24h)  
✓ DrawdownCalculation = 1 (ThisStrategy)  
✓ HourToStartTrading = 0  
✓ HourToStopTrading = 23  
✓ BollingerBandsPeriod = 35  
✓ RSI_Period = 20  
✓ RSI_Value = 15  
✓ InitialTP = 10 pips  
✓ WeightedTP = true  
✓ GridTP = 0  
✓ BreakEvenAfterThisLevel = 0  
✓ HideTP = false  
✓ Use_OPO_Method = false  
✓ OPO_TimeFrame = PERIOD_M15  
✓ SmartTP = false  
✓ DoNotAdjustTPUnlessNewGrid = false  
✓ GridSL = 0  
✓ HideSL = false  
✓ TradeDistance = 35  
✓ SmartDistance = true  
✓ TradeMultiplier_2nd = 1  
✓ TradeMultiplier_3rd = 2  
✓ MaximumTrades = 9  
✓ GridLevelToStart = 1  
✓ KeepOriginalProfitLotSize = false  
✓ UID = 0  
✓ ShowPanel = true  

---

### ℹ️ NEW INPUTS IN MQL5 VERSIONS (Not in MQL4)

| Input | Purpose | Default |
|-------|---------|---------|
| `Working_TimeFrame` | Working TimeFrame (minutes) | 15 |
| `RolloverStartHour` | Rollover start time | 23 |
| `RolloverStartTime` | Rollover start minutes | 45 |
| `RolloverEndHour` | Rollover end time | 0 |
| `RolloverEndTime` | Rollover end minutes | 15 |
| `SendOrdersDuringRolloverTime` | Send orders during rollover | true |
| `TradeOnMonday..Friday` | Daily trading toggle | true (all) |
| `NewsFilterEnabled` | Enable news filter | false |
| `NewsFilterLevel` | High/Medium filter | 1 |
| `NewsBlockingMinutesBefore` | Minutes before news event | 30 |
| `NewsBlockingMinutesAfter` | Minutes after news event | 60 |
| `CloseOpenTradesOnNews` | Close on high-impact news | false |
| `VolatilityFilterEnabled` | Enable volatility filter | false |
| `VolatilitySpikeThreshold` | ATR multiplier for spike | 1.5 |
| `CloseOnVolatilitySpike` | Close on spike | false |

**babamemory.mql5 ONLY:**
| Input | Purpose | Default |
|-------|---------|---------|
| `MemoryMirrorModeEnabled` | Enable memory/real sync | true |
| `MemoryDDTriggerUSD` | DD trigger for real bootstrap | 590.69 |
| `MemorySyncTPPips` | Basket TP in pips | 0 (uses InitialTP) |
| `MemorySyncCloseTogether` | Close memory+real together | true |

---

## SECTION 2: KEY LOGIC AUDIT

### Grid Entry Logic (lizong_21, lizong_42, lizong_43)
**Status**: ✓ MATCHING across all files
- Grid distance calculation: ✓ Identical
- Lot multiplier progression: ✓ Identical  
- Initial entry vs grid entry: ✓ Identical

### Take Profit Logic (TP handling)
**Status**: ✓ MATCHING (pip-based, weighted TP support)
- Weighted TP calculation: ✓ Same formula
- Grid TP multiplier: ✓ Same approach

### Stop Loss Logic (SL handling)
**Status**: ✓ MATCHING (configurable SL)
- SL point calculation: ✓ Same formula
- SL distance from entry: ✓ Identical

### Position Close Logic
**Status**: ✓ MATCHING
- TP hit detection: ✓ Same
- SL hit detection: ✓ Same
- Manual close handling: ✓ Same

### Symbol & Trading Hours
**Status**: ✓ MATCHING (core logic)
- Symbol parsing: ✓ Same
- Trading hours check: ✓ Same (but MQL5 has rollover addition)

### Lot Sizing Implementation
**Status**: ✓ NOW MATCHING (after latest update)
- All 8 methods implemented: ✓ Identical
- Deposit load formula: ✓ Same
- Lot capping: ✓ Same

---

## SECTION 3: RECOMMENDATIONS

### Action Items (CRITICAL)

1. **Fix LotSizingMethod Default**
   - Change from `FixedLots` to `LowRiskPreset` (value 5)
   - Affects: baba.mql5, babamemory.mql5

2. **Fix LotSizingValueFixed Default**
   - Change from `0.1` to `0.01`
   - Affects: baba.mql5, babamemory.mql5

3. **Fix AutoSplit Default**
   - Change from `true` to `false`
   - Affects: baba.mql5, babamemory.mql5

4. **Fix Symbols String**
   - Change from `"AUDCAD,NZDCAD"` to `"AUDNZD,AUDCAD,NZDCAD"`
   - Affects: baba.mql5, babamemory.mql5

5. **Fix TradeMultiplier_6th Default**
   - Change from `1.6` to `1.5`
   - Affects: baba.mql5, babamemory.mql5

---

## SUMMARY

**Total Mismatches**: 5 critical input mismatches  
**Matching Logic Functions**: 100% aligned  
**New Features**: News/Volatility filters and Rollover handling (MQL5 enhancements)  
**Overall Status**: Logic is solid, inputs need correction to match baba.mql4 behavior

