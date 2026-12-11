def _setup(client, books=6):
    client.post("/members/add/", data={"username": "m1", "first_name": "A",
                "last_name": "B", "email": "a@b.com", "location": "Alex"},
                follow_redirects=True)
    for i in range(1, books + 1):
        client.post("/books/add/", data={"title": f"Book {i}", "isbn": f"i{i}",
                    "isbn13": f"978000000{i:04d}", "author": "Auth",
                    "publisher": "Pub", "language": "English", "rating": 5},
                    follow_redirects=True)


def _borrow(client, book_id):
    client.post("/transaction/add", data={"member": 1, "bookId": book_id})


def _last_flash(client):
    with client.session_transaction() as s:
        flashes = s.get("_flashes", [])
    return flashes[-1][1] if flashes else ""


def test_ac01_first_borrow_four_left(client):
    _setup(client)
    _borrow(client, 1)
    assert "You can borrow 4 more book(s)" in _last_flash(client)


def test_ac02_fifth_borrow_zero_left(client):
    _setup(client)
    for i in range(1, 6):
        _borrow(client, i)
    assert "You can borrow 0 more book(s)" in _last_flash(client)


def test_ac03_return_frees_a_slot(client):
    _setup(client)
    for i in range(1, 4):
        _borrow(client, i)
    client.post("/transactions/return", data={"member_id": 1, "book_id": 1})
    _borrow(client, 4)
    assert "You can borrow 2 more book(s)" in _last_flash(client)
