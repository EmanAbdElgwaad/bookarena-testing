from app.model.Transaction import Transaction


def _add_member(client):
    client.post("/members/add/", data={"username": "m1", "first_name": "A",
                "last_name": "B", "email": "a@b.com", "location": "Alex"},
                follow_redirects=True)


def _add_book(client, n):
    client.post("/books/add/", data={"title": f"Book {n}", "isbn": f"i{n}",
                "isbn13": f"978000000{n:04d}", "author": "Auth",
                "publisher": "Pub", "language": "English", "rating": 5},
                follow_redirects=True)


def _borrow(client, book_id):
    client.post("/transaction/add", data={"member": 1, "bookId": book_id})


def test_fifth_book_allowed(client):
    """FR-13 BVA: 4 active loans, the 5th is allowed."""
    _add_member(client)
    for n in range(1, 6):
        _add_book(client, n)
    for n in range(1, 6):
        _borrow(client, n)
    assert Transaction.query.filter_by(member_id=1).count() == 5


def test_sixth_book_rejected(client):
    """FR-13 BVA: 5 active loans, the 6th is rejected."""
    _add_member(client)
    for n in range(1, 7):
        _add_book(client, n)
    for n in range(1, 7):
        _borrow(client, n)
    assert Transaction.query.filter_by(member_id=1).count() == 5
