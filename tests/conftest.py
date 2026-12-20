import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import models  # noqa: F401
from app.database import Base, get_db
from app.main import app
from app.seed import seed

engine = create_engine('sqlite://', connect_args={'check_same_thread': False}, poolclass=StaticPool)
TestingSession = sessionmaker(bind=engine, autoflush=False)


@pytest.fixture()
def db():
    """FIX v2.0: override get_db ngay trong db fixture để MỌI TestClient đều dùng SQLite RAM."""
    Base.metadata.create_all(engine)
    session = TestingSession()
    seed(session)

    def override_get_db():
        yield session

    app.dependency_overrides[get_db] = override_get_db
    yield session
    app.dependency_overrides.clear()
    session.close()
    Base.metadata.drop_all(engine)


@pytest.fixture()
def client(db):
    return TestClient(app, follow_redirects=False)


@pytest.fixture()
def customer(client):
    login(client)
    return client


@pytest.fixture()
def staff(db):
    c = TestClient(app, follow_redirects=False)
    login(c, 'staff@bangtea.vn', 'staff123')
    return c


def login(client, email='khach@bangtea.vn', password='123456'):
    r = client.post('/login', data={'email': email, 'password': password})
    assert r.status_code == 303
