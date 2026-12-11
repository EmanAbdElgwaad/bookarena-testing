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
