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