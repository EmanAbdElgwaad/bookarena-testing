# Completion Report and Go / No-Go Recommendation

System under test: BookArena (Flask, SQLAlchemy, SQLite)
Team: Eman Elsayed Mohamed AbdElgwaad (320230193), Reem Ahmed Amin (320230199)
Date: 12 December 2026

## 1. What was tested
Books, Members and Transactions modules (FR-01 to FR-13) and their interactions. Out of scope: Frappe import, OpenLibrary details (mocked), styling, login, penetration testing.

## 2. Results (from real runs)
| Item | Result |
|---|---|
| Automated tests | 64 (62 passed, 2 expected failures marked xfail for open defects) |
| Levels | component 25, integration 24, system 9, acceptance 6 |
| Requirements without tests | none (see traceability_matrix.md) |
| Statement and branch coverage, whole app | 55% before, 72% after |
| White-box, two functions | calculate_total_fine and check_borrow_eligibility: 100% statement and 100% branch, before and after |
| Test-first | 3 TDD cycles (Red, Green, Refactor), ATDD (3 cases), BDD (3 scenarios), all committed in order |
| Performance (Locust, 1, 10 and 30 users, 3 runs each) | All 3 acceptance criteria met at all levels; median p95 48, 86 and 470 ms; 0% errors |
| CI | Green runs on main; one controlled red run on branch ci-controlled-failure |

## 3. Defects
| ID | Title | Severity | Status |
|---|---|---|---|
| DEFECT-01 | Transactions page crashes when a book is not returned | High | Fixed and verified |
| DEFECT-02 | Transaction constructor ignores return_date | Medium | Open |
| DEFECT-03 | Duplicate ISBN-13 crashes the add-book route | Medium | Open |
| DEFECT-04 | Bare except in edit routes | Medium | Open |
| DEFECT-05 | External requests without timeout | Medium | Open |
| DEFECT-06 | Same book can be issued to two members | Medium | Open |

No High or Critical defect is open.

## 4. Known limits and residual risks
- The fine counts only unreturned books, so a late return removes the fine (requirement gap, see requirements_review.md).
- Overall coverage is 72% because import_routes.py (out of scope) is almost untested.
- Performance: one machine, 60 seconds per run, Locust and server on the same machine. At 30 users return book and list transactions are clearly slower than search; the cause (SQLite write locking, listing all transactions) is a hypothesis, not proven.
- Defects were found with the tests we designed; other defects may exist.

## 5. Recommendation
GO, conditional. The core flows (search, borrow, return, fine, loan limit) behave as specified, performance is acceptable at the tested load, and the only High defect is fixed. Conditions before real use: fix DEFECT-03 and DEFECT-06 (a user can hit an error page, and one book can be lent twice), and decide the rule for fines on late returns.

## 6. Retrospective
- Went well: tests written first for the new feature; reports generated from real runs; every step in its own commit.
- To improve: start the CI earlier, add Reem as collaborator on day one, and keep the terminal in the inner folder to avoid repeated mistakes.
