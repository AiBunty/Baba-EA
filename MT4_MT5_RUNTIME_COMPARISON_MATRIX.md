# MT4 / MT5 RUNTIME COMPARISON MATRIX

Status: Phase C readiness matrix (runtime proof template).

This file is the comparison template for the runtime validation phase.
It is intentionally limited to evidence capture and comparison only.

| Scenario | Expected MT4 | Observed MT4 | Expected MT5 | Observed MT5 | Pass / Fail | Notes |
|---|---|---|---|---|---|---|
| 1. BUY success | MT4 success path | TBA | MT5 success path | TBA | TBA | |
| 2. SELL success | MT4 success path | TBA | MT5 success path | TBA | TBA | |
| 3. Split BUY | MT4 split chunk path | TBA | MT5 split chunk path | TBA | TBA | |
| 4. Split SELL | MT4 split chunk path | TBA | MT5 split chunk path | TBA | TBA | |
| 5. Spread reject BUY | MT4 spread rejection path | TBA | MT5 spread rejection path | TBA | TBA | |
| 6. Spread reject SELL | MT4 spread rejection path | TBA | MT5 spread rejection path | TBA | TBA | |
| 7. Retryable BUY | MT4 retry path | TBA | MT5 retry path | TBA | TBA | |
| 8. Retryable SELL | MT4 retry path | TBA | MT5 retry path | TBA | TBA | |
| 9. Fatal BUY | MT4 fatal termination path | TBA | MT5 fatal termination path | TBA | TBA | |
| 10. Fatal SELL | MT4 fatal termination path | TBA | MT5 fatal termination path | TBA | TBA | |
| 11. Partial BUY | N/A (no source-backed equivalent path) | N/A | MT5 DONE_PARTIAL enhancement path | TBA | TBA | |
| 12. Partial SELL | N/A (no source-backed equivalent path) | N/A | MT5 DONE_PARTIAL enhancement path | TBA | TBA | |

## Release gates before production

- REQ-1 PASS
- REQ-2 PASS
- REQ-3 PASS
- REQ-4 PASS
- REQ-5 PASS
- REQ-6 PASS
- REQ-7 PASS
- REQ-8 PASS
- Scenario 1–12 PASS
- No runtime regressions
- No unexpected state mutations
- No infinite retry loops
- No volume drift
- No split-volume mismatch
