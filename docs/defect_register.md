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