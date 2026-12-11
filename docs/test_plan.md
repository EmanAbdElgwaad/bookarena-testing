# Test Plan: BookArena Library Management System

**Course:** CSC411 - Software Verification and Validation
**Team:** Eman Elsayed Mohamed AbdElgwaad (320230193), Reem Ahmed Amin (320230199)
**SUT:** BookArena (https://github.com/aldrinjenson/flask-library-management)
**Version:** 1.0, December 2026

## 1. Objectives
- Verify that BookArena behaves as described by requirements FR-01 to FR-13.
- Find and document real defects, with steps, root cause and evidence.
- Add and verify one new feature (FR-13, maximum 5 active loans per member) using TDD, ATDD and BDD.
- Provide a go / no-go recommendation in the final completion report.

## 2. Scope
**In scope:** search books, add member, issue book, return book, fine calculation. Modules: Books, Members, Transactions and their interactions (FR-01 to FR-13).

**Out of scope:** Frappe API import, OpenLibrary details (mocked), visual styling, login (none exists), penetration testing (only bandit).

## 3. Test Strategy

| Level | Minimum | Focus | Example |
|---|---|---|---|
| Component | 10 | Single function or route in isolation | calculate_total_fine() with 3 days late |
| Integration | 5 | Modules working together | Issue book reads the member's fine and blocks at > 500 |
| System | 5 | Full end-to-end scenario | Add member, add book, issue, return |
| Acceptance | 3 | Librarian's needs | A librarian can see which books are overdue |

**Design techniques**
- Equivalence partitioning: total fine (0, 1-500, over 500), active loans, search type, username (new/duplicate).
- Boundary value analysis: fine (499, 500, 501), active loans (4, 5, 6), days late (0, 1, 2).
- Decision table: borrowing rule FR-08 (3 conditions).
- State transition: loan workflow FR-11 (borrowed, overdue, returned).
- White-box: statement and branch coverage on calculate_total_fine() and the borrowing-eligibility check, measured before and after adding tests.

**Static testing:** requirements review, then flake8 and bandit on the source.
**Non-functional:** Locust on book search, issue and return, three load levels.
**Test-first:** TDD, ATDD and BDD on FR-13.

## 4. Tools
| Purpose | Tool |
|---|---|
| Test runner | pytest |
| Simulated browser | Flask test client |
| Coverage | coverage.py (pytest-cov) |
| Mocking OpenLibrary | unittest.mock |
| Static analysis | flake8, bandit |
| Performance | Locust |
| BDD | pytest-bdd |
| CI | GitHub Actions |
| Version control | Git and GitHub |

## 5. Test Environment
- Python 3.12, Flask, Flask-SQLAlchemy, SQLite, Windows.
- Tests run on a separate database (`test_project.db`) selected by `DATABASE_URL`. The real `project.db` is never touched (safety check in `tests/conftest.py`).
- Reset: each test drops and recreates all tables.
- Run all tests with one command: `pytest`.
- Test data: created by each test through the HTTP routes, so tests are independent.

## 6. Entry and Exit Criteria
**Entry:** SUT runs locally, test database works, requirements are written.
**Exit:**
- All planned tests executed, with results recorded.
- Every requirement has at least one test (traceability matrix).
- No open defect of High severity, or it is documented as known.
- Coverage measured before and after, with the remaining gaps explained.
- CI pipeline runs the full suite.

## 7. Roles
| Area | Owner |
|---|---|
| Test plan, risks, requirements review, static analysis | Eman |
| Test design (EP, BVA, decision table, state), white-box, defect register | Eman |
| Automated tests (component, integration, system, acceptance) | Reem |
| TDD / ATDD / BDD on FR-13, Locust, CI | Reem |
| Traceability matrix, final report | Both |
| Individual reflection | Each one |

## 8. Schedule
| Dates | Work |
|---|---|
| 9-15 Dec | Setup, Git, tools, first defect (done) |
| 16-18 Dec | Test plan, risks, requirements review, static analysis, test design |
| 19-21 Dec | Automated tests and coverage |
| 22-23 Dec | TDD / ATDD / BDD, Locust |
| 24 Dec | CI, traceability, report |
| 25-26 Dec | Buffer |
| 27 Dec | Submission |

## 9. Risk Register

Score = Likelihood (1-3) x Impact (1-3).

| ID | Risk | L | I | Score | Mitigation |
|---|---|---|---|---|---|
| R-01 | Loan state is not stored in the database, it is derived from dates, so state tests depend on today's date | 3 | 3 | 9 | Control dates in tests by creating transactions with fixed issue and due dates |
| R-02 | The book details page calls OpenLibrary, so tests could fail without internet | 3 | 2 | 6 | Mock `get_more_book_details` with unittest.mock |
| R-03 | Tests could erase the real data in `project.db` | 2 | 3 | 6 | Separate test database and the safety assert in conftest.py |
| R-04 | No limit on active loans exists yet (FR-13 is new), so the borrowing rule is incomplete | 3 | 2 | 6 | Implement FR-13 with TDD and document it in Git |
| R-05 | Fine is only calculated for unreturned books, so a late return may erase the fine | 3 | 3 | 9 | Write tests for this on the fine and return flow, and record a defect if confirmed |
| R-06 | The same book can be borrowed by several members at once (no availability check) | 2 | 3 | 6 | Add an integration test; document the behavior and the finding |
| R-07 | Missing validation: the borrow form can fail with a missing member or book | 2 | 2 | 4 | Add negative tests with missing and invalid inputs |
| R-08 | Time pressure: the project is due on 27 Dec with other deadlines nearby | 3 | 3 | 9 | Fixed schedule, buffer days, daily small tasks |
| R-09 | Tool problems (Locust, CI, GitHub login) can waste time | 2 | 2 | 4 | Install and test tools early; keep a manual fallback |
| R-10 | Team members do uneven work, or Git history does not show both contributions | 2 | 3 | 6 | Add Reem as collaborator now; each commits under her own name |

**Top risks (score 9):** R-01, R-05, R-08.
