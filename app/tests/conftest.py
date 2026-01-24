import pytest
import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.infrastructure.models import Base

DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
async def async_session() -> AsyncSession:
    engine = create_async_engine(DATABASE_URL, echo=False)
    async_session_local = async_sessionmaker(engine, expire_on_commit=False)

    # создаём все таблицы
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # возвращаем сам объект
    async with async_session_local() as session:
        yield session
