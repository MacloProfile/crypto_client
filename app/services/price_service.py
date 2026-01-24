import time
from app.infrastructure.clients.deribit_client import DeribitClient
from app.infrastructure.repositories.price import PriceRepository
from sqlalchemy.ext.asyncio import AsyncSession


class PriceUpdater:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.repo = PriceRepository(session)

    async def fetch_and_save(self, tickers: list[str] = ["btc_usd", "eth_usd"]):
        timestamp = int(time.time())
        async with DeribitClient() as client:
            for ticker in tickers:
                price = await client.get_index_price(ticker)
                await self.repo.add_price(ticker=ticker, price=price, timestamp=timestamp)

        await self.session.commit()
