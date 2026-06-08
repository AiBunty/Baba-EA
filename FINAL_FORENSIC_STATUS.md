# FINAL FORENSIC STATUS

Extraction timestamp: 2026-06-07
Source file: baba.mql5

## Outcome

B. Behavioral Evidence Present, Certification Not Supportable

## Basis

- Current source anchors were extracted directly from baba.mql5 after citation reconciliation.
- The original audit line-number layer was misaligned with the current source file due to drift, so the old citation chain is not trustworthy as a certification artifact.
- Reconciled excerpts now provide current, source-backed evidence for several requirements, especially REQ-1, REQ-2, REQ-6, and REQ-8.
- The remaining caution area is control-flow breadth: REQ-3, REQ-4, REQ-5, and REQ-7 require broader loop and branch extraction before they can be treated as fully proven.

## Re-evaluated requirement status

| Requirement | Status |
|---|---|
| REQ-1 Retcode Snapshot Timing | PROVEN |
| REQ-2 DV-A Partial Fill Handling | PROVEN |
| REQ-3 S2 Remaining Volume Ownership | PARTIALLY PROVEN |
| REQ-4 P1-A State Persistence | PARTIALLY PROVEN |
| REQ-5 Sleep Ordering | PARTIALLY PROVEN |
| REQ-6 Price Refresh | PROVEN |
| REQ-7 Fatal Bucket Routing | PARTIALLY PROVEN |
| REQ-8 No Wrapper Leakage | PROVEN |

## Final verdict

The original citation layer was invalid because of line-number drift, but the reconciliation pass produced current source anchors and direct excerpts. Several requirements are now directly supported by reconciled source evidence, while others still require broader control-flow extraction before full forensic certification can be claimed. The strongest defensible conclusion is that substantial behavioral evidence is present, but complete certification remains not supportable at this stage.
