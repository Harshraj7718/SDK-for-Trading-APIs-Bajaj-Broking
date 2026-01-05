import sys
import os
import pytest
from fastapi.testclient import TestClient

# Add project root to PYTHONPATH
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, PROJECT_ROOT)

from app.main import app
from app.database import SessionLocal
from app.models import Instrument


@pytest.fixture(scope="module")
def client():
    """
    Provides FastAPI TestClient
    """
    return TestClient(app)


@pytest.fixture(scope="module", autouse=True)
def seed_test_instruments():
    """
    Seed master data (instruments) before running tests
    """
    db = SessionLocal()

    if not db.query(Instrument).filter_by(symbol="TCS").first():
        db.add(
            Instrument(
                symbol="TCS",
                exchange="NSE",
                instrument_type="EQUITY",
                last_traded_price=3800.0
            )
        )

    db.commit()
    db.close()
