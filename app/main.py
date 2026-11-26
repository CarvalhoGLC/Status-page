from fastapi import FastAPI
from app.routes import sites

app = FastAPI()
app.include_router(sites.router)
