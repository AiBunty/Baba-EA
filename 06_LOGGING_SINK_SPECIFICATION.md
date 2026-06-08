# 06 LOGGING SINK SPECIFICATION

Status: Frozen specification artifact for Phase C.

## Supported sinks

1. File sink
2. Console sink
3. CSV sink

## Default sink

Use the file sink first for deterministic runtime capture.

## Output rules

- Each checkpoint append event must be written atomically when possible.
- The sink must be gated behind ENABLE_PHASE_C_LOGGING.
- The sink must not alter trade behavior or volume calculations.
- The sink must preserve timestamp ordering.

## File sink

- Create a runtime log file under the project output folder or a dedicated Phase C log directory.
- Each row must contain the CSV schema defined in 03_CSV_SCHEMA_SPECIFICATION.md.

## Console sink

- Useful for quick manual inspection during validation.
- Must not replace the file sink as the authoritative record.

## CSV sink

- Preferred for later comparison and regression analysis.
- Header must match the schema in 03_CSV_SCHEMA_SPECIFICATION.md.
