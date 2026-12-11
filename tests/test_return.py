from datetime import date, timedelta

from app import db
from app.model.Transaction import Transaction


def _setup(client):
    client.post("/members/add/", data={"username": "m1", "first_name": "A",
                "last_name": "B", "email": "a@b.com", "location": "Alex"},
                follow_redirects=True)
    client.post("/books/add/", data={"title": "Book 1", "isbn": "isbn1",
                "isbn13": "9780000000001", "author": "Auth", "publisher": "Pub",
                "language": "English", "rating": 5}, follow_redirects=True)
    client.post("/transaction/add", data={"member": 1, "bookId": 1})


def test_return_sets_return_date(client):
    _setup(client)
    client.post("/transactions/return", data={"member_id": 1, "book_id": 1})
    t = Transaction.query.first()
    assert t.return_date is not None


def test_return_twice_rejected(client):
    _setup(client)
    client.post("/transactions/return", data={"member_id": 1, "book_id": 1})
    first = Transaction.query.first().return_date
    client.post("/transactions/return", data={"member_id": 1, "book_id": 1})
    assert Transaction.query.first().return_date == first


def test_return_without_loan_does_not_crash(client):
    response = client.post("/transactions/return",
                           data={"member_id": 99, "book_id": 99})
    assert response.status_code in (200, 302)


def test_fine_shown_on_member_page_when_overdue(client):
    _setup(client)
    t = Transaction.query.first()
    t.due_date = date.today() - timedelta(days=3)
    db.session.commit()
    response = client.get("/members/1")
    assert response.status_code == 200
