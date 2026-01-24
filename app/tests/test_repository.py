import pytest
from app.infrastructure.repositories.price import PriceRepository


@pytest.mark.asyncio
async def test_add_and_get_price(async_session):
    repo = PriceRepository(async_session)
    await repo.add_price(ticker="BTC", price=1000.0, timestamp=1234567890)

    prices = await repo.get_all_by_ticker("BTC")
    assert len(prices) == 1
    assert prices[0].ticker == "BTC"
    assert prices[0].price == 1000.0


@pytest.mark.asyncio
async def test_get_latest_by_ticker(async_session):
    repo = PriceRepository(async_session)
    await repo.add_price(ticker="ETH", price=2000.0, timestamp=1234567891)
    await repo.add_price(ticker="ETH", price=2100.0, timestamp=1234567892)

    latest = await repo.get_latest_by_ticker("ETH")
    assert latest.price == 2100.0
    assert latest.ticker == "ETH"


@pytest.mark.asyncio
async def test_get_by_date_range(async_session):
    repo = PriceRepository(async_session)
    await repo.add_price(ticker="BTC", price=1000.0, timestamp=1000)
    await repo.add_price(ticker="BTC", price=1100.0, timestamp=2000)
    await repo.add_price(ticker="BTC", price=1200.0, timestamp=3000)

    prices = await repo.get_by_date_range("BTC", date_from=1500, date_to=2500)
    assert len(prices) == 1
    assert prices[0].price == 1100.0
