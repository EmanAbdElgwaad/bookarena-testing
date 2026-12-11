from datetime import date, timedelta

from app import db
from app.model.Book import Book
from app.model.Transaction import Transaction


def _member(client, username):
    client.post("/members/add/", data={"username": username, "first_name": "A",
                "last_name": "B", "email": "a@b.com", "location": "Alex"},
                follow_redirects=True)


def _book(client, n, title=None, author="Auth"):
    client.post("/books/add/", data={"title": title or f"Book {n}", "isbn": f"i{n}",
                "isbn13": f"978000000{n:04d}", "author": author,
                "publisher": "Pub", "language": "English", "rating": 5},
                follow_redirects=True)


def _borrow(client, member_id, book_id):
    client.post("/transaction/add", data={"member": member_id, "bookId": book_id})


def _return(client, member_id, book_id):
    client.post("/transactions/return",
                data={"member_id": member_id, "book_id": book_id})


def _active(member_id):
    return Transaction.query.filter_by(member_id=member_id, return_date=None).count()


def _make_overdue(member_id, book_id, days):
    t = Transaction.query.filter_by(member_id=member_id, book_id=book_id,
                                    return_date=None).first()
    t.due_date = date.today() - timedelta(days=days)
    db.session.commit()


def test_s1_full_loan_lifecycle(client):
    """Add member and book, search, borrow, view pages, return."""
    _member(client, "m1")
    _book(client, 1, title="Clean Code")
    found = client.post("/books/search/", data={"query": "clean", "type": "title"})
    assert b"Clean Code" in found.data
    _borrow(client, 1, 1)
    assert _active(1) == 1
    on_loan = client.get("/transactions")
    assert on_loan.status_code == 200 and b"Not returned" in on_loan.data
    assert client.get("/members/1").status_code == 200
    _return(client, 1, 1)
    assert _active(1) == 0
    assert client.get("/transactions").status_code == 200


def test_s2_overdue_fine_blocks_borrowing_until_book_returned(client):
    _member(client, "m1")
    for n in (1, 2, 3):
        _book(client, n)
    _borrow(client, 1, 1)
    _make_overdue(1, 1, 501)
    _borrow(client, 1, 2)
    assert _active(1) == 1
    assert client.get("/members/1").status_code == 200
    _return(client, 1, 1)
    _borrow(client, 1, 3)
    assert _active(1) == 1
    assert Transaction.query.filter_by(member_id=1).count() == 2


def test_s3_loan_limit_and_release(client):
    _member(client, "m1")
    for n in range(1, 7):
        _book(client, n)
    for n in range(1, 7):
        _borrow(client, 1, n)
    assert _active(1) == 5
    _return(client, 1, 1)
    assert _active(1) == 4
    _borrow(client, 1, 6)
    assert _active(1) == 5


def test_s4_loan_limit_is_per_member(client):
    _member(client, "m1")
    _member(client, "m2")
    for n in range(1, 7):
        _book(client, n)
    for n in range(1, 6):
        _borrow(client, 1, n)
    _borrow(client, 1, 6)
    assert _active(1) == 5
    _borrow(client, 2, 6)
    assert _active(2) == 1


def test_s5_search_then_borrow_the_found_book(client):
    _member(client, "m1")
    _book(client, 1, title="Python Basics", author="Guido")
    _book(client, 2, title="Java Basics", author="Gosling")
    _book(client, 3, title="Rust Guide", author="Klabnik")
    found = client.post("/books/search/", data={"query": "gosling", "type": "author"})
    assert b"Java Basics" in found.data and b"Python Basics" not in found.data
    java_id = Book.query.filter_by(title="Java Basics").first().id
    _borrow(client, 1, java_id)
    t = Transaction.query.filter_by(member_id=1).first()
    assert t.book_id == java_id
