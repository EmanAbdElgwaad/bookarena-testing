from datetime import date, timedelta

from app.model.Transaction import Transaction
from app.utils import check_borrow_eligibility

BOOK = 1


def _t(book_id, due_offset=7, returned=False):
    """In-memory loan; due_offset < 0 means already overdue."""
    today = date.today()
    t = Transaction(
        member_id=1,
        book_id=book_id,
        issue_date=today - timedelta(days=14),
        due_date=today + timedelta(days=due_offset),
        return_date=None,
    )
    if returned:
        t.return_date = today
    return t


# Decision table FR-08: C1 no duplicate, C2 fine <= 500, C3 active loans < 5
def test_r1_all_conditions_ok():
    ok, msg = check_borrow_eligibility([_t(2)], BOOK)
    assert ok is True and msg == ""


def test_r2_duplicate_only():
    ok, msg = check_borrow_eligibility([_t(BOOK)], BOOK)
    assert ok is False and "already holding" in msg


def test_r3_fine_too_high_only():
    ok, msg = check_borrow_eligibility([_t(2, due_offset=-501)], BOOK)
    assert ok is False and "Fine exceeds" in msg


def test_r4_loan_limit_only():
    loans = [_t(b) for b in range(2, 7)]
    ok, msg = check_borrow_eligibility(loans, BOOK)
    assert ok is False and "Loan limit" in msg


def test_r5_duplicate_and_fine():
    ok, msg = check_borrow_eligibility([_t(BOOK, due_offset=-501)], BOOK)
    assert ok is False and "already holding" in msg


def test_r6_duplicate_and_limit():
    loans = [_t(BOOK)] + [_t(b) for b in range(2, 6)]
    ok, msg = check_borrow_eligibility(loans, BOOK)
    assert ok is False and "already holding" in msg


def test_r7_fine_and_limit():
    loans = [_t(2, due_offset=-501)] + [_t(b) for b in range(3, 7)]
    ok, msg = check_borrow_eligibility(loans, BOOK)
    assert ok is False and "Loan limit" in msg


def test_r8_all_three_fail():
    loans = [_t(BOOK, due_offset=-501)] + [_t(b) for b in range(2, 6)]
    ok, msg = check_borrow_eligibility(loans, BOOK)
    assert ok is False and "already holding" in msg


# Compound condition: same book but already returned must be allowed
def test_returned_copy_of_same_book_is_allowed():
    ok, _ = check_borrow_eligibility([_t(BOOK, returned=True)], BOOK)
    assert ok is True


# BVA at function level
def test_four_active_loans_still_allowed():
    loans = [_t(b) for b in range(2, 6)]
    ok, _ = check_borrow_eligibility(loans, BOOK)
    assert ok is True


def test_fine_exactly_500_allowed():
    ok, _ = check_borrow_eligibility([_t(2, due_offset=-500)], BOOK)
    assert ok is True
