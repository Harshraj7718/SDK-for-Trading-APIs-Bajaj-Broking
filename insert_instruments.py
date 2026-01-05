from app.database import SessionLocal
from app.models import Instrument

def insert_instruments():
    db = SessionLocal()

    instruments = [
        Instrument(
            symbol="TCS",
            exchange="NSE",
            instrument_type="EQUITY",
            last_traded_price=3800.0
        ),
        Instrument(
            symbol="INFY",
            exchange="NSE",
            instrument_type="EQUITY",
            last_traded_price=1450.0
        )
    ]

    for inst in instruments:
        exists = db.query(Instrument).filter_by(symbol=inst.symbol).first()
        if not exists:
            db.add(inst)

    db.commit()
    db.close()
    print("✅ Instruments inserted successfully")

if __name__ == "__main__":
    insert_instruments()
