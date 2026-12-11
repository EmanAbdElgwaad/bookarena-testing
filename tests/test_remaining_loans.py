from datetime import date, timedelta

from app.model.Transaction import Transaction
from app.utils import remaining_loans


def _loan(returned=False):
    t = Transaction(
        member_id=1,
        book_id=1,
        issue_date=date.today(),
        due_date=date.today() + timedelta(days=7),
        return_date=None,
    )
    if returned:
        t.return_date = date.today()
    return t


def test_no_loans_leaves_five():
    assert remaining_loans([]) == 5


def test_three_active_loans_leave_two():
    assert remaining_loans([_loan(), _loan(), _loan()]) == 2


def test_five_active_loans_leave_zero():
    assert remaining_loans([_loan() for _ in range(5)]) == 0


def test_returned_loans_do_not_count():
    assert remaining_loans([_loan(returned=True), _loan()]) == 4
