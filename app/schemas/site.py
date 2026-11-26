from pydantic import BaseModel


class SiteCreated(BaseModel):
    url: str
    total: int


class SiteStatus(BaseModel):
    url: str
    status: str
    status_code: int | None
    response_time_ms: int | None