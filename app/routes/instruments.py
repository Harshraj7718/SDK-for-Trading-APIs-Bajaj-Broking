from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import Instrument

router = APIRouter(prefix="/api/v1/instruments")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("")
def get_instruments(db: Session = Depends(get_db)):
    return db.query(Instrument).all()
