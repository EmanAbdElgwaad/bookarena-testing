from pytest_bdd import scenarios, given, when, then, parsers

scenarios("features/remaining_loans.feature")


def _last_flash(client):
    with client.session_transaction() as s:
        flashes = s.get("_flashes", [])
    return flashes[-1][1] if flashes else ""


@given("a registered member")
def registered_member(client):
    client.post("/members/add/", data={"username": "m1", "first_name": "A",
                "last_name": "B", "email": "a@b.com", "location": "Alex"},
                follow_redirects=True)


@given(parsers.parse("the library has {n:d} books"))
def library_has_books(client, n):
    for i in range(1, n + 1):
        client.post("/books/add/", data={"title": f"Book {i}", "isbn": f"i{i}",
                    "isbn13": f"978000000{i:04d}", "author": "Auth",
                    "publisher": "Pub", "language": "English", "rating": 5},
                    follow_redirects=True)


@given(parsers.parse("the member has borrowed {n:d} books"))
def member_has_borrowed(client, n):
    for i in range(1, n + 1):
        client.post("/transaction/add", data={"member": 1, "bookId": i})


@when(parsers.parse("the member borrows {n:d} books"))
def member_borrows_n(client, n):
    for i in range(1, n + 1):
        client.post("/transaction/add", data={"member": 1, "bookId": i})


@when(parsers.parse("the member borrows book {book:d}"))
def member_borrows_book(client, book):
    client.post("/transaction/add", data={"member": 1, "bookId": book})


@when(parsers.parse("the member returns book {book:d}"))
def member_returns_book(client, book):
    client.post("/transactions/return", data={"member_id": 1, "book_id": book})


@then(parsers.parse("the confirmation says the member can borrow {left:d} more books"))
def confirmation_says(client, left):
    assert f"You can borrow {left} more book(s)" in _last_flash(client)
