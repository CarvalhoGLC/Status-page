from time import perf_counter

import httpx

from app.repositories.site_repository import SiteRepository
from app.schemas.site import SiteCreated, SiteStatus


class SiteAlreadyExistsError(Exception):
    pass


class SiteService:
    def __init__(self, repository: SiteRepository) -> None:
        self.repository = repository

    def register(self, url: str) -> SiteCreated:
        if self.repository.exists(url):
            raise SiteAlreadyExistsError(url)

        self.repository.add(url)
        return SiteCreated(url=url, total=self.repository.count())

    def check_all(self) -> list[SiteStatus]:
        return [self._check(url) for url in self.repository.list_all()]

    def _check(self, url: str) -> SiteStatus:
        start = perf_counter()
        try:
            response = httpx.get(url, timeout=5.0, follow_redirects=True)
        except httpx.RequestError:
            return SiteStatus(
                url=url, status="down", status_code=None, response_time_ms=None
            )

        elapsed_ms = round((perf_counter() - start) * 1000)
        return SiteStatus(
            url=url,
            status="up" if response.status_code < 400 else "down",
            status_code=response.status_code,
            response_time_ms=elapsed_ms,
        )