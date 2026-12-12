import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ["DATABASE_URL"] = "sqlite:///perf_project.db"

from app import app, db
from app.model.Book import Book
from app.model.Member import Member

with app.app_context():
    assert "perf_project" in str(db.engine.url)
    db.drop_all()
    db.create_all()
    for i in range(1, 201):
        db.session.add(Book(title="Perf Book %d" % i, isbn="p%d" % i,
                            isbn13="979%010d" % i, author="Author %d" % (i % 20),
                            rating=4, publisher="Pub"))
    for i in range(1, 101):
        db.session.add(Member(username="perf%d" % i, first_name="Perf",
                              last_name="User%d" % i, email="p%d@test.com" % i,
                              location="Alex"))
    db.session.commit()
    print("seeded", Book.query.count(), "books and", Member.query.count(), "members")
