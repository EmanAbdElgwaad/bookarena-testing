def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200


def test_books_page_loads_when_empty(client):
    response = client.get("/books/")
    assert response.status_code == 200


def test_add_member_then_listed(client):
    response = client.post(
        "/members/add/",
        data={
            "username": "eman1",
            "first_name": "Eman",
            "last_name": "Test",
            "email": "eman@test.com",
            "location": "Alexandria",
        },
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Eman" in response.data