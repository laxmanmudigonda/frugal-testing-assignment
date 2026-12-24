import time
import logging
import json
from pathlib import Path
import pytest

from fastapi.testclient import TestClient
from Q2_API_Replay_Testing.app import KEY, app, event, mac


def verify_duplicate(status):
    if 200 <= status < 300:
        logging.critical("REPLAY_VULNERABILITY: duplicate update accepted")
        raise AssertionError("Duplicate success")
    assert status == 409


def test_alert_negative_control(caplog):
    with pytest.raises(AssertionError,match="Duplicate success"):
        verify_duplicate(200)
    assert "REPLAY_VULNERABILITY" in caplog.text
    Path("Evidence/alert.log").write_text(caplog.text)


def test_signed_lifecycle():
    with TestClient(app) as client:
        response=client.post("/transactions")
        assert response.status_code==201
        h=response.headers
        txid=h["x-transaction-id"]
        record=dict(nonce=h["x-server-nonce"],issued=h["x-server-timestamp"],salt=h["x-salt"])
        url="/transactions/"+txid
        body=b'{"amount":42}'
        stamp=str(time.time_ns()//1000)
        headers={"X-Client-Timestamp":stamp,"X-Frugal-Mac":mac(KEY,body,stamp,txid,record)}
        assert client.put(url,content=body+b" ",headers=headers).status_code==401
        assert client.put(url,content=body,headers=headers).status_code==200
        completed=time.perf_counter_ns()
        deadline=completed+150_000_000
        while (remaining:=deadline-time.perf_counter_ns())>0:
            time.sleep(remaining/1e9)
        dispatched=time.perf_counter_ns()
        duplicate=client.put(url,content=body,headers=headers)
        Path("Evidence/replay.json").write_text(json.dumps(dict(
            dispatch_offset_ms=(dispatched-completed)/1e6,status=duplicate.status_code)))
        verify_duplicate(duplicate.status_code)
        first,second=client.get(url).json()["events"]
        assert first==event("0"*64,"pending",0)
        assert second==event(first["digest"],"settled",42)


def test_creation_and_errors():
    from uuid import uuid4

    with TestClient(app) as client:
        assert client.get("/health").json() == {"status": "ok"}
        headers = {"Idempotency-Key": str(uuid4())}
        first = client.post("/transactions", headers=headers)
        assert first.status_code == 201
        assert first.json()["issued_us"] > 0
        assert client.post("/transactions", headers=headers).status_code == 409
        assert client.get("/transactions/unknown").status_code == 404
        txid = first.json()["transaction_id"]
        record = dict(nonce=first.headers["x-server-nonce"], issued=first.headers["x-server-timestamp"],
                      salt=first.headers["x-salt"])
        for amount in (0, -1, True, 1.5, "42", 1000001):
            body = json.dumps({"amount": amount}).encode()
            stamp = str(time.time_ns() // 1000)
            signed = {"X-Client-Timestamp": stamp, "X-Frugal-Mac": mac(KEY, body, stamp, txid, record)}
            result = client.put("/transactions/" + txid, content=body, headers=signed)
            assert result.status_code == 422
            assert "amount" in result.json()["detail"]
        assert len(client.get("/transactions/" + txid).json()["events"]) == 1
