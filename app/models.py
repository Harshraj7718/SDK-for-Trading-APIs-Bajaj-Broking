from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime, timezone
from .database import Base


class Instrument(Base):
    __tablename__ = "instruments"

    id = Column(Integer, primary_key=True)
    symbol = Column(String, unique=True, index=True)
    exchange = Column(String)
    instrument_type = Column(String)
    last_traded_price = Column(Float)


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)
    symbol = Column(String, index=True)
    side = Column(String)
    order_type = Column(String)
    quantity = Column(Integer)
    price = Column(Float, nullable=True)
    status = Column(String)

    # Timezone-aware UTC timestamp
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )


class Trade(Base):
    __tablename__ = "trades"

    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, index=True)
    symbol = Column(String, index=True)
    quantity = Column(Integer)
    execution_price = Column(Float)

    # Timezone-aware UTC timestamp
    timestamp = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )


class Portfolio(Base):
    __tablename__ = "portfolio"

    id = Column(Integer, primary_key=True)
    symbol = Column(String, unique=True, index=True)
    quantity = Column(Integer)
    average_price = Column(Float)
