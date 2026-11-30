import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.repositories.site_repository import SiteRepository
from app.routes.dependencies import get_site_service
from app.services.site_service import SiteService


@pytest.fixture
def client():
    repository = SiteRepository()  # fresh in-memory repository per test
    app.dependency_overrides[get_site_service] = lambda: SiteService(repository)
    yield TestClient(app)
    app.dependency_overrides.clear()