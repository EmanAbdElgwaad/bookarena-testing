# Defect Register

## DEFECT-01: Transactions page crashes when a book is not yet returned

| Field | Value |
|---|---|
| ID | DEFECT-01 |
| Module | Transactions |
| Related requirement | FR-12 (transactions list page) |
| Severity | High |
| Priority | High |
| Status | Fixed and verified |
| Found by | Manual exploratory testing, then automated test |

**Steps to reproduce**
1. Add a member and a book.
2. Borrow the book for the member (POST /transaction/add).
3. Open the Transactions page (GET /transactions).

**Expected result:** The list is displayed, and the return date column shows "Not returned".

**Actual result:** Internal Server Error (500). The whole page fails.
Error: `jinja2.exceptions.UndefinedError: 'None' has no attribute 'strftime'`

**Root cause:** In `app/templates/transactions/list.html` line 36, the template calls `.strftime()` on `return_date` before checking if it is empty. For an unreturned book `return_date` is `None`, so the `or "Not returned"` fallback is never reached.

**Fix:** Check the value first:
`{{ transaction.return_date.strftime('%d-%m-%Y') if transaction.return_date else "Not returned" }}`

**Evidence**
- Failing test: `tests/test_transactions.py::test_transactions_page_loads_with_unreturned_book`
- Screenshot: `evidence/defect01_failing_test.png`
- Failing commit: `7c2f8b2`
- Fix commit: `59c8226`
- Confirmation: 4 passed after the fix
## DEFECT-02: Transaction constructor ignores the return_date argument

| Field | Value |
|---|---|
| ID | DEFECT-02 |
| Module | Transactions (model) |
| Related requirement | FR-07 (issue creates a transaction) |
| Severity | Medium |
| Priority | Medium |
| Status | Open (not fixed, kept as a documented finding) |
| Found by | Code reading, then automated test |

**Steps to reproduce**
1. Create `Transaction(member_id=1, book_id=1, issue_date=d, due_date=d, return_date=today)`.
2. Read `t.return_date`.

**Expected result:** `return_date` equals the value passed (today).

**Actual result:** `return_date` is `None`.

**Root cause:** In `app/model/Transaction.py`, the last line of `__init__` is `self.return_date = self.return_date`. It assigns the attribute to itself instead of using the `return_date` parameter.

**Impact:** Any code that builds a Transaction with a return date loses it. The current routes always pass `None`, so the user-visible behavior is not affected today, but the model is wrong and fragile.

**Suggested fix:** `self.return_date = return_date`

**Evidence**
- Failing test: `tests/test_constructor.py::test_constructor_keeps_return_date`
- Screenshot: `evidence/defect02_failing_test.jpg`

## DEFECT-03: Adding a book with a duplicate ISBN-13 crashes the page

| Field | Value |
|---|---|
| ID | DEFECT-03 |
| Module | Books |
| Related requirement | FR-02 (ISBN-13 shall be unique) |
| Severity | Medium |
| Priority | Medium |
| Status | Open (documented finding) |
| Found by | Automated test |

**Steps to reproduce**
1. Add a book with ISBN-13 9780000000001.
2. Add another book with the same ISBN-13 (POST /books/add/).

**Expected result:** The second book is rejected with a clear error message and the page stays usable.

**Actual result:** Unhandled `sqlalchemy.exc.IntegrityError` (UNIQUE constraint failed: books.isbn13). The user sees an Internal Server Error.

**Root cause:** In `app/routes/book_routes.py` (`addBooks`, line 50) `db.session.commit()` is called with no `try/except` and no `rollback()`. The database rejects the duplicate, but the route does not handle the error. The members route (`addMembers`) handles the same case correctly with `except IntegrityError`.

**Suggested fix:** Wrap the commit in `try/except IntegrityError`, call `db.session.rollback()`, and flash an error message.

**Evidence**
- Failing test: `tests/test_books_members.py::test_duplicate_isbn13_rejected_gracefully`
- Screenshot: `evidence/defect03_failing_test.jpg`

## DEFECT-04: Bare `except` hides errors when editing books and members

| Field | Value |
|---|---|
| ID | DEFECT-04 |
| Module | Books, Members |
| Related requirement | FR-03, FR-05 (edit book / edit member) |
| Severity | Medium |
| Priority | Medium |
| Status | Open (documented finding) |
| Found by | Static analysis (flake8 E722) |

**Location:** `app/routes/book_routes.py:72` and `app/routes/member_routes.py:67`.

**Description:** The edit routes catch every exception with a bare `except:` and only flash a generic message. The real error (for example a duplicate username) is hidden and nothing is logged.

**Root cause:** `except:` without an exception type and without logging or rollback.

**Suggested fix:** Catch `IntegrityError`, call `db.session.rollback()`, and log the error.

**Evidence:** `docs/flake8_report.txt`, `docs/static_analysis.md`

## DEFECT-05: External HTTP requests have no timeout

| Field | Value |
|---|---|
| ID | DEFECT-05 |
| Module | Books (book details), Import |
| Related requirement | Outside the scoped requirements (external services) |
| Severity | Medium |
| Priority | Low |
| Status | Open (documented finding; the OpenLibrary call is mocked in tests) |
| Found by | Static analysis (bandit B113) |

**Location:** `app/utils.py:12` and `app/routes/import_routes.py:13`.

**Description:** `requests.get()` is called without a timeout. If the external service is slow or down, the page can hang.

**Suggested fix:** Pass `timeout=5` and handle `requests.RequestException`.

**Evidence:** `docs/bandit_report.txt`

## DEFECT-06: The same book can be issued to two members at the same time

| Field | Value |
|---|---|
| ID | DEFECT-06 |
| Module | Transactions |
| Related requirement | FR-08 (no availability rule; found in requirements review #3) |
| Severity | Medium |
| Priority | Medium |
| Status | Open (requirement gap, behavior confirmed by a test) |
| Found by | Requirements review, then automated test |

**Steps to reproduce**
1. Add two members and one book.
2. Issue the book to member 1.
3. Issue the same book to member 2 (POST /transaction/add).

**Expected result:** The second issue is rejected, because the book is already on loan (a book has no copy count).

**Actual result:** Both loans are created.

**Root cause:** `check_borrow_eligibility` only checks the member's own loans. The system has no copy or availability concept.

**Evidence:** `tests/test_borrow_rules.py::test_same_book_two_members` (passes, documenting the current behavior).

## Defect summary

| ID | Title | Severity | Status |
|---|---|---|---|
| DEFECT-01 | Transactions page crashes (return_date is None) | High | Fixed and verified |
| DEFECT-02 | Transaction constructor ignores return_date | Medium | Open |
| DEFECT-03 | Duplicate ISBN-13 crashes the add-book route | Medium | Open |
| DEFECT-04 | Bare except in edit routes | Medium | Open |
| DEFECT-05 | External requests without timeout | Medium | Open |
| DEFECT-06 | Same book issued to two members | Medium | Open |
