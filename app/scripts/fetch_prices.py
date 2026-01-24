import asyncio
from app.infrastructure.db import AsyncSessionLocal
from app.services.price_service import PriceUpdater


async def main():
    async with AsyncSessionLocal() as session:
        updater = PriceUpdater(session)
        await updater.fetch_and_save()

if __name__ == "__main__":
    asyncio.run(main())
