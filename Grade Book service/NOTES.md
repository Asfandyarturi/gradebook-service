# Code Smells in build_report

| Smell | Where | Refactoring |
|---|---|---|
| Unclear names | Variables r, t, g, m, avg, ag and text | Rename Variable |
| Long function | build_report() performs multiple tasks | Extract Function |
| Duplicate code | Two similar if/elif grade conditions | Extract Function |
| Magic numbers | Numbers 85, 70 and 50 | Named Constant |