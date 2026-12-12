import itertools
import random

from locust import HttpUser, between, task

_member_ids = itertools.count(1)
N_MEMBERS = 100
N_BOOKS = 200


class LibraryUser(HttpUser):
    wait_time = between(0.5, 1.5)

    def on_start(self):
        self.member_id = (next(_member_ids) - 1) % N_MEMBERS + 1

    @task(5)
    def search_book(self):
        title = "Perf Book %d" % random.randint(1, N_BOOKS)
        self.client.post("/books/search/", data={"query": title, "type": "title"},
                         name="search book")

    @task(3)
    def list_books(self):
        self.client.get("/books/", name="list books")

    @task(2)
    def borrow_and_return(self):
        book_id = random.randint(1, N_BOOKS)
        self.client.post("/transaction/add",
                         data={"member": self.member_id, "bookId": book_id},
                         name="borrow book")
        self.client.post("/transactions/return",
                         data={"member_id": self.member_id, "book_id": book_id},
                         name="return book")

    @task(1)
    def view_transactions(self):
        self.client.get("/transactions", name="list transactions")
