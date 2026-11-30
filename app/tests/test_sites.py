from http import HTTPStatus

import httpx


def test_add_site_returns_created(client):
    response = client.post("/sites", json={"url": "https://github.com"})

    assert response.status_code == HTTPStatus.CREATED
    assert response.json()["total"] == 1


def test_add_duplicate_site_returns_conflict(client):
    client.post("/sites", json={"url": "https://github.com"})

    response = client.post("/sites", json={"url": "https://github.com"})

    assert response.status_code == HTTPStatus.CONFLICT


def test_add_invalid_url_returns_unprocessable_entity(client):
    response = client.post("/sites", json={"url": "banana"})

    assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY


def test_status_reports_site_up(client, monkeypatch):
    def fake_get(url, **kwargs):
        return httpx.Response(200)

    monkeypatch.setattr(httpx, "get", fake_get)
    client.post("/sites", json={"url": "https://github.com"})

    response = client.get("/sites/status")

    assert response.json()[0]["status"] == "up"


def test_status_reports_site_down_when_request_fails(client, monkeypatch):
    def fake_get(url, **kwargs):
        raise httpx.ConnectError("boom")

    monkeypatch.setattr(httpx, "get", fake_get)
    client.post("/sites", json={"url": "https://github.com"})

    response = client.get("/sites/status")

    assert response.json()[0]["status"] == "down"
    assert response.json()[0]["status_code"] is None