def test_place_order_invalid_quantity(client):
    response = client.post(
        "/api/v1/orders",
        json={
            "symbol": "TCS",
            "side": "BUY",
            "order_type": "MARKET",
            "quantity": 0
        }
    )
    assert response.status_code == 400


def test_place_order_success(client):
    response = client.post(
        "/api/v1/orders",
        json={
            "symbol": "TCS",
            "side": "BUY",
            "order_type": "MARKET",
            "quantity": 5
        }
    )

    assert response.status_code == 200
    data = response.json()

    assert "orderId" in data
    assert data["status"] == "EXECUTED"


def test_get_order_by_id(client):
    response = client.post(
        "/api/v1/orders",
        json={
            "symbol": "TCS",
            "side": "BUY",
            "order_type": "MARKET",
            "quantity": 2
        }
    )

    order_id = response.json()["orderId"]

    fetch_response = client.get(f"/api/v1/orders/{order_id}")
    assert fetch_response.status_code == 200
    assert fetch_response.json()["status"] == "EXECUTED"
