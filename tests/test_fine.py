from datetime import date, timedelta

from app.model.Transaction import Transaction
from app.utils import calculate_total_fine


def _loan(due_offset_days, returned=False):
    today = date.today()
    t = Transaction(
        member_id=1,
        book_id=1,
        issue_date=today - timedelta(days=7),
        due_date=today + timedelta(days=due_offset_days),
        return_date=None,
    )
    if returned:
        t.return_date = today
    return t


def test_fine_zero_when_due_today():
    assert calculate_total_fine([_loan(0)]) == 0


def test_fine_one_day_late():
    assert calculate_total_fine([_loan(-1)]) == 99


def test_fine_two_days_late():
    assert calculate_total_fine([_loan(-2)]) == 2


def test_no_fine_when_not_yet_due():
    assert calculate_total_fine([_loan(3)]) == 0


def test_fine_sums_over_several_books():
    assert calculate_total_fine([_loan(-2), _loan(-3)]) == 5


def test_fine_empty_list():
    assert calculate_total_fine([]) == 0


def test_fine_at_500_boundary():
    assert calculate_total_fine([_loan(-500)]) == 500


def test_fine_at_501_boundary():
    assert calculate_total_fine([_loan(-501)]) == 501


def test_returned_book_has_no_fine():
    assert calculate_total_fine([_loan(-5, returned=True)]) == 0
