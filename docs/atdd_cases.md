# ATDD Acceptance Cases: loans-left message

Feature (extension of FR-13): after a successful borrow, the system tells the member how many more books they can borrow.

Message format: `Book issued successfully. You can borrow N more book(s).`

| ID | Given | When | Then |
|---|---|---|---|
| AC-01 | A member with no active loans | The member borrows 1 book | The message says the member can borrow 4 more book(s) |
| AC-02 | A member with 4 active loans | The member borrows a 5th book | The message says the member can borrow 0 more book(s) |
| AC-03 | A member who borrowed 3 books and returned 1 | The member borrows another book | The message says the member can borrow 2 more book(s) |

Status: defined before implementation (TDD cycle 3).
