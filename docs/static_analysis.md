# Static Analysis Report

Tools: flake8 (style and quality), bandit (security). Raw reports: docs/flake8_report.txt, docs/bandit_report.txt.

## flake8: 19 findings

| Code | Count | Location | Meaning | Severity | Action |
|---|---|---|---|---|---|
| F401 | 14 | __init__.py, Book.py, Member.py, book_routes.py, import_routes.py, member_routes.py, transaction_routes.py | Unused imports | Low | Not fixed (does not change behavior) |
| E402 | 1 | app/__init__.py:16 | Import not at top of file | Low | Not fixed (routes are imported after app is created to avoid a circular import) |
| E722 | 2 | book_routes.py:72, member_routes.py:67 | Bare except hides all errors | Medium | Recorded as DEFECT-02 |
| E501 | 1 | import_routes.py:12 | Line too long (143 chars) | Low | Not fixed |

## bandit: 2 findings

| ID | Issue | Severity | Location | Action |
|---|---|---|---|---|
| B113 | requests call without timeout | Medium | OpenLibrary lookup and Frappe import | Recorded as DEFECT-03; OpenLibrary call is mocked in tests |

## Conclusion
No critical security issues. Two quality or robustness issues are recorded as defects. Most flake8 findings are style only and are intentionally not fixed, to keep the SUT unchanged.
