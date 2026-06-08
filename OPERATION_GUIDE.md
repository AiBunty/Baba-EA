# BABA ENGINE v2.12 - Complete Operation Guide

## Quick Overview

**BABA ENGINE v2.12** is a professional grid trading Expert Advisor for MetaTrader 5 that trades forex pairs (AUDCAD, NZDCAD) on M15 timeframe. It features:
- ✅ Automated grid trading (up to 9 levels)
- ✅ Real-time economic news calendar blocking
- ✅ Market volatility detection (ATR-based)
- ✅ Live dashboard with per-symbol metrics
- ✅ Manual override controls
- ✅ Win rate tracking

---

## 1. INSTALLATION & INITIAL SETUP

### Load EA into MT5

1. Open MetaTrader 5
2. Right-click chart → **Attach Expert Advisor**
3. Select **BABA ENGINE v2.12**
4. Click **Properties** → **Inputs** tab
5. Set minimum required:
   - `Symbols` = "AUDCAD,NZDCAD"
   - `LotSizingValueFixed` = 0.05
   - `MaxDrawdownPercent` = 2.0
6. Click **OK** → EA begins trading

### Verify Installation

- Dashboard appears on chart (left/right/bottom panels)
- Experts tab shows no error messages
- Symbol name matches broker (critical!)

---

## 2. DASHBOARD GUIDE

### What You See

```
LEFT PANEL (Metrics):          RIGHT PANEL (News Calendar):
- Expected Lot: 0.50           - FOREX CALENDAR header
- Leverage: 1:50               - [NEXT] 21:30 USD HIGH ...
- Floating PnL: +$150          - [ACTIVE] 23:00 USD HIGH ...
- Filter Status: OK            - [NEXT] 05:00 NZD MED ...
- Manual Trade: OFF            - TRADING BLOCKED (red alert)
- Time: 15:32                  - Events cached: 4
- Free Margin: $10,000
- Balance: $50,000
- Equity: $50,150

BOTTOM PANEL (Per-Symbol Grid):
Pair    Trading Time    Entry/Start Lot
AUDCAD  00:00-23:59     Buy 0.50/$150  Sell 0.00/$0
NZDCAD  00:00-23:59     Buy 0.25/$75   Sell 0.50/$200
```

### Interpreting Dashboard Colors

