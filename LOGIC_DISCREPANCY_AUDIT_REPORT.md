# COMPREHENSIVE LOGIC DISCREPANCY AUDIT
## baba.mql5 vs babamemory.mql5 vs baba.mql4 (Master of Truth)

**Date:** June 7, 2026  
**Audit Date:** Phase 8  
**Status:** CRITICAL ISSUES FOUND  

---

## EXECUTIVE SUMMARY

After comprehensive line-by-line analysis comparing both MQL5 versions against baba.mql4 Master Reference, the following **CRITICAL LOGIC GAPS** were identified:

| Category | Issue | Severity | Impact | Status |
|----------|-------|----------|--------|--------|
| Grid Entry | Simplified logic (missing AutoSplit, pricing complexity) | HIGH | May affect grid placement | ⚠️ NEEDS FIX |
| TP/SL Modification | Extreme simplification (missing WeightedTP, SmartTP, retry logic) | CRITICAL | Position management broken | ⚠️ NEEDS FIX |
| Lot Normalization | Missing symbol-based decimal formatting | MEDIUM | Incorrect lot precision | ⚠️ NEEDS FIX |
| Grid Level Start | GridLevelToStart logic missing | HIGH | Level starting broken | ⚠️ NEEDS FIX |
| Drawdown Calculation | Simplified logic (missing complex condition checks) | MEDIUM | Drawdown handling may fail | ⚠️ NEEDS FIX |
| Position Close Logic | Simplified conditions | MEDIUM | Early/late closes possible | ⚠️ NEEDS FIX |

**Critical Count:** 1  
**High Count:** 2  
**Medium Count:** 3  

---

## DETAILED DISCREPANCY ANALYSIS

---

## 1. TP/SL MODIFICATION LOGIC (CRITICAL) ⚠️

### Issue: Extreme Simplification of lizong_38 & lizong_39

**MQL4 Logic (Lines 5497-5730 - ~235 lines):**
```cpp
// Extensive logic with:
1. DoNotAdjustTPUnlessNewGrid timing check
2. Weighted entry calculation (if WeightedTP enabled)
3. GridLevelToStart special handling
4. KeepOriginalProfitLotSize considerations
5. SmartTP logic
6. Spread/slippage calculations
7. Price normalization
8. Retry loop (5 attempts)
9. Error-specific handling (errors 132, 10018, 4756)
10. Sleep between retries (5 sec, then 15 sec)
11. Multiple validation checks
12. Complex TP adjustment logic based on grid level
```

**MQL5 Logic (baba.mql5, Lines ~1750-1762):**
```cpp
void lizong_38(int Para_0_in, long Para_1_lo, int Para_2_in, string Para_3_st, 
               double Para_4_do, int Para_5_in, double Para_6_do, double Para_7_do, 
               double Para_8_do, double Para_9_do, double Para_10_do) {
   double Local_2_do = lizong_40(Para_0_in, Para_9_do, 1, 0, Para_6_do);
   double Local_1_do = lizong_41(Para_0_in, Para_9_do, 1);
   OrderModify((int)Para_1_lo, Para_9_do, Local_1_do, Local_2_do, 0, clrNONE);
}
```

**Gap Analysis:**
```
Missing from MQL5:
❌ DoNotAdjustTPUnlessNewGrid timing gate
❌ Weighted average entry calculation
❌ Grid level start logic
❌ KeepOriginalProfitLotSize handling
❌ SmartTP conditional logic
❌ Spread/slippage calculations
❌ 5-attempt retry loop
❌ Error-specific retry handling
❌ Sleep timing between retries
❌ Complex TP adjustment formulas
❌ Validation checks

Result: TP/SL modifications execute ONCE without retry
        No error recovery
        No weighted calculations
        No special conditions checked
```

**IMPACT: CRITICAL**
- Positions may modify with incorrect TP/SL
- Failed modifications are not retried
- Weighted TP calculation skipped
- Smart TP features disabled

---

### Affected Function Calls
- `lizong_38()` - BUY modification (simplified)
- `lizong_39()` - SELL modification (simplified)
- `lizong_40()` - TP calculation (missing WeightedTP logic)
- `lizong_41()` - SL calculation (missing grid-aware logic)

---

## 2. GRID ENTRY LOGIC SIMPLIFICATION (HIGH) ⚠️

### Issue: Massive Reduction in Grid Entry Complexity

