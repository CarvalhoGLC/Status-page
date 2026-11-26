from http import HTTPStatus

from fastapi import APIRouter, HTTPException

from app.models.site import Url

router = APIRouter()

database = []

@router.get("/health", status_code=HTTPStatus.OK)
def get_health():
    return {"status": "ok"}

@router.post("/sites", status_code=HTTPStatus.CREATED, response_model=Url)
def add_url(url: str): 
    if url in database:
        raise(
             HTTPException(status_code=HTTPStatus.CONFLICT, detail="Url already exists!")
        )
    
    database.append(url)
    return {"url": url, "total": len(database)}

@router.get("/sites/status", status_code=HTTPStatus.OK)
def get_status():
    return {"message": "status ok"}
