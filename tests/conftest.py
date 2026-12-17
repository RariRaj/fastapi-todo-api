import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import app.main as main_module
from app.database import get_db


@pytest.fixture
def client(tmp_path, monkeypatch):

    test_db_path = tmp_path / "test.db"

    test_engine = create_engine(
        f"sqlite:///{test_db_path.as_posix()}",
        connect_args={"check_same_thread": False}
    )

    TestingSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        autocommit=False
    )

    def override_get_db():
        db = TestingSessionLocal()

        try:
            yield db
        finally:
            db.close()

    monkeypatch.setattr(
        main_module,
        "engine",
        test_engine
    )

    monkeypatch.setitem(
        main_module.app.dependency_overrides,
        get_db,
        override_get_db
    )

    try:
        with TestClient(main_module.app) as test_client:
            yield test_client
    finally:
        test_engine.dispose()