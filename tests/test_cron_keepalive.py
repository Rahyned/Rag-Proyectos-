"""Cron de keepalive de Upstash Redis. Sin red."""

import httpx
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

_CRON_PATH = "/api/cron/redis-keepalive"
_SECRET = "cron-test-secret"


def _redis_ok(payload):
    def _post(url, json=None, headers=None, timeout=None):
        _post.calls.append({"url": url, "json": json, "headers": headers})
        return httpx.Response(
            200,
            json=payload,
            request=httpx.Request("POST", url),
        )

    _post.calls = []
    return _post


def _activar_redis(monkeypatch):
    monkeypatch.setenv("UPSTASH_REDIS_REST_URL", "https://fake.upstash.io")
    monkeypatch.setenv("UPSTASH_REDIS_REST_TOKEN", "token-de-prueba")


def test_401_sin_header(monkeypatch):
    monkeypatch.setenv("CRON_SECRET", _SECRET)
    resp = client.get(_CRON_PATH)
    assert resp.status_code == 401


def test_401_con_header_incorrecto(monkeypatch):
    monkeypatch.setenv("CRON_SECRET", _SECRET)
    resp = client.get(
        _CRON_PATH,
        headers={"Authorization": "Bearer otro-secreto"},
    )
    assert resp.status_code == 401


def test_401_si_cron_secret_no_esta(monkeypatch):
    monkeypatch.delenv("CRON_SECRET", raising=False)
    resp = client.get(
        _CRON_PATH,
        headers={"Authorization": f"Bearer {_SECRET}"},
    )
    assert resp.status_code == 401


def test_200_skipped_sin_redis(monkeypatch):
    monkeypatch.setenv("CRON_SECRET", _SECRET)
    monkeypatch.delenv("UPSTASH_REDIS_REST_URL", raising=False)
    monkeypatch.delenv("UPSTASH_REDIS_REST_TOKEN", raising=False)
    resp = client.get(
        _CRON_PATH,
        headers={"Authorization": f"Bearer {_SECRET}"},
    )
    assert resp.status_code == 200
    assert resp.json() == {"ok": True, "skipped": True}


def test_200_ok_con_redis_set_y_ttl(monkeypatch):
    from app import ratelimit

    monkeypatch.setenv("CRON_SECRET", _SECRET)
    _activar_redis(monkeypatch)
    post = _redis_ok([{"result": "OK"}])
    monkeypatch.setattr(ratelimit.httpx, "post", post)

    resp = client.get(
        _CRON_PATH,
        headers={"Authorization": f"Bearer {_SECRET}"},
    )
    assert resp.status_code == 200
    assert resp.json() == {"ok": True, "skipped": False}

    [llamada] = post.calls
    assert llamada["url"] == "https://fake.upstash.io/pipeline"
    assert llamada["json"] == [[
        "SET", ratelimit._KEEPALIVE_KEY, "1",
        "EX", ratelimit._KEEPALIVE_TTL_SECONDS,
    ]]
    assert llamada["json"][0][0] == "SET"
    assert "INCR" not in {cmd[0] for cmd in llamada["json"]}


def test_503_si_pipeline_falla(monkeypatch):
    from app import ratelimit

    monkeypatch.setenv("CRON_SECRET", _SECRET)
    _activar_redis(monkeypatch)

    def _post(*_a, **_k):
        raise httpx.ConnectError("down")

    monkeypatch.setattr(ratelimit.httpx, "post", _post)
    resp = client.get(
        _CRON_PATH,
        headers={"Authorization": f"Bearer {_SECRET}"},
    )
    assert resp.status_code == 503
    body = resp.text
    assert "token-de-prueba" not in body
    assert "fake.upstash.io" not in body