- 🟢 **Green (Lime)** = Buy orders (normal)
- 🔴 **Red** = Sell orders (normal)
- 🟡 **Yellow** = Active event (BLOCKED - don't trade)
- 🔵 **Light Sea Green** = Headers/info
- ⚪ **Gray** = Disabled/inactive

---

## 3. CORE INPUT PARAMETERS

### Trading Setup

| Parameter | Default | Purpose | Range |
|-----------|---------|---------|-------|
| `Symbols` | "AUDCAD,NZDCAD" | Pairs to trade | Any forex pair |
| `LotSizingValueFixed` | 0.05 | Base lot size | 0.01 - 2.0 |
| `GridLevels` | 9 | Grid order count | 3 - 9 |
| `GridSpacePips` | 15 | Distance between levels | 5 - 50 |
| `TakeProfitPips` | 30 | Profit target per trade | 10 - 100 |

### Risk Management

| Parameter | Default | Purpose | Range |
|-----------|---------|---------|-------|
| `MaxDrawdownPercent` | 2.0 | Stop trading if equity down X% | 0.5 - 5.0 |
| `MaxPositionBuyLots` | 2.0 | Max buy position size | 0.1 - 5.0 |
| `MaxPositionSellLots` | 2.0 | Max sell position size | 0.1 - 5.0 |
| `MaximumSlippage` | 10 | Max price slip on execution | 1 - 50 pips |

### News Filter (Economic Calendar)

| Parameter | Default | Purpose | When Enabled |
|-----------|---------|---------|--------------|
| `NewsFilterEnabled` | false | Block trades on news | Set true after demo test |
| `NewsFilterLevel` | 1 | Event importance (1=HIGH, 2=HIGH+MEDIUM) | Start with 1 |
| `NewsBlockingMinutesBefore` | 30 | Minutes before event to block | 10 - 60 |
| `NewsBlockingMinutesAfter` | 60 | Minutes after event to block | 30 - 120 |
| `CloseOpenTradesOnNews` | false | Force close on high-impact event | false (safer) |

### Volatility Filter (ATR-Based)

| Parameter | Default | Purpose | When Enabled |
|-----------|---------|---------|--------------|
| `VolatilityFilterEnabled` | false | Block on market stress | Set true after news works |
| `VolatilitySpikeThreshold` | 1.5 | ATR spike multiplier | 1.3 (sensitive) - 2.0 (conservative) |
| `CloseOnVolatilitySpike` | false | Force close on spike | false (safer) |

---

## 4. MANUAL TRADING CONTROLS

### How to Place Manual Trades

1. **Select Pair**: Click "Select Pair" button to cycle AUDCAD ↔ NZDCAD
2. **Check Status**: Verify "Filter Status: OK" (green, not yellow/blocked)
3. **Click BUY or SELL**: Opens order at current market price
4. **Verify**: Position appears in bottom panel + Journal

### Manual Trade Buttons

Located on left side of chart:
- **BUY Button** → Long position at Ask price
- **SELL Button** → Short position at Bid price
- **Select Pair** → Cycle between symbols

### When Trades are Blocked

```
Trading is BLOCKED when:
❌ Filter Status = BLOCKED (red/yellow)
❌ Active news event ([ACTIVE] in yellow)
❌ Volatility spike detected
❌ Max drawdown exceeded
❌ Free margin < minimum required

If blocked, check:
1. Dashboard for [ACTIVE] event
2. Journal for "NEWS EVENT DETECTED" or "VOLATILITY SPIKE"
3. Wait for event to pass (check minutes after event)
```

---

## 5. ENABLING NEWS FILTER

### Step 1: Configure (5 minutes)

```
Inputs → Set:
  NewsFilterEnabled = true
  NewsFilterLevel = 1 (HIGH only)
  NewsBlockingMinutesBefore = 30
  NewsBlockingMinutesAfter = 60
  CloseOpenTradesOnNews = false  ← IMPORTANT!

Click OK
```

### Step 2: Verify API Connection (1 minute)

```
Open Journal (View → Toolbox → Experts)

Within 30-60 seconds you should see:
✅ "Forex Calendar Updated: X events cached"

If error:
⚠️ "Forex Calendar WebRequest Failed: HTTP..."
→ Check internet or broker settings
```

### Step 3: Monitor Events (1 week)

```
Watch dashboard for:
[NEXT]   21:30 | USD | HIGH   → Normal (upcoming event)
[ACTIVE] 23:00 | USD | HIGH   → YELLOW (trading blocked NOW)

When [ACTIVE] appears:
1. Verify "TRADING BLOCKED" in red
2. No new trades should execute
3. Check Journal: "NEWS EVENT DETECTED..."
4. Wait for event window to pass
5. Trades resume when status returns to [NEXT]
```

### Step 4: Fine-Tune (if needed)

```
Too many false blocks?
→ Reduce NewsBlockingMinutesBefore: 30 → 20
→ Set NewsFilterLevel = 1 (HIGH only)

Missing real events?
→ Increase NewsBlockingMinutesAfter: 60 → 90
→ Set NewsFilterLevel = 2 (include MEDIUM)
```

---

## 6. MONITORING & JOURNAL LOGS

### Key Log Messages

| Message | Meaning | Action |
|---------|---------|--------|
| `✅ Forex Calendar Updated: 8 events cached` | API success | ✅ All good |
| `⚠️ NEWS EVENT DETECTED: Trading blocked...` | Event active, blocking | ✅ Normal |
| `⚠️ VOLATILITY SPIKE: Market stressed...` | ATR spike detected | ✅ Normal |
| `ERROR: Symbol AUDCAD not found` | Wrong symbol name | ❌ Fix broker symbol |
| `ERROR: Insufficient margin...` | Account too small | ❌ Reduce lot or add funds |

### Daily Monitoring (5 minutes)

- [ ] Dashboard visible
- [ ] Filter Status green or properly blocked
- [ ] Free Margin > 50% of balance
- [ ] No error messages

---

## 7. RISK MANAGEMENT

### Lot Sizing by Account Size

| Account | Conservative | Moderate | Notes |
|---------|--------------|----------|-------|
| $5,000 | 0.01 | 0.02 | Tight risk control |
| $10,000 | 0.05 | 0.10 | Recommended starting |
| $25,000 | 0.10 | 0.25 | More flexibility |
| $50,000 | 0.20 | 0.50 | Established account |

### Drawdown Management

```
MaxDrawdownPercent = 2.0 (CONSERVATIVE)
  If $50k account → stops at $49k (-$1,000)
  Best for: New traders
  
MaxDrawdownPercent = 3.0 (MODERATE)
  If $50k account → stops at $48.5k (-$1,500)
  Best for: Experienced traders

When drawdown reached:
  → All trades blocked (Global_29_bo = true)
  → Existing positions stay open
  → Manual recovery needed
  → Restart EA after recovery
```

### TakeProfit Strategy

```
20 pips = Quick scalp profits
30 pips = BALANCED (default) ← Recommended
50 pips = Conservative, larger targets
```

---

## 8. TROUBLESHOOTING

### EA Loaded but Not Trading

**Check Filter Status**:
- If BLOCKED (red/yellow) → Wait for event to pass
- If OK (green) → Check free margin

**Check Free Margin**:
- If < 300 USD → Insufficient capital (add funds or reduce lot)
- If > 300 USD → Check Journal for errors

**Check Journal**:
- Search for "ERROR:" messages
- Look for API failures
- Note any warnings

### Dashboard Not Showing

**Solution**:
1. Right-click chart → **Attach EA** again
2. Check `ShowDashboard = true` in Inputs
3. Restart MT5 if still hidden

### "WebRequest Failed" Error

**Solution**:
1. Check internet connection
2. Test broker WebRequest: Ask broker if MT5 allowed to use WebRequest
3. If broker blocks: Disable `NewsFilterEnabled`

---

## 9. QUICK START CHECKLIST

### ✅ Week 1: Demo Testing
- [ ] Load EA on demo AUDCAD M15
- [ ] Verify dashboard appears
- [ ] Set `LotSizingValueFixed = 0.05`
- [ ] Set `MaxDrawdownPercent = 2.0`
- [ ] Let run for 3-5 days
- [ ] Check win rate in bottom panel (should be > 40%)

### ✅ Week 2: Enable News Filter
- [ ] Set `NewsFilterEnabled = true`
- [ ] Set `NewsFilterLevel = 1`
- [ ] Verify Journal: "Forex Calendar Updated"
- [ ] Watch for [ACTIVE] events (should block trades)
- [ ] Continue for 3-5 days

### ✅ Week 3: Consider Go Live
- [ ] Review total P&L (should be positive)
- [ ] Check win rate maintained
- [ ] Verify no drawdown exceeding 2%
- [ ] Switch to live with REDUCED lot (0.01 - 0.02)
- [ ] Monitor daily

---

## 10. PARAMETER PRESETS

### Conservative (Safest)
```
NewsFilterEnabled = true
NewsFilterLevel = 1 (HIGH only)
NewsBlockingMinutesBefore = 45
NewsBlockingMinutesAfter = 90
MaxDrawdownPercent = 2.0
LotSizingValueFixed = 0.02
VolatilityFilterEnabled = true
VolatilitySpikeThreshold = 2.0
```

### Balanced (Recommended)
```
NewsFilterEnabled = true
NewsFilterLevel = 1
NewsBlockingMinutesBefore = 30
NewsBlockingMinutesAfter = 60
MaxDrawdownPercent = 2.5
LotSizingValueFixed = 0.05
VolatilityFilterEnabled = false (enable after 1 month)
VolatilitySpikeThreshold = 1.5
```

### Aggressive (Experienced Only)
```
NewsFilterEnabled = true
NewsFilterLevel = 2 (include MEDIUM)
NewsBlockingMinutesBefore = 15
NewsBlockingMinutesAfter = 30
MaxDrawdownPercent = 3.0
LotSizingValueFixed = 0.10
VolatilityFilterEnabled = true
VolatilitySpikeThreshold = 1.3
```

---

## Support & Next Steps

- **Ready to trade?** → Use Week 1 checklist
- **Enable filters?** → Follow Section 5 (News Filter)
- **Fine-tuning needed?** → Review Section 7 (Risk Management)
- **Troubleshooting?** → Check Section 8