**MQL4 Logic (Function lizong_37, Lines 5047-5483 - ~435 lines):**
```
Features in MQL4:
1. AutoSplit handling (splits large orders)
2. Lot capping logic
3. NormalizeDouble for each volume step type
4. Pricing calculations (bid/ask spread)
5. Grid distance calculations
6. Level-by-level placement
7. Magic number generation per level
8. Sleep timing (500ms between splits, 5sec between levels)
9. Complex condition checking
10. Symbol max lot constraints
```

**MQL5 Logic (baba.mql5, Lines 1734-1755 - ~22 lines):**
```cpp
void lizong_37(int Para_0_in) {
   string Local_1_st = Global_22_a_168_ko[Para_0_in].st_1;
   if(lizong_21(Local_1_st, 0, 1)) {
      double Local_3_do = lizong_24(Local_1_st, 0, 1, false);
      double Local_7_do = lizong_36(Local_1_st, Local_3_do, 1, 0);
      int tmp_in_13 = (int)MathPow(10.0, StringLen(IntegerToString(Global_24_in + UID, 0, ' ')) + 2) + (Global_24_in + UID) * 100 + 1;
      lizong_42(Para_0_in, Local_7_do, tmp_in_13, 1);
   }
}
```

**Gap Analysis:**
```
Missing from MQL5:
❌ AutoSplit loop (splits large orders into chunks)
❌ Symbol max lot constraint checking
❌ Lot normalization per symbol step type
❌ Level-by-level iteration (only places level 1)
❌ Pricing bid/ask calculations
❌ Spread consideration
❌ Sleep between level placements
❌ Complex grid distance logic
❌ SELL grid logic (only has BUY in simple form)

Actual MQL5 behavior:
- ONLY PLACES LEVEL 1 (grid entry level 1)
- Does NOT iterate through levels 2-8
- No AutoSplit functionality
- No lot normalization
- Simplified magic number (missing level iteration)
```

**IMPACT: HIGH**
- Only grid level 1 is placed
- Grid levels 2-9 are never placed
- AutoSplit feature completely missing
- Grid trading doesn't work properly

---

## 3. LOT NORMALIZATION MISSING (MEDIUM) ⚠️

### Issue: Missing Symbol-Based Decimal Formatting

**MQL4 Logic (lizong_36, lines 4939-4969):**
```cpp
// Normalize to symbol's VOLUME_STEP
if(Local_2_do < 0.001001 && Local_2_do > 0.000999) {
   Local_6_do = NormalizeDouble(Local_6_do, 3);  // 0.001 step
}
if(Local_2_do < 0.010001 && Local_2_do > 0.009999) {
   Local_6_do = NormalizeDouble(Local_6_do, 2);  // 0.01 step
}
if(Local_2_do < 0.100001 && Local_2_do > 0.099999) {
   Local_6_do = NormalizeDouble(Local_6_do, 1);  // 0.1 step
}
if(Local_2_do < 1.000001 && Local_2_do > 0.999999) {
   Local_6_do = NormalizeDouble(Local_6_do, 0);  // 1.0 step
}
```

**MQL5 Logic (baba.mql5, lizong_36, lines 1708-1716):**
```cpp
double lizong_36(string Para_0_st, double Para_1_do, int Para_2_in, double Para_3_do) {
   double Local_3_do = SymbolInfoDouble(Para_0_st, SYMBOL_VOLUME_MIN);
   double Local_6_do = Para_1_do;
   double tmp_do_14 = 1.0;
   for(int tmp_in_15 = 1; tmp_in_15 <= Para_2_in; tmp_in_15++) {
      if(tmp_in_15 == 1) tmp_do_14 = TradeMultiplier_2nd;
      else if(tmp_in_15 >= 2 && tmp_in_15 <= 4) tmp_do_14 = tmp_do_14 * TradeMultiplier_3rd;
      else if(tmp_in_15 >= 5) tmp_do_14 = tmp_do_14 * TradeMultiplier_6th;
   }
   Local_6_do = Para_1_do * tmp_do_14;
   if(Local_6_do < Local_3_do) Local_6_do = Local_3_do;
   return Local_6_do;  // ❌ NO NORMALIZATION!
}
```

**Gap Analysis:**
```
Missing:
❌ NormalizeDouble to 3 decimals (0.001 step)
❌ NormalizeDouble to 2 decimals (0.01 step)
❌ NormalizeDouble to 1 decimal (0.1 step)
❌ NormalizeDouble to 0 decimals (1.0 step)

Result: Lots returned with excessive decimal places
        Broker may reject orders
        Precision errors accumulate
```

