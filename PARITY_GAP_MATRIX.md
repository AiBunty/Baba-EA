# MT4 → MT5 PARITY GAP MATRIX

Status: Evidence-first parity checklist for the current MT5 conversion.
Master of Truth: baba.mql4
Current target: baba.mql5

## Current blocker order

1. Lot-size / profile parity
2. Trade lifecycle parity
3. Dashboard runtime values
4. Dashboard / UI visual parity
5. Warning cleanup and optimization

## Why this order matters

The highest-priority blocker is the lot/profile path, not dashboard inventory work.

Profile → lizong_34() → raw lot → normalized lot → displayed lot → first order lot

The main proof questions are:
1. Is the profile calculation correct?
2. Is lot normalization correct?
3. Is the dashboard displaying the right variable?

## Proof ladder

### Phase A — profile / lot trace
- Record SelectedProfile, DepositLoadPercent, Balance, Equity, FreeMargin, Leverage
- Compare RawLot, NormalizedLot, DisplayedLot, FirstTradeLot

### Phase B — manual trade path
- Compare Buy / Sell routing and rejection handling

### Phase C — dashboard runtime values
- Confirm the displayed lot value comes from the same MT4 source path

## Immediate next action

Trace the lot/profile path in MT4 and MT5 before any UI reconstruction.
