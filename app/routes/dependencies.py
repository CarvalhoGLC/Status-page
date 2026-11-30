from collections.abc import Iterator

from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.repositories.postgres_site_repository import PostgresSiteRepository
from app.services.site_service import SiteService


def get_session() -> Iterator[Session]:
    with SessionLocal() as session:
        yield session


def get_site_service(session: Session = Depends(get_session)) -> SiteService:
    return SiteService(PostgresSiteRepository(session))