from typing import Sequence

from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.models import Price


class PriceRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add_price(
        self,
        ticker: str,
        price: float,
        timestamp: int,
    ) -> Price:
        entity = Price(
            ticker=ticker,
            price=price,
            timestamp=timestamp,
        )
        self.session.add(entity)
        await self.session.commit()
        await self.session.refresh(entity)
        return entity

    async def get_all_by_ticker(self, ticker: str) -> Sequence[Price]:
        stmt = select(Price).where(Price.ticker == ticker)
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def get_latest_by_ticker(self, ticker: str) -> Price | None:
        stmt = (
            select(Price)
            .where(Price.ticker == ticker)
            .order_by(desc(Price.timestamp))
            .limit(1)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_by_date_range(
        self,
        ticker: str,
        date_from: int,
        date_to: int,
    ) -> Sequence[Price]:
        stmt = (
            select(Price)
            .where(
                Price.ticker == ticker,
                Price.timestamp >= date_from,
                Price.timestamp <= date_to,
            )
            .order_by(Price.timestamp)
        )
        result = await self.session.execute(stmt)
        return result.scalars().all()
