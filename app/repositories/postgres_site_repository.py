from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.site import Site


class PostgresSiteRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def exists(self, url: str) -> bool:
        query = select(Site.id).where(Site.url == url)
        return self.session.execute(query).first() is not None

    def add(self, url: str) -> None:
        self.session.add(Site(url=url))
        self.session.commit()

    def list_all(self) -> list[str]:
        query = select(Site.url).order_by(Site.id)
        return list(self.session.scalars(query))

    def count(self) -> int:
        query = select(func.count()).select_from(Site)
        return self.session.scalar(query) or 0