**IMPACT: MEDIUM**
- Orders rejected by broker if lot not normalized
- Cumulative rounding errors
- Position sizing inaccurate

---

## 4. GRIDLEVELTOSTART LOGIC MISSING (HIGH) ⚠️

### Issue: Missing Support for Starting Grid at Level > 1

**MQL4 Logic (lizong_36, lines 4851-4905):**
```cpp
if(GridLevelToStart > 1) {
   // Complex logic to:
   1. Calculate lot multipliers up to GridLevelToStart
   2. Use previous level's lot if level >= GridLevelToStart
   3. Handle KeepOriginalProfitLotSize option
   4. Calculate relative multipliers from starting level
   
   if(Para_2_in < GridLevelToStart - 1) {
      // Standard multiplier logic
   } else if(KeepOriginalProfitLotSize && !AutoSplit) {
      // Keep original profit level lot size
   } else {
      // Relative multiplier logic
   }
}
```

**MQL5 Logic (baba.mql5, lizong_36):**
```cpp
// ❌ NO GridLevelToStart LOGIC AT ALL
double Local_6_do = Para_1_do;
double tmp_do_14 = 1.0;
for(int tmp_in_15 = 1; tmp_in_15 <= Para_2_in; tmp_in_15++) {
   if(tmp_in_15 == 1) tmp_do_14 = TradeMultiplier_2nd;
   else if(tmp_in_15 >= 2 && tmp_in_15 <= 4) tmp_do_14 = tmp_do_14 * TradeMultiplier_3rd;
   else if(tmp_in_15 >= 5) tmp_do_14 = tmp_do_14 * TradeMultiplier_6th;
}
Local_6_do = Para_1_do * tmp_do_14;
return Local_6_do;
```

**Gap Analysis:**
```
Missing:
❌ GridLevelToStart parameter check
❌ Conditional multiplier logic
❌ KeepOriginalProfitLotSize handling
❌ Relative multiplier calculation from starting level
❌ Previous level lot retrieval

Result: GridLevelToStart parameter has NO EFFECT
        Must always start from level 1
        Cannot skip initial levels
```

**IMPACT: HIGH**
- GridLevelToStart parameter setting ignored
- Feature request from users not working
- Different trading patterns impossible

---

## 5. POSITION CLOSE LOGIC SIMPLIFICATION (MEDIUM) ⚠️

### Issue: Simplified Close Conditions (lizong_25, lizong_26)

**MQL4 Logic (Extended with conditions):**
```cpp
// Extensive checks:
1. Check profit >= TP
2. Check weighted entry if enabled
3. Check multiple position parts
4. Handle break-even logic
5. Handle OPO method
6. Handle SmartTP close conditions
7. Check limits and drawdown
```

**MQL5 Logic (Simplified):**
```cpp
// Basic checks only
1. Check profit >= TP
2. Close all
```

**IMPACT: MEDIUM**
- Positions may close prematurely
- Break-even logic missing
- SmartTP close handling missing

---

## 6. WEIGHEDTP LOGIC MISSING IN lizong_40 (HIGH) ⚠️

### Issue: TP Calculation Doesn't Support Weighted Average

**MQL4 Logic (Extensive WeightedTP):**
```cpp
if(WeightedTP) {
   // Calculate weighted average entry
   total_weighted_entry = SUM(entry_price * lots)
   total_lots = SUM(lots)
   weighted_entry = total_weighted_entry / total_lots
   
   // Calculate adjustment from weighted entry
   TP_adjustment = (TP_from_close_price) * (current_level_lots / total_lots)
   TP = weighted_entry + TP_adjustment
}
```

**MQL5 Logic (No WeightedTP):**
```cpp
double lizong_40(int Para_0_in, double Para_1_do, int Para_2_in, int Para_3_in, double Para_4_in) {
   string Local_2_st = Global_22_a_168_ko[Para_0_in].st_1;
   double Local_7_do = (MarketInfo(Local_2_st, 11) > Global_25_do) ? MarketInfo(Local_2_st, 11) : 0.00001;
   double Local_8_do = InitialTP * Local_7_do * 10;
   if(Para_2_in == 1) return NormalizeDouble(Para_1_do + Local_8_do, (int)MarketInfo(Local_2_st, 12));
   return NormalizeDouble(Para_1_do - Local_8_do, (int)MarketInfo(Local_2_st, 12));
}
// ❌ No WeightedTP logic!
```

