# Traceability Matrix

| Requirement | Description | Test cases | Tests | Result | Defects |
|---|---|---|---|---|---|
| FR-01 | Search books by title or author | TC-37, TC-38, TC-39, TC-40, TC-51, TC-54, TC-58 | 7 | 7/7 passed | - |
| FR-02 | Add a book (ISBN-13 unique) | TC-41 | 1 | 0/1 passed | DEFECT-03 |
| FR-03 | Edit and delete a book | TC-42, TC-43 | 2 | 2/2 passed | - |
| FR-04 | Add a member (username unique) | TC-44, TC-52 | 2 | 2/2 passed | - |
| FR-05 | Edit, delete and search members | TC-45, TC-46, TC-47, TC-48 | 4 | 4/4 passed | - |
| FR-06 | Member page shows loans and total fine | TC-34, TC-54 | 2 | 2/2 passed | - |
| FR-07 | Issue creates a transaction (due in 7 days) | TC-25, TC-26, TC-54, TC-58 | 4 | 3/4 passed | DEFECT-02 |
| FR-08 | Borrowing rule (3 conditions) | TC-08, TC-14, TC-15, TC-16, TC-17, TC-18, TC-19, TC-20, TC-21, TC-22, TC-23, TC-24, TC-26, TC-27, TC-28, TC-29, TC-30, TC-55 | 18 | 18/18 passed | DEFECT-06 |
| FR-09 | Fine = days late x 1 on unreturned books | TC-01, TC-02, TC-03, TC-04, TC-05, TC-06, TC-07, TC-08, TC-09, TC-28, TC-29, TC-34, TC-55 | 13 | 13/13 passed | - |
| FR-10 | Return a book | TC-31, TC-32, TC-33, TC-54, TC-55, TC-56 | 6 | 6/6 passed | - |
| FR-11 | Loan states: borrowed, overdue, returned | TC-31, TC-32, TC-34, TC-53, TC-54 | 5 | 5/5 passed | DEFECT-01 (fixed) |
| FR-12 | Transactions page | TC-53, TC-54 | 2 | 2/2 passed | DEFECT-01 (fixed) |
| FR-13 | Maximum 5 active loans (new feature) | TC-10, TC-11, TC-12, TC-13, TC-17, TC-23, TC-35, TC-36, TC-56, TC-57, TC-59, TC-60, TC-61, TC-62, TC-63, TC-64 | 16 | 16/16 passed | - |

Requirements without tests: none
