from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import Trade

router = APIRouter(prefix="/api/v1/trades")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("")
def get_trades(db: Session = Depends(get_db)):
    return db.query(Trade).all()