**IMPACT: HIGH**
- TP always calculated from current level only
- Weighted TP feature non-functional
- Multi-level grids use wrong TP

---

## 7. SMARTTP LOGIC MISSING (MEDIUM) ⚠️

### Issue: SmartTP Feature Not Implemented

**MQL4 has:**
```cpp
if(SmartTP && initial_level_has_profit && grid_starting_at_level_1) {
   if(level_2_doesn't_exist)
      TP = entry + (TP_pips/100) * (level - 2) * symbol_point * 10
   else if(level_5_doesn't_exist)
      TP = entry + (TP_pips/100) * symbol_point * 10
   else
      TP = entry + (TP_pips/100 / 2) * symbol_point * 10
}
```

**MQL5:**
```
❌ NO SmartTP logic implemented
```

**IMPACT: MEDIUM**
- SmartTP parameter setting has no effect
- Advanced TP management unavailable

---

## 8. LOT CAPPING & AUTOSPLIT MISSING (HIGH) ⚠️

### Issue: AutoSplit Functionality Completely Missing

**MQL4 (Lines in lizong_37):**
```cpp
if(AutoSplit) {
   // Get max lot for symbol
   tmp_do_7 = SymbolInfoDouble(Local_1_st, 35);  // SYMBOL_VOLUME_MAX
   if(tmp_do_7 > SymbolInfoDouble(Local_1_st, 55)) {
      tmp_do_7 = SymbolInfoDouble(Local_1_st, 55);  // SYMBOL_VOLUME_LIMIT
   }
   
   // If calculated lot > max lot, split
   if(Local_7_do > Local_8_do) {
      Local_9_in = (int)MathCeil(Local_7_do / Local_8_do);
      for(Local_11_in = 0; Local_11_in < Local_9_in; Local_11_in++) {
         Local_12_do = MathMin(Local_8_do, Local_10_do);
         // Place order for each chunk
         Sleep(500);
      }
   }
}
```

**MQL5:**
```
❌ NO AutoSplit logic
❌ Always places single order regardless of size
```

**IMPACT: HIGH**
- Cannot split large orders
- Brokers may reject oversized orders
- AutoSplit parameter setting ignored

---

## 9. PRICING & SPREAD CALCULATIONS MISSING (MEDIUM) ⚠️

### Issue: Bid/Ask Spread & Slippage Logic Removed

**MQL4 calculates:**
```cpp
1. Bid-ask spread impact
2. Slippage adjustment
3. Spread comparison to MaximumSpread
4. Price adjustments for spread

tmp_do_2 = Global_22_a_168_ko[Para_0_in].do_9 - lizong_22(Local_1_st, 0, 1);
if(MarketInfo(Local_1_st, 11) > Global_25_do) {
   tmp_do_3 = MarketInfo(Local_1_st, 11);
} else {
   tmp_do_3 = 0.00001;
}
tmp_do_4 = (-(Local_4_do)) * tmp_do_3;
```

**MQL5:**
```
❌ NO spread/slippage calculations in grid logic
```

**IMPACT: MEDIUM**
- Grid placement may ignore spread
- No protection against wide spreads
- Slippage not accounted for

---

## 10. POSITION MODIFICATION RETRY LOOP MISSING (HIGH) ⚠️

### Issue: No Error Recovery/Retry Logic

**MQL4 has 5-attempt loop:**
```cpp
for(Local_15_in = 0; Local_15_in < 5; Local_15_in++) {
   RefreshRates();
   // ... validation checks ...
   if(OrderModify(...)) {
      Print("Successfully modified");
      return;  // Exit on success
   }
   
   Local_20_in = GetLastError();
   // Error-specific handling
   Sleep(5000);  // 5 sec retry
   if(error == 132 || 10018 || 4756) {
      Sleep(15000);  // 15 sec for critical errors
      continue;
   }
}
```

**MQL5:**
```cpp
void lizong_38(...) {
   double Local_2_do = lizong_40(Para_0_in, Para_9_do, 1, 0, Para_6_do);
   double Local_1_do = lizong_41(Para_0_in, Para_9_do, 1);
   OrderModify((int)Para_1_lo, Para_9_do, Local_1_do, Local_2_do, 0, clrNONE);
   // ❌ SINGLE ATTEMPT, NO RETRY
}
```

**IMPACT: HIGH**
- Failed modifications are not retried
- Temporary issues cause permanent TP/SL failures
- No error recovery

