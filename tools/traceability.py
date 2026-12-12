import os
import sys
import xml.etree.ElementTree as ET

LEVELS = {
    "test_fine.py": "component",
    "test_remaining_loans.py": "component",
    "test_whitebox_borrow.py": "component",
    "test_constructor.py": "component",
    "test_borrow_rules.py": "integration",
    "test_return.py": "integration",
    "test_loan_limit.py": "integration",
    "test_books_members.py": "integration",
    "test_smoke.py": "system",
    "test_transactions.py": "system",
    "test_system_workflows.py": "system",
    "test_acceptance_loans_left.py": "acceptance",
    "test_bdd_remaining.py": "acceptance",
}

REQS = {
    "FR-01": "Search books by title or author",
    "FR-02": "Add a book (ISBN-13 unique)",
    "FR-03": "Edit and delete a book",
    "FR-04": "Add a member (username unique)",
    "FR-05": "Edit, delete and search members",
    "FR-06": "Member page shows loans and total fine",
    "FR-07": "Issue creates a transaction (due in 7 days)",
    "FR-08": "Borrowing rule (3 conditions)",
    "FR-09": "Fine = days late x 1 on unreturned books",
    "FR-10": "Return a book",
    "FR-11": "Loan states: borrowed, overdue, returned",
    "FR-12": "Transactions page",
    "FR-13": "Maximum 5 active loans (new feature)",
}

