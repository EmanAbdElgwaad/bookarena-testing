from datetime import date, timedelta

from app import db
from app.model.Transaction import Transaction


def _add_member(client, username="m1"):
    client.post(
        "/members/add/",
        data={"username": username, "first_name": "A", "last_name": "B",
              "email": "a@b.com", "location": "Alex"},
        follow_redirects=True,
    )


def _add_book(client, n):
    client.post(
        "/books/add/",
        data={"title": f"Book {n}", "isbn": f"isbn{n}", "isbn13": f"978000000{n:04d}",
              "author": "Auth", "publisher": "Pub", "language": "English", "rating": 5},
        follow_redirects=True,
    )


def _borrow(client, member_id, book_id):
    return client.post("/transaction/add",
                       data={"member": member_id, "bookId": book_id})


def _count(member_id):
    return Transaction.query.filter_by(member_id=member_id).count()


def _make_overdue(member_id, book_id, days_late):
    t = Transaction.query.filter_by(member_id=member_id, book_id=book_id).first()
    t.due_date = date.today() - timedelta(days=days_late)
    db.session.commit()


# R1: all conditions OK -> allowed
def test_borrow_allowed(client):
    _add_member(client)
    _add_book(client, 1)
    _borrow(client, 1, 1)
    assert _count(1) == 1


# R2: duplicate loan of same book -> rejected
def test_borrow_same_book_twice_rejected(client):
    _add_member(client)
    _add_book(client, 1)
    _borrow(client, 1, 1)
    _borrow(client, 1, 1)
    assert _count(1) == 1


# R3 / BVA: fine 500 allowed, 501 rejected
def test_borrow_allowed_at_fine_500(client):
    _add_member(client)
    _add_book(client, 1)
    _add_book(client, 2)
    _borrow(client, 1, 1)
    _make_overdue(1, 1, 500)
    _borrow(client, 1, 2)
    assert _count(1) == 2


def test_borrow_rejected_at_fine_501(client):
    _add_member(client)
    _add_book(client, 1)
    _add_book(client, 2)
    _borrow(client, 1, 1)
    _make_overdue(1, 1, 501)
    _borrow(client, 1, 2)
    assert _count(1) == 1


# Two different members can borrow the same book (review finding #3)
def test_same_book_two_members(client):
    _add_member(client, "m1")
    _add_member(client, "m2")
    _add_book(client, 1)
    _borrow(client, 1, 1)
    _borrow(client, 2, 1)
    assert _count(1) == 1 and _count(2) == 1
