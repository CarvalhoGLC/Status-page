from http import HTTPStatus

from fastapi import APIRouter, Depends, HTTPException

from app.routes.dependencies import get_site_service
from app.schemas.site import SiteCreated, SiteStatus
from app.services.site_service import SiteAlreadyExistsError, SiteService

router = APIRouter(prefix="/sites", tags=["sites"])


@router.post("", status_code=HTTPStatus.CREATED, response_model=SiteCreated)
def add_site(url: str, service: SiteService = Depends(get_site_service)):
    try:
        return service.register(url)
    except SiteAlreadyExistsError:
        raise HTTPException(
            status_code=HTTPStatus.CONFLICT,
            detail="Url already exists!",
        )


@router.get("/status", response_model=list[SiteStatus])
def get_status(service: SiteService = Depends(get_site_service)):
    return service.check_all()