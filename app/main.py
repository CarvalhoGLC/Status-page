from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import Base, engine
from app.models import site as site_model
from app.routes import health, sites


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="Status Page", lifespan=lifespan)
app.include_router(health.router)
app.include_router(sites.router)