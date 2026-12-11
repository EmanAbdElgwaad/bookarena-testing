# Test Design

## 1. Equivalence Partitioning (EP)

| Input | Partition | Example | Expected |
|---|---|---|---|
| Total fine (FR-08b) | Zero fine | 0 | Borrow allowed |
| | Valid fine | 1 to 500 | Borrow allowed |
| | Over limit | more than 500 | Borrow rejected |
| Active loans (FR-13) | Few | 0 to 4 | Borrow allowed |
| | Full | 5 or more | Borrow rejected |
| Search type (FR-01) | Title / Author | title, author | Matching books |
| Search text | Empty / match / no match | "", "harry", "zzz" | All / some / empty list |
| Username (FR-04) | New / duplicate | eman1 twice | Accepted / rejected |

## 2. Boundary Value Analysis (BVA)

| Input | Boundary values | Expected |
|---|---|---|
| Total fine | 499, 500, 501 | Allowed, allowed, rejected |
| Active loans | 4, 5, 6 (before issuing) | 4 allowed, 5 rejected |
| Days late | 0, 1, 2 | Fine 0, 1, 2 |

Note: with 5 active loans a new borrow is rejected, so the 6th book is refused.

## 3. Decision Table: Borrowing Rule (FR-08)

Conditions: C1 = no duplicate loan of the same book, C2 = total fine <= 500, C3 = active loans < 5.

| Rule | C1 | C2 | C3 | Result |
|---|---|---|---|---|
| R1 | Y | Y | Y | Allowed |
| R2 | N | Y | Y | Rejected (already holds book) |
| R3 | Y | N | Y | Rejected (fine too high) |
| R4 | Y | Y | N | Rejected (loan limit) |
| R5 | N | N | Y | Rejected |
| R6 | N | Y | N | Rejected |
| R7 | Y | N | N | Rejected |
| R8 | N | N | N | Rejected |

Only R1 allows the loan. R2 to R4 are the key tests, one failing condition each.

## 4. State Transition: Loan (FR-11)

States: borrowed, overdue, returned.

| From | Event | To | Valid |
|---|---|---|---|
| (none) | Issue book | borrowed | Yes |
| borrowed | Return | returned | Yes |
| borrowed | Due date passes | overdue | Yes (derived) |
| overdue | Return | returned | Yes |
| returned | Return again | (rejected) | No |
| returned | Due date passes | stays returned | No change |