# name: (requirements, technique, inputs, expected, defect)
CASES = {
    "test_fine_zero_when_due_today": ("FR-09", "BVA (days late = 0)", "1 loan due today, not returned", "Fine 0", ""),
    "test_fine_one_day_late": ("FR-09", "BVA (days late = 1)", "1 loan, 1 day overdue", "Fine 1", ""),
    "test_fine_two_days_late": ("FR-09", "BVA (days late = 2)", "1 loan, 2 days overdue", "Fine 2", ""),
    "test_no_fine_when_not_yet_due": ("FR-09", "EP (not yet due)", "1 loan due in 3 days", "Fine 0", ""),
    "test_fine_sums_over_several_books": ("FR-09", "EP (several loans)", "Loans 2 and 3 days overdue", "Fine 5", ""),
    "test_fine_empty_list": ("FR-09", "EP (no loans)", "Empty list", "Fine 0", ""),
    "test_fine_at_500_boundary": ("FR-09", "BVA (fine = 500)", "1 loan, 500 days overdue", "Fine 500", ""),
    "test_fine_at_501_boundary": ("FR-08, FR-09", "BVA (fine = 501)", "1 loan, 501 days overdue", "Fine 501", ""),
    "test_returned_book_has_no_fine": ("FR-09", "EP (returned loan)", "Late loan already returned", "Fine 0", ""),
    "test_no_loans_leaves_five": ("FR-13", "EP (no loans), TDD cycle 2", "No loans", "5 slots left", ""),
    "test_three_active_loans_leave_two": ("FR-13", "EP (some loans), TDD cycle 2", "3 active loans", "2 slots left", ""),
    "test_five_active_loans_leave_zero": ("FR-13", "BVA (5 loans), TDD cycle 2", "5 active loans", "0 slots left", ""),
    "test_returned_loans_do_not_count": ("FR-13", "EP (returned loans), TDD cycle 2", "1 returned and 1 active loan", "4 slots left", ""),
    "test_r1_all_conditions_ok": ("FR-08", "Decision table R1", "No duplicate, fine ok, fewer than 5 loans", "Allowed", ""),
    "test_r2_duplicate_only": ("FR-08", "Decision table R2", "Member already holds the book", "Rejected (already holding)", ""),
    "test_r3_fine_too_high_only": ("FR-08", "Decision table R3", "Fine 501", "Rejected (fine exceeds)", ""),
    "test_r4_loan_limit_only": ("FR-08, FR-13", "Decision table R4", "5 active loans", "Rejected (loan limit)", ""),
    "test_r5_duplicate_and_fine": ("FR-08", "Decision table R5", "Duplicate and fine 501", "Rejected (duplicate message first)", ""),
    "test_r6_duplicate_and_limit": ("FR-08", "Decision table R6", "Duplicate and 5 loans", "Rejected (duplicate message first)", ""),
    "test_r7_fine_and_limit": ("FR-08", "Decision table R7", "Fine 501 and 5 loans", "Rejected (limit message first)", ""),
    "test_r8_all_three_fail": ("FR-08", "Decision table R8", "Duplicate, fine 501 and 5 loans", "Rejected (duplicate message first)", ""),
    "test_returned_copy_of_same_book_is_allowed": ("FR-08", "Condition coverage", "Same book already returned", "Allowed", ""),
    "test_four_active_loans_still_allowed": ("FR-08, FR-13", "BVA (4 loans)", "4 active loans", "Allowed", ""),
    "test_fine_exactly_500_allowed": ("FR-08", "BVA (fine = 500)", "Fine exactly 500", "Allowed", ""),
    "test_constructor_keeps_return_date": ("FR-07", "Error guessing (code review)", "Transaction created with return_date = today", "return_date = today", "DEFECT-02"),
    "test_borrow_allowed": ("FR-07, FR-08", "Decision table R1", "Member and book exist, borrow", "1 transaction created", ""),
    "test_borrow_same_book_twice_rejected": ("FR-08", "Decision table R2", "Borrow the same book twice", "Only 1 transaction", ""),
    "test_borrow_allowed_at_fine_500": ("FR-08, FR-09", "BVA (fine = 500)", "Existing loan 500 days overdue, borrow another", "Allowed (2 transactions)", ""),
    "test_borrow_rejected_at_fine_501": ("FR-08, FR-09", "BVA (fine = 501)", "Existing loan 501 days overdue, borrow another", "Rejected (1 transaction)", ""),
    "test_same_book_two_members": ("FR-08", "Exploratory (requirements review 3)", "Two members borrow the same book", "Documents current behavior: both loans created", "DEFECT-06"),
    "test_return_sets_return_date": ("FR-10, FR-11", "State transition (borrowed to returned)", "Borrow then return", "return_date is set", ""),
    "test_return_twice_rejected": ("FR-10, FR-11", "State transition (invalid: returned to returned)", "Return the same book twice", "Second return ignored, date unchanged", ""),
    "test_return_without_loan_does_not_crash": ("FR-10", "EP (no active loan)", "Return a book never borrowed", "No crash", ""),
    "test_fine_shown_on_member_page_when_overdue": ("FR-06, FR-09, FR-11", "State transition (borrowed to overdue)", "Loan 3 days overdue, open member page", "Page loads", ""),
    "test_fifth_book_allowed": ("FR-13", "BVA (4 loans, borrow 5th)", "Borrow 5 books", "5 transactions", ""),
    "test_sixth_book_rejected": ("FR-13", "BVA (5 loans, borrow 6th)", "Borrow 6 books", "Only 5 transactions", ""),
    "test_search_title_case_insensitive_partial": ("FR-01", "EP (title, partial, case)", "Query PYTH, type title", "Python Basics listed", ""),
    "test_search_by_author": ("FR-01", "EP (author)", "Query guido, type author", "Python Basics listed", ""),
    "test_search_no_match": ("FR-01", "EP (no match)", "Query zzzz", "Book not listed", ""),
    "test_search_empty_returns_all": ("FR-01", "EP (empty query)", "Empty query", "All books listed", ""),
    "test_duplicate_isbn13_rejected_gracefully": ("FR-02", "EP (duplicate ISBN-13)", "Add a second book with the same ISBN-13", "Rejected with a message, page loads", "DEFECT-03"),
    "test_delete_book": ("FR-03", "Functional", "Delete book 1", "Book removed", ""),
    "test_edit_book_changes_title": ("FR-03", "Functional", "Edit the title of book 1", "Title updated", ""),
    "test_duplicate_username_rejected": ("FR-04", "EP (duplicate username)", "Add the same username twice", "Only 1 member", ""),
    "test_member_search_by_first_name": ("FR-05", "EP (first name)", "Query ali", "Member listed", ""),
    "test_member_search_by_last_name": ("FR-05", "EP (last name)", "Query hass", "Member listed", ""),
    "test_delete_member": ("FR-05", "Functional", "Delete member 1", "Member removed", ""),
    "test_edit_member_changes_first_name": ("FR-05", "Functional", "Edit the first name of member 1", "First name updated", ""),
    "test_book_details_with_mock": ("", "Mocking (external service)", "Open book details, OpenLibrary mocked", "Page loads", ""),
    "test_home_page_loads": ("", "Smoke", "GET /", "Page loads", ""),
    "test_books_page_loads_when_empty": ("FR-01", "EP (empty list)", "GET /books/ with no books", "Page loads", ""),
    "test_add_member_then_listed": ("FR-04", "Functional", "Add a member, list members", "Member visible", ""),
    "test_transactions_page_loads_with_unreturned_book": ("FR-11, FR-12", "State (borrowed)", "Borrow a book, open /transactions", "Page loads, Not returned shown", "DEFECT-01 (fixed)"),
    "test_s1_full_loan_lifecycle": ("FR-01, FR-06, FR-07, FR-10, FR-11, FR-12", "Scenario", "Add member and book, search, borrow, view pages, return", "Every step succeeds", ""),
    "test_s2_overdue_fine_blocks_borrowing_until_book_returned": ("FR-08, FR-09, FR-10", "Scenario and BVA", "Loan 501 days overdue blocks a new loan, return unblocks", "Blocked, then allowed", ""),
    "test_s3_loan_limit_and_release": ("FR-10, FR-13", "Scenario", "Borrow 6, return 1, borrow again", "Limit enforced, slot freed by return", ""),
    "test_s4_loan_limit_is_per_member": ("FR-13", "Scenario", "Member 1 at the limit, member 2 borrows", "Member 2 can borrow", ""),
    "test_s5_search_then_borrow_the_found_book": ("FR-01, FR-07", "Scenario", "Search by author then borrow the found book", "Loan is on the right book", ""),
    "test_ac01_first_borrow_four_left": ("FR-13", "ATDD AC-01", "First borrow", "Message says 4 more", ""),
    "test_ac02_fifth_borrow_zero_left": ("FR-13", "ATDD AC-02", "Fifth borrow", "Message says 0 more", ""),
    "test_ac03_return_frees_a_slot": ("FR-13", "ATDD AC-03", "Borrow 3, return 1, borrow again", "Message says 2 more", ""),
    "test_first_borrow_shows_four_loans_left": ("FR-13", "BDD scenario 1", "Given a member and 6 books, when borrowing 1 book", "Message says 4 more", ""),
    "test_fifth_borrow_shows_no_loans_left": ("FR-13", "BDD scenario 2", "Given a member and 6 books, when borrowing 5 books", "Message says 0 more", ""),
    "test_returning_a_book_frees_a_slot": ("FR-13", "BDD scenario 3", "5 borrowed, return book 1, borrow book 6", "Message says 0 more", ""),
}


