def test_portfolio_fetch(client):
    response = client.get("/api/v1/portfolio")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
