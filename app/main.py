from fastapi import FastAPI
from app.api.routes import prices, health

app = FastAPI(
    title="Crypto Price Service",
    description="API для получения цен криптовалюты",
    version="1.0.0"
)

app.include_router(prices.router, prefix="/api/v1")
app.include_router(health.router, prefix="/api/v1")
