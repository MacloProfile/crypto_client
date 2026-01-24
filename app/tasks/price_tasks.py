from celery.schedules import crontab
from app.infrastructure.celery_app import celery_app
from app.infrastructure.db import AsyncSessionLocal
from app.services.price_service import PriceUpdater
import asyncio


@celery_app.task(name="app.tasks.price_tasks.fetch_prices_task")
def fetch_prices_task():
    """
    Celery task для периодического получения цен.
    Создает отдельный asyncio loop для каждого вызова.
    """
    async def main():
        async with AsyncSessionLocal() as session:
            updater = PriceUpdater(session)
            await updater.fetch_and_save()

    try:
        loop = asyncio.get_event_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

    loop.run_until_complete(main())


celery_app.conf.beat_schedule = {
    "fetch-prices-every-60-seconds": {
        "task": "app.tasks.price_tasks.fetch_prices_task",
        "schedule": 60.0,
    },
}
celery_app.conf.timezone = 'UTC'
