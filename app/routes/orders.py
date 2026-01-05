from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import logging

from ..database import SessionLocal
from ..models import Order, Instrument
from ..schemas import OrderCreate
from ..crud import execute_order

router = APIRouter(prefix="/api/v1/orders", tags=["Orders"])

logger = logging.getLogger("trading-app")


# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("")
def place_order(order: OrderCreate, db: Session = Depends(get_db)):
    """
    Place a new BUY / SELL order.
    MARKET orders are executed immediately.
    LIMIT orders require a price.
    """

    logger.info(
        f"Received order request | Symbol={order.symbol}, "
        f"Side={order.side}, Type={order.order_type}, Qty={order.quantity}"
    )

    # ---- Validations ----
    if order.quantity <= 0:
        logger.warning("Invalid order quantity")
        raise ValueError("Quantity must be greater than zero")

    if order.order_type not in ["MARKET", "LIMIT"]:
        logger.warning("Invalid order type")
        raise ValueError("Order type must be MARKET or LIMIT")

    if order.order_type == "LIMIT" and order.price is None:
        logger.warning("LIMIT order without price")
        raise ValueError("Price is required for LIMIT orders")

    instrument = db.query(Instrument).filter_by(symbol=order.symbol).first()
    if not instrument:
        logger.warning(f"Instrument not found: {order.symbol}")
        raise HTTPException(status_code=404, detail="Instrument not found")

    # ---- Create Order ----
    new_order = Order(
        symbol=order.symbol,
        side=order.side,
        order_type=order.order_type,
        quantity=order.quantity,
        price=order.price,
        status="PLACED"
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    logger.info(f"Order placed successfully | OrderID={new_order.id}")

    # ---- Execute Order (Simulation) ----
    execute_order(db, new_order, instrument.last_traded_price)

    logger.info(f"Order executed | OrderID={new_order.id}")

    return {
        "orderId": new_order.id,
        "status": new_order.status
    }


@router.get("/{order_id}")
def get_order(order_id: int, db: Session = Depends(get_db)):
    """
    Fetch order details by order ID.
    """

    logger.info(f"Fetching order | OrderID={order_id}")

    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        logger.warning(f"Order not found | OrderID={order_id}")
        raise HTTPException(status_code=404, detail="Order not found")

    return order
