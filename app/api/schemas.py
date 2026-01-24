from pydantic import BaseModel
from datetime import datetime


class PriceSchema(BaseModel):
    id: int
    ticker: str
    price: float
    timestamp: int
    created_at: datetime

    class Config:
        orm_mode = True
