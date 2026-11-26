from app.repositories.site_repository import SiteRepository
from app.services.site_service import SiteService

site_repository = SiteRepository()


def get_site_service() -> SiteService:
    return SiteService(site_repository)