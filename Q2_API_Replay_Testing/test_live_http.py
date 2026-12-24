"""Functional HTTP contract test against a fresh loopback ledger."""
import json
import os
import secrets
import socket
import subprocess
import sys
import time
from pathlib import Path

import httpx
import pytest

from Q2_API_Replay_Testing.app import event, mac


@pytest.fixture
def live_ledger():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    key = secrets.token_hex(32)
    proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "Q2_API_Replay_Testing.app:app",
         "--host", "127.0.0.1", "--port", str(port)],
        env={**os.environ, "FRUGAL_DEMO_KEY": key},
    )
    try:
        with httpx.Client(base_url=f"http://127.0.0.1:{port}", trust_env=False, timeout=2) as client:
            deadline = time.monotonic() + 8
            while time.monotonic() < deadline:
                if proc.poll() is not None:
                    pytest.fail(f"Uvicorn exited during startup: {proc.returncode}")
                try:
                    if client.get("/health").json() == {"status": "ok"}:
                        break
                except httpx.ConnectError:
                    time.sleep(.05)
            else:
                pytest.fail("Loopback health deadline expired")
            yield client, key.encode()
            assert proc.poll() is None
    finally:
        proc.terminate()
        try:
            proc.wait(5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(5)


def test_live_http_lifecycle(live_ledger):
    client, key = live_ledger
    create = client.post("/transactions")
    assert create.status_code == 201
    headers = create.headers
    txid = headers["x-transaction-id"]
    url = f"/transactions/{txid}"
    challenge = dict(nonce=headers["x-server-nonce"], issued=headers["x-server-timestamp"],
                     salt=headers["x-salt"])
    pending = event("0"*64, "pending", 0)
    assert client.get(url).json()["events"] == [pending]
    body = b'{"amount":42}'
    timestamp = str(time.time_ns()//1000)
    auth = {"X-Client-Timestamp": timestamp, "X-Frugal-Mac": mac(key, body, timestamp, txid, challenge)}
    start = time.perf_counter_ns()
    first = client.put(url, content=body, headers=auth)
    completed = time.perf_counter_ns()
    settled = event(pending["digest"], "settled", 42)
    assert first.status_code == 200 and first.json() == settled
    before = client.get(url).json()["events"]
    assert before == [pending, settled]
    remaining = (completed + 150_000_000 - time.perf_counter_ns()) / 1e9
    if remaining > 0:
        time.sleep(remaining)
    dispatch = time.perf_counter_ns()
    duplicate = client.put(url, content=body, headers=auth)
    returned = time.perf_counter_ns()
    after = client.get(url).json()["events"]
    interval = (dispatch-completed)/1e6
    report = dict(transaction_id=txid, transport="loopback HTTP", create_status=create.status_code,
                  first_status=first.status_code, duplicate_status=duplicate.status_code,
                  duplicate_detail=duplicate.json(), before=before, after=after,
                  settlements=sum(e["state"] == "settled" for e in after),
                  target_ms=150, dispatch_interval_ms=interval, deviation_ms=interval-150,
                  exactly_150_ms=dispatch-completed == 150_000_000,
                  first_rtt_ms=(completed-start)/1e6, duplicate_rtt_ms=(returned-dispatch)/1e6)
    Path("Evidence/q2_live_http_lifecycle.json").write_text(json.dumps(report,indent=2))
    assert duplicate.status_code == 409 and duplicate.json()["detail"] == "Challenge already consumed"
    assert before == after and report["settlements"] == 1
    assert interval >= 150
