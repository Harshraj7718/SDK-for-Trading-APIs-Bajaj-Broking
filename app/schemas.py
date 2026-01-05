from pydantic import BaseModel
from typing import Optional

class OrderCreate(BaseModel):
    symbol: str
    side: str
    order_type: str
    quantity: int
    price: Optional[float] = None

class OrderResponse(BaseModel):
    id: int
    status: str

class PortfolioResponse(BaseModel):
    symbol: str
    quantity: int
    average_price: float
    current_value: float
