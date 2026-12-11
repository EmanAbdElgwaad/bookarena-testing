def _add_member(client, username="eman1"):
    client.post(
        "/members/add/",
        data={
            "username": username,
            "first_name": "Eman",
            "last_name": "Test",
            "email": "eman@test.com",
            "location": "Alexandria",
        },
        follow_redirects=True,
    )


def _add_book(client, title="Test Book", isbn13="9780000000001"):
    client.post(
        "/books/add/",
        data={
            "title": title,
            "isbn": "1234567890",
            "isbn13": isbn13,
            "author": "Some Author",
            "publisher": "Some Publisher",
            "language": "English",
            "rating": 5,
        },
        follow_redirects=True,
    )


def test_transactions_page_loads_with_unreturned_book(client):
    """DEFECT-01: /transactions crashes (500) when a book is borrowed
    and not yet returned, because return_date is None."""
    _add_member(client)
    _add_book(client)

    # borrow book id=1 for member id=1
    client.post("/transaction/add", data={"member": 1, "bookId": 1})

    response = client.get("/transactions")

    assert response.status_code == 200