def load_results(path):
    results = {}
    module_of = {}
    for tc in ET.parse(path).iter("testcase"):
        module = tc.get("classname").split(".")[-1] + ".py"
        name = tc.get("name")
        failed = tc.find("failure") is not None or tc.find("error") is not None
        results[name] = "FAILED" if failed else "PASSED"
        module_of[name] = module
    return results, module_of


def main(junit_path, out_dir):
    results, module_of = load_results(junit_path)
    ids = {}
    lines = []
    counts = {}
    for n, name in enumerate(CASES, start=1):
        ids[name] = "TC-%02d" % n

    for name, (reqs, tech, inputs, expected, defect) in CASES.items():
        status = results.get(name, "NOT RUN")
        level = LEVELS.get(module_of.get(name, ""), "")
        counts.setdefault(level, [0, 0])
        counts[level][0 if status == "PASSED" else 1] += 1
        actual = "As expected" if status == "PASSED" else "Does not match expected"
        if status == "PASSED" and name == "test_same_book_two_members":
            actual = "Both loans created (documented behavior)"
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            ids[name], level, reqs or "N/A", tech, inputs, expected, actual, status, defect or "-"))

    head = ["# Test Cases and Results", "",
            "Generated by tools/traceability.py from the real pytest run (docs/results.xml).", "",
            "| Level | Passed | Failed |", "|---|---|---|"]
    for level, (p, f) in counts.items():
        head.append("| %s | %d | %d |" % (level, p, f))
    head += ["", "| ID | Level | Requirement | Technique | Inputs | Expected | Actual | Status | Defect |",
             "|---|---|---|---|---|---|---|---|---|"]
    with open(os.path.join(out_dir, "test_cases.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(head + lines) + "\n")

    matrix = ["# Traceability Matrix", "",
              "| Requirement | Description | Test cases | Tests | Result | Defects |",
              "|---|---|---|---|---|---|"]
    uncovered = []
    for fr, desc in REQS.items():
        names = [n for n, c in CASES.items() if fr in [r.strip() for r in c[0].split(",")]]
        if not names:
            uncovered.append(fr)
        failed = [n for n in names if results.get(n) != "PASSED"]
        defects = sorted({CASES[n][4] for n in names if CASES[n][4]})
        result = "%d/%d passed" % (len(names) - len(failed), len(names)) if names else "NO TESTS"
        matrix.append("| %s | %s | %s | %d | %s | %s |" % (
            fr, desc, ", ".join(ids[n] for n in names), len(names), result, ", ".join(defects) or "-"))
    matrix += ["", "Requirements without tests: %s" % (", ".join(uncovered) or "none")]
    with open(os.path.join(out_dir, "traceability_matrix.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(matrix) + "\n")

    unmapped = sorted(set(results) - set(CASES))
    missing = sorted(set(CASES) - set(results))
    print("Tests in run: %d, mapped: %d" % (len(results), len(CASES)))
    print("Run but not mapped: %s" % (unmapped or "none"))
    print("Mapped but not run: %s" % (missing or "none"))
    print("Requirements without tests: %s" % (uncovered or "none"))
    print("Per level (passed, failed): %s" % counts)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
