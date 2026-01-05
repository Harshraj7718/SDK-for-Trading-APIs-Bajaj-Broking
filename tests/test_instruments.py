def test_fetch_instruments(client):
    """
    Test fetching all tradable instruments
    """
    response = client.get("/api/v1/instruments")

    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1  # Seeded instrument should exist

    instrument = data[0]

    assert "symbol" in instrument
    assert "exchange" in instrument
    assert "instrument_type" in instrument
    assert "last_traded_price" in instrument


def test_instrument_symbol_value(client):
    """
    Validate specific instrument values
    """
    response = client.get("/api/v1/instruments")
    instruments = response.json()

    symbols = [inst["symbol"] for inst in instruments]

    assert "TCS" in symbols
