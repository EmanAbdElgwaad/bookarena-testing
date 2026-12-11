from datetime import date, timedelta

from app.model.Transaction import Transaction


def test_constructor_keeps_return_date():
    """DEFECT-02: Transaction.__init__ ignores the return_date argument
    (self.return_date = self.return_date)."""
    today = date.today()
    t = Transaction(
        member_id=1,
        book_id=1,
        issue_date=today - timedelta(days=7),
        due_date=today,
        return_date=today,
    )
    assert t.return_date == today
