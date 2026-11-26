from fastapi import FastAPI

from app.routes import health, sites

app = FastAPI(title="Status Page")
app.include_router(health.router)
app.include_router(sites.router)