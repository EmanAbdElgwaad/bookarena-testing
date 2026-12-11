# Requirements Review (Static Testing)

Method: manual review of FR-01 to FR-13 for ambiguity, gaps and inconsistency.

| # | Req | Finding | Type | Action |
|---|---|---|---|---|
| 1 | FR-09 | Fine counts only unreturned books. Not stated what happens to the fine when a book is returned late. | Gap | Test it; record a defect if the fine disappears |
| 2 | FR-08(b) | Limit 500 has no currency or unit. | Ambiguity | Clarify in the requirement |
| 3 | FR-08 | No rule that the book must be available. Same book can be issued to two members. | Gap | Add integration test; record the finding |
| 4 | FR-11 | "Due date passed" is not defined (is the due date itself overdue?). | Ambiguity | Add boundary test on days late (0, 1) |
| 5 | FR-10 | "Today's date" is unclear: date or date and time. Issue stores a date, return stores date and time. | Inconsistency | Check the stored type with a test |
| 6 | FR-02 | Behavior on duplicate ISBN-13 is not specified. | Ambiguity | Test the actual behavior |
| 7 | FR-13 | Not stated whether overdue loans count as active. | Ambiguity | Decide: yes, any unreturned loan is active |
| 8 | FR-12 | "Newest first" does not say by which date. | Ambiguity | Clarify: by issue date |