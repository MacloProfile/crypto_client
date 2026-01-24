from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.repositories.price import PriceRepository
from app.api.dependencies import get_session
from app.api.schemas import PriceSchema

router = APIRouter(prefix="/prices", tags=["prices"])


@router.get("/all", response_model=List[PriceSchema])
async def get_all_prices(ticker: str = Query(...), session: AsyncSession = Depends(get_session)):
    repo = PriceRepository(session)
    prices = await repo.get_all_by_ticker(ticker)
    if not prices:
        raise HTTPException(status_code=404, detail="No prices found")
    return prices


@router.get("/latest", response_model=PriceSchema)
async def get_latest_price(ticker: str = Query(...), session: AsyncSession = Depends(get_session)):
    repo = PriceRepository(session)
    price = await repo.get_latest_by_ticker(ticker)
    if not price:
        raise HTTPException(status_code=404, detail="No prices found")
    return price


@router.get("/filter", response_model=List[PriceSchema])
async def get_prices_by_date(
        ticker: str = Query(...),
        from_ts: int = Query(..., alias="from"),
        to_ts: int = Query(..., alias="to"),
        session: AsyncSession = Depends(get_session)
):
    repo = PriceRepository(session)
    prices = await repo.get_by_date_range(ticker, from_ts, to_ts)
    if not prices:
        raise HTTPException(status_code=404, detail="No prices found")
    return prices
