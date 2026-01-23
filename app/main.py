from fastapi import FastAPI
from app.api.routes import router
from app.core.config import settings
from app.infrastructure.db import init_models

app = FastAPI(title=settings.APP_NAME)

app.include_router(router)


@app.on_event("startup")
async def on_startup():
    await init_models()