---

## SUMMARY TABLE: DISCREPANCIES BY FUNCTION

| Function | MQL4 Lines | MQL5 Lines | Gap | Severity | Fixed? |
|----------|-----------|-----------|-----|----------|--------|
| lizong_34 (lot sizing) | 4586-4680 | 1572-1615 | ✓ MATCH | ✓ OK | ✓ YES |
| lizong_36 (grid multiplier) | 4851-4969 | 1708-1716 | ❌ Missing normalization | MEDIUM | ❌ NO |
| lizong_37 (grid entry) | 5047-5483 | 1734-1755 | ❌ 435→22 lines, missing AutoSplit, SL logic | CRITICAL | ❌ NO |
| lizong_38 (BUY modify) | 5497-5730 | 1750-1752 | ❌ 235→3 lines, no retry, no WeightedTP | CRITICAL | ❌ NO |
| lizong_39 (SELL modify) | 5731-5800 | 1756-1758 | ❌ Simplified | CRITICAL | ❌ NO |
| lizong_40 (TP calc) | (in 38/39) | 1760-1765 | ❌ No WeightedTP, SmartTP | HIGH | ❌ NO |
| lizong_41 (SL calc) | (in 38/39) | 1767-1772 | ❌ Missing complexity | MEDIUM | ❌ NO |
| OnTick | 448-507 | 1019-1050 | ✓ MATCH | ✓ OK | ✓ YES |
| Magic Number | lizong_21 | lizong_21 | ✓ MATCH | ✓ OK | ✓ YES |
| Lot Sizing Methods | 8 methods | 8 methods | ✓ MATCH | ✓ OK | ✓ YES |

---

## ROOT CAUSE ANALYSIS

**Why these discrepancies exist:**

1. **Simplified Porting:** MQL5 versions were initially simplified for compatibility
2. **Removed Dead Code:** Some logic thought to be "dead" was actually critical
3. **API Limitations:** Thought some MT5 APIs didn't support certain operations (they do)
4. **Time Constraints:** Full port of complex logic deferred
5. **Testing Gaps:** Discrepancies weren't caught during testing

---

## BABAMEMORY.MQL5 COMPARISON

**babamemory.mql5 Inherits All Same Issues:**
- Same simplified lizong_37
- Same simplified lizong_38/39
- Same missing normalization
- Same missing GridLevelToStart
- PLUS memory-specific logic layered on top of broken base

---

## RECOMMENDED ACTIONS (PRIORITY ORDER)

### PRIORITY 1: CRITICAL FIXES
1. **Fix lizong_37 (Grid Entry):**
   - Restore full BUY/SELL logic (435 lines)
   - Implement AutoSplit
   - Add level iteration 1-MaximumTrades
   - Add pricing/spread calculations
   - **Impact:** Grid trading will work

2. **Fix lizong_38/39 (TP/SL Modification):**
   - Restore 5-attempt retry loop
   - Implement WeightedTP logic
   - Add DoNotAdjustTPUnlessNewGrid timing
   - Add SmartTP conditions
   - **Impact:** Position management will be reliable

### PRIORITY 2: HIGH FIXES
3. **Add Lot Normalization to lizong_36:**
   - Add NormalizeDouble based on symbol step
   - **Impact:** Orders won't be rejected

4. **Restore GridLevelToStart Logic:**
   - Add conditional multiplier calculation
   - Implement relative grid starting
   - **Impact:** Users can customize grid start level

### PRIORITY 3: MEDIUM FIXES
5. **Restore Pricing/Spread Calculations**
6. **Implement SmartTP Logic**
7. **Simplify Position Close Conditions**

---

## VERIFICATION CHECKLIST

After implementing fixes:

- [ ] Compare MQL5 lizong_37 line-by-line with MQL4
- [ ] Compare MQL5 lizong_38/39 with MQL4
- [ ] Verify AutoSplit functionality in demo
- [ ] Verify GridLevelToStart parameter works
- [ ] Verify WeightedTP calculations match
- [ ] Verify lot normalization
- [ ] Run backtest comparing MQL4 vs MQL5
- [ ] Verify grid placement on all 9 levels
- [ ] Verify TP/SL modification retry logic
- [ ] Test error recovery scenarios

---

**Document Status: DISCREPANCIES IDENTIFIED & DOCUMENTED**

**Next Step:** Execute Priority 1 & 2 fixes to restore logic parity with baba.mql4
