import pytest
from httpx import AsyncClient
from unittest.mock import AsyncMock, patch
from app.main import app


@pytest.mark.asyncio
async def test_prices_all_endpoint():
    mock_prices = [
        {"id": 1, "ticker": "BTC", "price": 1000.0, "timestamp": 1234567890, "created_at": "2026-01-23T00:00:00"}
    ]

    async def mock_get_all_by_ticker(self, ticker):
        return mock_prices

    with patch("app.infrastructure.repositories.price.PriceRepository.get_all_by_ticker", new=mock_get_all_by_ticker):
        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.get("/api/v1/prices/all?ticker=BTC")
            assert response.status_code == 200
            assert response.json() == mock_prices


@pytest.mark.asyncio
async def test_prices_latest_endpoint():
    mock_price = {"id": 1, "ticker": "ETH", "price": 2000.0, "timestamp": 1234567891,
                  "created_at": "2026-01-23T00:00:00"}

    async def mock_get_latest_by_ticker(self, ticker):
        return mock_price

    with patch("app.infrastructure.repositories.price.PriceRepository.get_latest_by_ticker",
               new=mock_get_latest_by_ticker):
        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.get("/api/v1/prices/latest?ticker=ETH")
            assert response.status_code == 200
            assert response.json() == mock_price


@pytest.mark.asyncio
async def test_prices_filter_endpoint():
    mock_prices = [
        {"id": 1, "ticker": "BTC", "price": 1000.0, "timestamp": 1234567890, "created_at": "2026-01-23T00:00:00"},
        {"id": 2, "ticker": "BTC", "price": 1100.0, "timestamp": 1234567900, "created_at": "2026-01-23T00:01:40"}
    ]

    async def mock_get_by_date_range(self, ticker, from_ts, to_ts):
        return mock_prices

    with patch("app.infrastructure.repositories.price.PriceRepository.get_by_date_range", new=mock_get_by_date_range):
        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.get("/api/v1/prices/filter?ticker=BTC&from=1234567880&to=1234567920")
            assert response.status_code == 200
            assert response.json() == mock_prices
