# MT4 Dashboard Object Inventory (extracted from baba.mql4)

This inventory is based on the MT4 dashboard creation path in baba.mql4, especially the object helpers in lizong_31(), lizong_46(), lizong_48(), lizong_49(), and lizong_50().

## 1. Fixed dashboard controls

| Object name | Type | Evidence in MT4 source | Notes |
|---|---|---|---|
| but_Buy | Button | lizong_49() creates it with lizong_50(..., "but_Buy", ... ) | Manual Buy trigger |
| but_Sell | Button | lizong_49() creates it with lizong_50(..., "but_Sell", ... ) | Manual Sell trigger |
| but_Pair | Button | lizong_49() creates it with lizong_50(..., "but_Pair", ... ) | Symbol selection / pair cycling |
| but_Suspend | Button | lizong_49() creates it with lizong_50(..., "but_Suspend", ... ) | Suspend / allow grids |
| R_Label | Canvas / logo panel | lizong_46() creates object "R_Label" via Global_10_a_167.CreateBitmap(...) | Logo / branding panel |

## 2. Dashboard metric labels created by lizong_31()

The MT4 dashboard uses a label/value pair pattern with names like "GraphicsC<Y>" and "GraphicsV<Y>".

| Object name pattern | Meaning | Label text seen in source |
|---|---|---|
| GraphicsC23 | label | "Start lot:" |
| GraphicsV23 | value | DoubleToString(lizong_34(...), 2) |
| GraphicsC37 | label | "Currencies:" |
| GraphicsV37 | value | string(ArraySize(Global_22_a_168_ko)) |
| GraphicsC51 | label | "Leverage:" |
| GraphicsV51 | value | "1:" + AccountInfoInteger(ACCOUNT_LEVERAGE) |
| GraphicsC65 | label | "Lots opened:" |
| GraphicsV65 | value | DoubleToString(sum of opened lots, 3) |
| GraphicsC79 | label | "Floating PnL:" |
| GraphicsV79 | value | DoubleToString(floating PnL, 2) |
| GraphicsC93 | label | "Comment:" |
| GraphicsV93 | value | TradeComment truncated to 20 chars |

## 3. Object creation / update behavior to mirror in MT5

The MT4 dashboard relies on:

- lizong_31(...) for label creation/update
- lizong_50(...) for button/canvas creation
- lizong_48(...) for button click handling and state toggling
- lizong_49(...) for full dashboard refresh

Important parity points to compare with MT5:

- object names and IDs must match
- button sizes and positions must match
- text labels must match exactly
- font size / font family must match
- button background colors and states must match
- the dashboard refresh path must be timed the same way

## 4. Immediate extraction conclusion

The MT4 dashboard is not a single simple panel. It is a combination of:

1. branding/logo object
2. manual trade buttons
3. a statistics label/value block
4. a live status / comment block
5. a button state / suspend control block

This inventory is the first extraction artifact to use as the visual master of truth for the MT5 reconstruction.
