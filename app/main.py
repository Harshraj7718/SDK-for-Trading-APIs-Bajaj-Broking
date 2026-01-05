from fastapi import FastAPI
from .database import Base, engine
from .routes import instruments, orders, trades, portfolio
from .logger import setup_logger
from .exceptions import register_exception_handlers

Base.metadata.create_all(bind=engine)

logger = setup_logger()

app = FastAPI(title="Trading SDK Backend")

@app.get("/")
def root():
    logger.info("Health check endpoint called")
    return {"message": "Trading SDK Backend is running"}

register_exception_handlers(app)

app.include_router(instruments.router)
app.include_router(orders.router)
app.include_router(trades.router)
app.include_router(portfolio.router)
