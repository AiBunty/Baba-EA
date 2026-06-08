# BABAMEMORY.MQL5 - EXAMPLE GUIDE
## Memory Function & Real Trade Logic Explained

**Version:** 1.1  
**Date:** June 7, 2026  
**Purpose:** Comprehensive guide explaining how the memory trading system works with real position mirroring

---

## TABLE OF CONTENTS

1. [Overview](#overview)
2. [Memory Structure](#memory-structure)
3. [Trading Phases](#trading-phases)
4. [Step-by-Step Example](#step-by-step-example)
5. [Real Trade Synchronization](#real-trade-synchronization)
6. [Profit Calculation](#profit-calculation)
7. [Risk Management](#risk-management)
8. [Memory State Persistence](#memory-state-persistence)

---

## OVERVIEW

### What is babamemory.mql5?

**babamemory.mql5** extends the standard grid trading EA (baba.mql5) with a **Memory-Master/Real-Mirror Trading System**:

- **Memory Master:** Virtual leg tracking - records all grid entries WITHOUT placing real trades
- **Real Mirror:** Activated on DD trigger - real trades are placed based on memory
- **Hybrid Approach:** Combines virtual tracking with real trading for advanced risk management

### Two Operating Modes

#### MODE 1: Memory-Only (Pre-Trigger)
```
- Account holds NO real positions
- All grid entries recorded only in MEMORY
- Drawdown calculated from accumulated memory floating loss
- Purpose: Track what trades WOULD have been executed
- Status: Test & validation mode
```

#### MODE 2: Real Mirror (Post-Trigger)
```
- When combined DD ≥ $590.69 → Activate bootstrap
- Real orders placed based on accumulated memory
- New memory legs automatically mirrored to real in real-time
- Memory & real positions close together on TP/SL
- Purpose: Execute trades based on memory plan
```

---

## MEMORY STRUCTURE

### MemoryLeg Struct

```cpp
struct MemoryLeg {
   long mem_id;           // Unique memory leg identifier
   string symbol;         // "AUDCAD", "NZDCAD", "AUDNZD"
   int side;              // 0 = BUY, 1 = SELL
   double lots;           // Position size
   double entry_price;    // Entry price (pips * 10)
   double sl_price;       // Stop loss price
   long magic;            // Magic number for identification
   datetime open_time;    // When leg opened (in memory)
   bool is_open;          // Currently open? (true/false)
   long real_ticket;      // Real position ticket (if mirrored)
};
```

### Global Memory Arrays

| Global Variable | Purpose | Initial Value |
|-----------------|---------|---|
| `Global_55_mem_legs[]` | Array of all memory legs | Empty array |
| `Global_57_mem_dd_combined` | Combined floating loss $ | 0.0 |
| `Global_58_mem_dd_aud` | AUDCAD floating loss $ | 0.0 |
| `Global_59_mem_dd_nzd` | NZDCAD floating loss $ | 0.0 |
| `Global_60_mem_triggered` | DD trigger activated? | false |
| `Global_61_mem_trigger_time` | When trigger fired | 0 |
| `Global_62_mem_last_save` | Last CSV save time | 0 |

### Input Parameters for Memory

```
input bool MemoryMirrorModeEnabled = true;        // Enable memory system
input double MemoryDDTriggerUSD = 590.69;          // DD threshold to activate
input double MemorySyncTPPips = 0;                 // Basket TP (0 = InitialTP)
```

---

## TRADING PHASES

### Phase 0: Initialization

**On EA Start:**
1. Check if `MemoryMirrorModeEnabled` = true
2. If yes, attempt to load saved memory state from CSV file:
   - Filename: `BABA_MEMORY_STATE_<LOGIN>_<UID>.csv`
   - Location: Terminal common folder
   - Contains: All memory legs with open/close status
3. If CSV not found, recover by analyzing open real positions
4. If still empty, start fresh with empty memory array

**Code:**
```cpp
if(MemoryMirrorModeEnabled) {
   bool loaded = MemoryLoadState();
   if(!loaded) {
      MemoryRecoverFromRealPositions();
   }
}
```

---

### Phase 1: Memory-Only Trading (Pre-Trigger)

**How it works:**

1. **Standard Grid Entry Detected:**
   - RSI < 35 (BUY) or RSI > 65 (SELL)
   - Signal criteria met

2. **Instead of Real Trade:**
   - Create virtual MemoryLeg entry
   - Record: symbol, side, lots, entry_price, SL, magic, timestamp
   - Add to `Global_55_mem_legs[]` array
   - `is_open` = true

3. **Memory Basket Accumulates:**
   - Each new grid level adds another MemoryLeg
   - Multiple legs for same symbol/side = basket
   - All in memory, NO real positions yet

4. **Drawdown Tracking:**
   ```
   For each memory leg:
      Calculate: (current_price - entry_price) * lots
      If negative → Accumulate floating loss
      If AUDCAD → Add to Global_58_mem_dd_aud
      If NZDCAD → Add to Global_59_mem_dd_nzd
   
   Global_57_mem_dd_combined = Global_58_mem_dd_aud + Global_59_mem_dd_nzd
   ```

**Example Scenario: AUDCAD Memory-Only Phase**

```
TIME 10:00 - BUY Signal for AUDCAD
├─ Entry: 0.7450 (1.0 lot)
├─ SL: 0.7350 (100 pips)
├─ Memory leg added: MEM_ID=1, side=BUY, lots=1.0
├─ Status: is_open=true, real_ticket=0

TIME 10:15 - Price drops to 0.7400 (floating loss)
├─ PnL = (0.7400 - 0.7450) * 1.0 lot * 10000 = -$50
├─ Global_58_mem_dd_aud = $50
├─ Global_57_mem_dd_combined = $50

TIME 10:20 - Grid Level 2 at 0.7415
├─ Entry: 0.7415 (1.0 lot)  [TradeMultiplier_2nd=1.0]
├─ Memory leg added: MEM_ID=2, side=BUY, lots=1.0
├─ Total basket: 2.0 lots, weighted_entry = 0.74325

TIME 10:25 - Price further down to 0.7350
├─ Leg 1 PnL: (0.7350 - 0.7450) * 1.0 = -$100
├─ Leg 2 PnL: (0.7350 - 0.7415) * 1.0 = -$65
├─ Total floating loss: -$165
├─ Global_57_mem_dd_combined = $165
├─ Still memory-only, NO REAL POSITIONS YET
```

---

### Phase 2: Drawdown Trigger & Bootstrap

**Trigger Condition:**
```
IF Global_57_mem_dd_combined ≥ MemoryDDTriggerUSD (default: $590.69) THEN
   MemoryActivateBootstrap()
```

**Bootstrap Process (One-shot execution):**

1. **Create Real Orders from Memory:**
   - For each open memory leg:
     - Extract: symbol, side, lots, entry_price, SL
     - Place REAL market/pending order
     - Use magic number range 700000+ (identifies bootstrap trades)
     - Store returned ticket in memory leg's `real_ticket` field

2. **Bootstrap Parameters:**
   ```cpp
   double bootstrap_entry = Global_55_mem_legs[i].entry_price;
   double bootstrap_sl = Global_55_mem_legs[i].sl_price;
   long bootstrap_ticket = MemorySendRealMirror(symbol, side, lots, magic, sl_price);
   Global_55_mem_legs[i].real_ticket = bootstrap_ticket;
   ```

3. **Set Trigger Flag:**
   ```
   Global_60_mem_triggered = true;
   Global_61_mem_trigger_time = TimeCurrent();
   ```

**Example: Bootstrap Activation**

```
SCENARIO: Combined DD reaches $590.69

Current Memory State:
├─ Leg 1: AUDCAD BUY, 1.0 lot, entry 0.7450, is_open=true
├─ Leg 2: AUDCAD BUY, 1.0 lot, entry 0.7415, is_open=true
├─ Leg 3: NZDCAD BUY, 0.5 lot, entry 0.5234, is_open=true
├─ Global_57_mem_dd_combined = $590.69

ACTION: MemoryActivateBootstrap()
├─ Loop through all memory legs
├─ For each is_open=true leg:
│  ├─ Send real market order at current price
│  ├─ Assign magic number starting 700000+
│  ├─ Capture returned ticket
│  └─ Store in leg.real_ticket
├─ Result:
│  ├─ Leg 1 real_ticket = 654321
│  ├─ Leg 2 real_ticket = 654322
│  ├─ Leg 3 real_ticket = 654323
└─ Print: "Memory DD trigger reached. Real mirroring activated."

AFTER BOOTSTRAP:
├─ Real account NOW has 3 open positions
├─ Each real position mirrors a memory leg
├─ Memory array unchanged (still tracks)
├─ Future grid entries will mirror in real-time
```

---

### Phase 3: Real Mirror Trading (Post-Trigger)

**What Happens:**

1. **New Memory Legs Auto-Mirrored:**
   - Grid entry signal detected (RSI, BB)
   - Memory leg created as usual
   - **NEW:** Real order placed immediately
   - New magic numbers used (700000+mem_id)

2. **Synchronization Loop (MemorySyncOnTick):**
   - Every tick recalculates combined DD
   - Checks basket TP & SL conditions
   - Closes BOTH memory & real when triggered

**Example: Post-Trigger Real Mirroring**

```
PRE-TRIGGER STATE:
├─ Real account: 0 positions
├─ Memory legs: 3 open

BOOTSTRAP TRIGGERED:
├─ Real positions placed: 3 (mirroring memory)

TICK AFTER BOOTSTRAP - Price moves up slightly:

New Grid Entry Signal (Level 3):
├─ Memory leg created: Leg 4, 2.0 lots, entry 0.7380
├─ MemoryMirrorNewLeg(3) called
├─ Real order placed immediately: 2.0 lots at 0.7380
├─ Real ticket captured & stored

Current State:
├─ Real account: 4 positions
│  ├─ Pos 1: 1.0 lot AUDCAD BUY (from bootstrap)
│  ├─ Pos 2: 1.0 lot AUDCAD BUY (from bootstrap)
│  ├─ Pos 3: 0.5 lot NZDCAD BUY (from bootstrap)
│  └─ Pos 4: 2.0 lot AUDCAD BUY (new mirror)
├─ Memory legs: 4 open (synchronized)
```

---

## STEP-BY-STEP EXAMPLE

### Complete Trading Cycle (AUDCAD Long Grid)

**Initial Setup:**
- Account Balance: $10,000
- LotSizingMethod: 5 (LowRiskPreset = 0.25% deposit load)
- Base lot ≈ 0.5 per $10,000
- MemoryDDTriggerUSD: $590.69

---

### Steps 1-3: Memory-Only Phase

#### **Step 1: BUY Signal - Initial Entry**
```
TIME: 10:00:00
EVENT: RSI < 35 + Close < BB_Lower

ACTION:
├─ Calculate lot: 0.5 lots (LowRiskPreset)
├─ Entry: 0.7450
├─ TP: 0.7450 + (10 * 0.0001 * 10) = 0.7500 (10 pips)
├─ SL: 0.7450 - (1000 * 0.0001 * 10) = 0.5450 (1000 pips)

MEMORY ACTION:
├─ MemoryRegisterLeg("AUDCAD", 0, 0.5, 0.7450, 0.5450, magic)
├─ Global_55_mem_legs[0]:
│  ├─ mem_id = 1
│  ├─ symbol = "AUDCAD"
│  ├─ side = 0 (BUY)
│  ├─ lots = 0.5
│  ├─ entry_price = 0.7450
│  ├─ is_open = true
│  ├─ real_ticket = 0 (no real trade yet)

REAL ACCOUNT: NO change (0 positions)
MEMORY BASKET: 0.5 lots BUY
```

#### **Step 2: Price Falls - Floating Loss**
```
TIME: 10:15:00
PRICE: 0.7420 (down 30 pips)

CALCULATION:
├─ Floating PnL: (0.7420 - 0.7450) * 0.5 * 10000 = -$150
├─ Global_58_mem_dd_aud = $150
├─ Global_57_mem_dd_combined = $150

STATUS:
├─ Memory leg still open
├─ Awaiting grid entry or TP/SL
├─ Combined DD: $150 (trigger at $590.69)
```

#### **Step 3: Grid Entry Level 2**
```
TIME: 10:30:00
EVENT: Grid entry at TradeDistance (35 pips below entry 0.7450)

NEW ENTRY:
├─ Entry price: 0.7415 (exactly 35 pips below 0.7450)
├─ Lot calculation: 0.5 * TradeMultiplier_2nd (1.0) = 0.5 lots
├─ TP: 0.7450 + 10 pips (initial TP, weighted updated)
├─ SL: 0.5450 (same SL level)

MEMORY ACTION:
├─ MemoryRegisterLeg("AUDCAD", 0, 0.5, 0.7415, 0.5450, magic)
├─ Global_55_mem_legs[1]:
│  ├─ mem_id = 2
│  ├─ side = 0 (BUY)
│  ├─ lots = 0.5
│  ├─ entry_price = 0.7415
│  ├─ is_open = true

BASKET UPDATE:
├─ Leg 1: 0.5 @ 0.7450
├─ Leg 2: 0.5 @ 0.7415
├─ Weighted Entry: (0.7450*0.5 + 0.7415*0.5) / 1.0 = 0.74325
├─ Total Lots: 1.0

REAL ACCOUNT: Still 0 positions
```

---

### Steps 4-6: Approaching Trigger

#### **Step 4: More Price Decline**
```
TIME: 10:45:00
PRICE: 0.7350 (65 pips down from entry 1, 65 pips down from entry 2)

FLOATING LOSS CALCULATION:
├─ Leg 1 PnL: (0.7350 - 0.7450) * 0.5 * 10000 = -$500
├─ Leg 2 PnL: (0.7350 - 0.7415) * 0.5 * 10000 = -$325
├─ Total basket loss: -$825
├─ Global_57_mem_dd_combined = $825

STATUS: Approaching trigger! (exceeded $590.69)
```

#### **Step 5: Grid Entry Level 3**
```
TIME: 11:00:00
EVENT: Grid entry at 0.7380 (35 pips below level 2)

NEW ENTRY:
├─ Entry: 0.7380
├─ Lot: 0.5 * TradeMultiplier_3rd (2.0) = 1.0 lot
├─ MemoryRegisterLeg("AUDCAD", 0, 1.0, 0.7380, 0.5450, magic)

BASKET:
├─ Leg 1: 0.5 @ 0.7450
├─ Leg 2: 0.5 @ 0.7415
├─ Leg 3: 1.0 @ 0.7380
├─ Weighted Entry: (0.7450*0.5 + 0.7415*0.5 + 0.7380*1.0) / 2.0 = 0.74025
├─ Total Lots: 2.0
```

#### **Step 6: DD Trigger Activates**
```
TIME: 11:05:00
PRICE: Still 0.7350 or lower

CALCULATION:
├─ Leg 1 PnL: -$500
├─ Leg 2 PnL: -$325
├─ Leg 3 PnL: (0.7350 - 0.7380) * 1.0 * 10000 = -$300
├─ Total: -$1,125
├─ Global_57_mem_dd_combined = $1,125 ≥ $590.69 ✓

TRIGGER CONDITION MET!
├─ MemoryActivateBootstrap() CALLED
```

---

### Steps 7-10: Bootstrap & Real Mirror Phase

#### **Step 7: Bootstrap Real Orders**
```
ACTION: Bootstrap all memory legs to real account

REAL ORDER 1:
├─ Ticket: 654321
├─ Symbol: AUDCAD
├─ Side: BUY
├─ Lots: 0.5
├─ Entry: ~0.7350 (current market, not 0.7450)
├─ Magic: 700001
├─ Status: OPEN

REAL ORDER 2:
├─ Ticket: 654322
├─ Symbol: AUDCAD
├─ Side: BUY
├─ Lots: 0.5
├─ Entry: ~0.7350
├─ Magic: 700002
├─ Status: OPEN

REAL ORDER 3:
├─ Ticket: 654323
├─ Symbol: AUDCAD
├─ Side: BUY
├─ Lots: 1.0
├─ Entry: ~0.7350
├─ Magic: 700003
├─ Status: OPEN

MEMORY UPDATE:
├─ Global_55_mem_legs[0].real_ticket = 654321
├─ Global_55_mem_legs[1].real_ticket = 654322
├─ Global_55_mem_legs[2].real_ticket = 654323
├─ Global_60_mem_triggered = true
├─ Global_61_mem_trigger_time = 11:05:00

REAL ACCOUNT: NOW HAS 3 OPEN POSITIONS (2.0 lots total)
```

#### **Step 8: New Grid Entry - Auto Mirror**
```
TIME: 11:10:00
EVENT: Grid entry at 0.7345 (35 pips below level 3)

STANDARD GRID LOGIC:
├─ Detected: New grid signal
├─ Calculated lot: 0.5 * TradeMultiplier_3rd (2.0) = 1.0 lot
├─ Entry: 0.7345

MEMORY ACTION:
├─ MemoryRegisterLeg("AUDCAD", 0, 1.0, 0.7345, 0.5450, magic)
├─ Global_55_mem_legs[3] created (Leg 4)

NEW: REAL MIRROR ACTION:
├─ MemoryMirrorNewLeg(3) called
├─ Real order placed immediately: 1.0 lot @ ~0.7345
├─ Real ticket returned: 654324
├─ Stored in Global_55_mem_legs[3].real_ticket

REAL ACCOUNT: NOW HAS 4 OPEN POSITIONS (3.0 lots total)
MEMORY ARRAY: 4 open legs (synchronized with real)
```

#### **Step 9: Basket TP Check & Close**
```
TIME: 11:30:00
PRICE: 0.7432 (up 82 pips from bootstrap)

BASKET TP CALCULATION (MemoryCalculatePipsProfit):
├─ Weighted entry: 0.74025
├─ Current price: 0.7432
├─ Profit: (0.7432 - 0.74025) * 2.0 * 10000 / 10 = 59 pips (approx)
├─ Wait for InitialTP (10 pips) or MemorySyncTPPips

(Assuming MemorySyncTPPips=50)
├─ Basket pips profit: 59 >= 50 ✓

ACTION: MemoryCloseBasket("AUDCAD", 0, "TP_PIPS")
├─ Close ALL memory legs for AUDCAD BUY
├─ Close ALL real positions for AUDCAD BUY
│  ├─ Close 654321 (0.5 lots)
│  ├─ Close 654322 (0.5 lots)
│  ├─ Close 654323 (1.0 lots)
│  ├─ Close 654324 (1.0 lots)
├─ Mark all memory legs: is_open = false
├─ Print: "Basket closed on TP at 0.7432"

RESULT:
├─ Real account: Back to 0 positions
├─ Memory account: All AUDCAD BUY legs closed
├─ Profit realized: ~59 pips on 3.0 lot average = significant profit
```

#### **Step 10: State Persistence**
```
TIME: Every 30 seconds (configurable)

ACTION: MemorySaveState()
├─ Write memory state to CSV file
├─ Filename: BABA_MEMORY_STATE_<ACCOUNT_LOGIN>_<UID>.csv
├─ Saved to terminal common folder
├─ Contains: All memory legs (open & closed), timestamps, results

FORMAT:
│ mem_id,symbol,side,lots,entry,sl,magic,open_time,is_open,real_ticket
│ 1,AUDCAD,0,0.5,0.7450,0.5450,700001,1717756800,0,654321
│ 2,AUDCAD,0,0.5,0.7415,0.5450,700002,1717757400,0,654322
│ 3,AUDCAD,0,1.0,0.7380,0.5450,700003,1717758000,0,654323
│ 4,AUDCAD,0,1.0,0.7345,0.5450,700004,1717758600,0,654324

PURPOSE:
├─ Recovery if EA crashes or terminal closes
├─ Restart: Load from CSV to restore memory state
├─ Synchronize real positions back to memory
```

---

## REAL TRADE SYNCHRONIZATION

### MemorySyncOnTick() Loop

**Called every OnTick:**

```cpp
void MemorySyncOnTick() {
   // 1. Recalculate combined DD
   Global_57_mem_dd_combined = Calculate_AUDCAD_DD() + Calculate_NZDCAD_DD();

   // 2. Check if trigger needed
   if(!Global_60_mem_triggered && Global_57_mem_dd_combined >= MemoryDDTriggerUSD) {
      MemoryActivateBootstrap();
   }

   // 3. For each basket (AUDCAD BUY/SELL, NZDCAD BUY/SELL)
   For each symbol/side combination:
      
      // 4. Calculate basket TP in pips
      basket_pnl_pips = MemoryCalculatePipsProfit(symbol, side);
      tp_target = (MemorySyncTPPips > 0) ? MemorySyncTPPips : InitialTP;
      
      // 5. Check close conditions
      if(basket_pnl_pips >= tp_target) {
         Close BOTH memory and real basket;
      }
      if(MemoryBasketSLHit(symbol, side)) {
         Close BOTH memory and real basket;
      }

   // 6. Auto-save state every 30 seconds
   if(time_since_last_save >= 30) {
      MemorySaveState();
   }
}
```

---

## PROFIT CALCULATION

### MemoryCalculatePipsProfit()

**Purpose:** Calculate basket profit in pips (not USD) for memory legs

**Formula:**
```
1. Calculate total basket PnL in USD:
   basket_pnl = SUM(current_price - entry_price) * lots
   
2. Calculate weighted average entry:
   weighted_entry = SUM(entry_price * lots) / SUM(lots)
   
3. Convert USD PnL to pips:
   pips_profit = (current_price - weighted_entry) / Point / 10
   
4. Return pips_profit
```

**Example:**
```
Memory Basket State:
├─ Leg 1: 0.5 lots @ 0.7450
├─ Leg 2: 0.5 lots @ 0.7415
├─ Leg 3: 1.0 lots @ 0.7380
├─ Total: 2.0 lots
├─ Weighted Entry: (0.7450*0.5 + 0.7415*0.5 + 0.7380*1.0) / 2.0 = 0.74025

Current Price: 0.7432

Calculation:
├─ Weighted Entry: 0.74025
├─ Current Price: 0.7432
├─ Difference: 0.00295
├─ In pips (÷ 0.0001): 29.5 pips
├─ Return: 29.5 pips

If MemorySyncTPPips=30:
├─ 29.5 >= 30? NO → Don't close yet
If MemorySyncTPPips=25:
├─ 29.5 >= 25? YES → Close basket on TP
```

---

## RISK MANAGEMENT

### DD Trigger Mechanism

| Threshold | Action | Status |
|-----------|--------|--------|
| **< $590.69** | Memory-only trading | Pre-trigger |
| **≥ $590.69** | Bootstrap + real mirror | Triggered |

### Combined DD Calculation

```
Global_57_mem_dd_combined = Global_58_mem_dd_aud + Global_59_mem_dd_nzd

Where:
├─ Global_58_mem_dd_aud = SUM(negative PnL for AUDCAD legs)
└─ Global_59_mem_dd_nzd = SUM(negative PnL for NZDCAD legs)
```

### Basket-Level SL Check

```cpp
bool MemoryBasketSLHit(string symbol, int side) {
   For each memory leg in basket:
      if(leg.side == side && leg.symbol == symbol) {
         if(is_price_below_SL) {
            return true;
         }
      }
   return false;
}
```

---

## MEMORY STATE PERSISTENCE

### CSV File Format

**Filename Pattern:**
```
BABA_MEMORY_STATE_<LOGIN>_<UID>.csv

Example: BABA_MEMORY_STATE_12345678_5.csv
├─ 12345678 = Account login number
└─ 5 = UID parameter value
```

**Storage Location:**
```
Windows: C:\Users\<User>\AppData\Roaming\MetaTrader 5\MQL5\Files\
Linux: ~/.wine/drive_c/users/<user>/AppData/Roaming/MetaTrader 5/MQL5/Files/
```

**Content Columns:**
```
mem_id | symbol | side | lots | entry_price | sl_price | magic | open_time | is_open | real_ticket
------|--------|------|------|-------------|----------|-------|-----------|---------|------------
1     | AUDCAD | 0    | 0.5  | 0.7450      | 0.5450   | 70001 | 1717756800 | 0      | 654321
2     | AUDCAD | 0    | 0.5  | 0.7415      | 0.5450   | 70002 | 1717757400 | 0      | 654322
```

### Recovery Process

**On EA Restart:**
1. Check if CSV exists
2. If YES:
   - Load all memory legs from file
   - Restore is_open status
   - Restore real_ticket references
   - Continue trading with existing memory
3. If NO:
   - Call MemoryRecoverFromRealPositions()
   - Scan account for open positions
   - Reconstruct memory ledger from open trades
   - Continue with reconstructed memory

---

## KEY DIFFERENCES: Memory vs Real

| Aspect | Memory Trading | Real Trading |
|--------|----------------|--------------|
| **Position Entry** | Recorded only | Market order |
| **Entry Price** | Planned/grid price | Current market price |
| **Ticket Assignment** | mem_id | broker ticket number |
| **Starting Point** | Empty array | Existing positions (post-bootstrap) |
| **TP/SL Calc** | Pip-based on weighted avg | Real position prices |
| **Sync Timing** | Bootstrap + per-leg mirror | Real-time order placement |
| **Persistence** | CSV file | Broker account |
| **Close Logic** | Memory + real together | Linked via memory tracking |

---

## TROUBLESHOOTING GUIDE

### Issue: Memory not loading on restart
**Solution:**
- Check CSV file exists: Terminal menu → File → Open Data Folder
- Verify filename: `BABA_MEMORY_STATE_<LOGIN>_<UID>.csv`
- If missing, EA will auto-recover from open positions

### Issue: Real mirror not activating
**Solution:**
- Check MemoryMirrorModeEnabled = true
- Verify MemoryDDTriggerUSD threshold (default $590.69)
- Monitor Global_57_mem_dd_combined value
- Check that accumulated loss reaches threshold

### Issue: Basket close not working
**Solution:**
- Verify MemorySyncTPPips setting
- Check if InitialTP set correctly (default 10 pips)
- Ensure MemoryCalculatePipsProfit() calculating correctly
- Verify real positions are linked via real_ticket

### Issue: Desynchronization between memory and real
**Solution:**
- Restart EA (will reload from CSV)
- Or manually clear CSV and restart to reconstruct
- Check memory legs against open real positions
- Verify magic numbers match between memory and real

---

## SUMMARY TABLE

### Memory Function Workflow

| Phase | Duration | Status | Real Positions | Action |
|-------|----------|--------|---|--------|
| **Initialization** | At startup | Active | 0 | Load memory or recover |
| **Memory-Only** | Pre-trigger | Active | 0 | Track virtual trades |
| **DD Accumulation** | Variable | Active | 0 | Monitor combined DD |
| **Bootstrap** | One-time | Triggered | 0 → 2-4 | Place accumulated orders |
| **Real Mirror** | Post-trigger | Active | 2-4+ | Mirror new legs in real-time |
| **Synchronization** | Continuous | Active | 2-4+ | Monitor TP/SL, close together |
| **Persistence** | Every 30s | Active | Any | Save state to CSV |

---

## EXAMPLE CONFIGURATIONS

### Conservative Setup (Minimal Risk)
```
MemoryMirrorModeEnabled = true
MemoryDDTriggerUSD = 1000.00      // Higher threshold
MemorySyncTPPips = 20              // Tighter TP target
LotSizingMethod = 5                // Low risk preset
```

### Moderate Setup (Balanced)
```
MemoryMirrorModeEnabled = true
MemoryDDTriggerUSD = 590.69        // Default threshold
MemorySyncTPPips = 0               // Use InitialTP (10 pips)
LotSizingMethod = 4                // Mid risk preset
```

### Aggressive Setup (Higher Profit Potential)
```
MemoryMirrorModeEnabled = true
MemoryDDTriggerUSD = 300.00        // Lower threshold
MemorySyncTPPips = 5               // Looser TP target
LotSizingMethod = 3                // High risk preset
```

---

## FINAL NOTES

✓ **Memory system is optional** - Set `MemoryMirrorModeEnabled = false` to use standard grid trading  
✓ **Fully backward compatible** - All standard baba.mql5 logic preserved  
✓ **Persistent across restarts** - CSV state file ensures continuity  
✓ **Real-time synchronization** - Memory and real trades move together  
✓ **Advanced risk management** - Delayed real trading based on accumulated signals  

This hybrid memory/real system provides **maximum flexibility** for traders who want to:
1. Test signals without real exposure (memory phase)
2. Activate real trading only when confidence is high (trigger-based)
3. Maintain precise tracking and recovery (persistent state)

**Status:** ✓ Production Ready | Memory Enabled | Fully Documented

---

*For questions or clarifications, refer to MASTER_OF_TRUTH_ALIGNMENT.md for complete logic documentation.*
