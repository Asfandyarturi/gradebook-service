# Code Smells in build_report

| Smell | Where | Refactoring |
|---|---|---|
| Unclear names | Variables r, t, g, m, avg, ag and text | Rename Variable |
| Long function | build_report() performs multiple tasks | Extract Function |
| Duplicate code | Two similar if/elif grade conditions | Extract Function |
| Magic numbers | Numbers 85, 70 and 50 | Named Constant |
# Lab 08: Dependency Analysis

## pct() Callers

| Caller | Hidden dependency | Change needed |
|---|---|---|
| Handler student detail route (line 143) | Global STATE | Pass STATE explicitly |
| Handler report route (line 157) | Global STATE | Pass STATE explicitly |
| tests/test_pct.py | Patched global STATE through loaded fixture | Pass local state explicitly |
| tests/test_properties.py | No pct() dependency found | No pct() change currently needed |

## Dependency Details

- pct(sid) reads marks and assessments directly from global STATE.
- Both HTTP routes call pct(sid).
- Percentage tests use the loaded fixture, which patches gradebook.STATE.
- Property tests currently test ensure_weight_fits(), not pct().
- report.py is outside the scope of Lab 08.
# Task 5: Independent State Testing

## Test Added

Added test_percentage_uses_independent_states() in tests/test_pct.py.

## Verification

- Created two independent state dictionaries.
- Used the same student ID in both states.
- Added different marks to each state.
- Verified that each state produces its own percentage.
- Verified that calculating one percentage does not affect the other state.

## Result

The pct() function works independently with supplied state dictionaries and does not depend on global STATE.
# Lab 08: Observed HTTP Response

## GET /report Characterisation Test

The GET /report endpoint returned HTTP status 200.

The response contained students in insertion order:

1. S2 — Bilal — percentage "7.5"
2. S1 — Ayesha — percentage "0"

The response remained unchanged after passing state explicitly to pct().

## Behaviour to Address Separately

Students without marks currently receive the percentage string "0". In a future improvement, percentage formatting could be standardized to "0.0". This behaviour was intentionally left unchanged in Lab 08.

## GitHub Repository

https://github.com/Asfandyarturi/gradebook-service

All five tasks were committed and pushed to the main and legacy-seams branches.