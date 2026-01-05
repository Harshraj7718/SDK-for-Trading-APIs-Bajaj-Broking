from sqlalchemy.orm import Session
from . import models

def execute_order(db: Session, order: models.Order, market_price: float):
    execution_price = market_price if order.order_type == "MARKET" else order.price

    trade = models.Trade(
        order_id=order.id,
        symbol=order.symbol,
        quantity=order.quantity,
        execution_price=execution_price
    )
    db.add(trade)

    holding = db.query(models.Portfolio).filter_by(symbol=order.symbol).first()

    if not holding:
        holding = models.Portfolio(
            symbol=order.symbol,
            quantity=order.quantity,
            average_price=execution_price
        )
        db.add(holding)
    else:
        total_qty = holding.quantity + order.quantity
        holding.average_price = (
            (holding.average_price * holding.quantity) +
            (execution_price * order.quantity)
        ) / total_qty
        holding.quantity = total_qty

    order.status = "EXECUTED"
    db.commit()
