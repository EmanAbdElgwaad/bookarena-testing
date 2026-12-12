import pytest
from unittest.mock import patch

from app.model.Book import Book
from app.model.Member import Member


def _add_book(client, title="Python Basics", author="Guido", isbn13="9780000000001"):
    client.post("/books/add/", data={"title": title, "isbn": "i1", "isbn13": isbn13,
                "author": author, "publisher": "Pub", "language": "English",
                "rating": 5}, follow_redirects=True)


def _add_member(client, username="m1", first="Ali", last="Hassan"):
    client.post("/members/add/", data={"username": username, "first_name": first,
                "last_name": last, "email": "a@b.com", "location": "Alex"},
                follow_redirects=True)


# FR-01: search books (EP: title / author / empty / no match)
def test_search_title_case_insensitive_partial(client):
    _add_book(client)
    r = client.post("/books/search/", data={"query": "PYTH", "type": "title"})
    assert b"Python Basics" in r.data


def test_search_by_author(client):
    _add_book(client)
    r = client.post("/books/search/", data={"query": "guido", "type": "author"})
    assert b"Python Basics" in r.data


def test_search_no_match(client):
    _add_book(client)
    r = client.post("/books/search/", data={"query": "zzzz", "type": "title"})
    assert b"Python Basics" not in r.data


def test_search_empty_returns_all(client):
    _add_book(client)
    r = client.post("/books/search/", data={"query": "", "type": "title"})
    assert b"Python Basics" in r.data


# FR-02: duplicate ISBN-13 must be rejected gracefully (DEFECT-03)
@pytest.mark.xfail(strict=True, reason='DEFECT-03: duplicate ISBN-13 crashes add-book route')
def test_duplicate_isbn13_rejected_gracefully(client):
    _add_book(client, title="First")
    response = client.post("/books/add/", data={"title": "Second", "isbn": "i1",
                           "isbn13": "9780000000001", "author": "A",
                           "publisher": "P", "language": "English", "rating": 5},
                           follow_redirects=True)
    assert response.status_code == 200

# FR-03: delete book
def test_delete_book(client):
    _add_book(client)
    client.get("/books/delete/1", follow_redirects=True)
    assert Book.query.count() == 0


# FR-04: duplicate username rejected
def test_duplicate_username_rejected(client):
    _add_member(client)
    _add_member(client)
    assert Member.query.count() == 1


# FR-05: search members by first or last name
def test_member_search_by_first_name(client):
    _add_member(client)
    r = client.post("/members/search/", data={"query": "ali"})
    assert b"Ali" in r.data


def test_member_search_by_last_name(client):
    _add_member(client)
    r = client.post("/members/search/", data={"query": "hass"})
    assert b"Hassan" in r.data


# FR-05: delete member
def test_delete_member(client):
    _add_member(client)
    client.get("/members/delete/1", follow_redirects=True)
    assert Member.query.count() == 0


# Book details page with OpenLibrary mocked (out of scope: external service)
@patch("app.routes.book_routes.get_more_book_details", return_value={})
def test_book_details_with_mock(mock_details, client):
    _add_book(client)
    r = client.get("/books/1")
    assert r.status_code == 200



def test_edit_book_changes_title(client):
    _add_book(client)
    client.post("/books/edit/1", data={"title": "New Title", "isbn": "i1",
                "isbn13": "9780000000001", "author": "Guido", "language": "English",
                "publisher": "Pub", "rating": 4}, follow_redirects=True)
    assert Book.query.get(1).title == "New Title"


def test_edit_member_changes_first_name(client):
    _add_member(client)
    client.post("/members/edit/1", data={"first_name": "Zed", "last_name": "Hassan",
                "email": "a@b.com", "username": "m1", "location": "Alex"},
                follow_redirects=True)
    assert Member.query.get(1).first_name == "Zed"

