def test_fetch_trades(client):
    response = client.get("/api/v1/trades")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
