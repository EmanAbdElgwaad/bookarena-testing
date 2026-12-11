import os

# Must be set BEFORE importing the app, so tests never touch the real database
os.environ["DATABASE_URL"] = "sqlite:///test_project.db"

import pytest
from app import app, db


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.app_context():
        # Safety check: never wipe the real database
        assert "test_project" in str(db.engine.url)
        db.drop_all()
        db.create_all()
        yield app.test_client()
        db.session.remove()
        db.drop_all()

_LEVELS = {
    "test_fine.py": "component",
    "test_remaining_loans.py": "component",
    "test_whitebox_borrow.py": "component",
    "test_constructor.py": "component",
    "test_borrow_rules.py": "integration",
    "test_return.py": "integration",
    "test_loan_limit.py": "integration",
    "test_books_members.py": "integration",
    "test_smoke.py": "system",
    "test_transactions.py": "system",
    "test_system_workflows.py": "system",
    "test_acceptance_loans_left.py": "acceptance",
    "test_bdd_remaining.py": "acceptance",
}


def pytest_collection_modifyitems(items):
    for item in items:
        level = _LEVELS.get(item.path.name)
        if level:
            item.add_marker(getattr(pytest.mark, level))
