from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import Portfolio, Instrument

router = APIRouter(prefix="/api/v1/portfolio")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("")
def get_portfolio(db: Session = Depends(get_db)):
    data = []
    for holding in db.query(Portfolio).all():
        instrument = db.query(Instrument).filter_by(symbol=holding.symbol).first()
        current_value = holding.quantity * instrument.last_traded_price
        data.append({
            "symbol": holding.symbol,
            "quantity": holding.quantity,
            "averagePrice": holding.average_price,
            "currentValue": current_value
        })
    return data
