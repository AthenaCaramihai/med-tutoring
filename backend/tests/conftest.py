import pytest
from app.config import Settings, get_settings
from app.main import app
from fastapi.testclient import TestClient


@pytest.fixture
def client():
    app.dependency_overrides[get_settings] = lambda: Settings(
        contact_phone="40712345678", contact_message="Salut"
    )
    yield TestClient(app)
    app.dependency_overrides.clear()
