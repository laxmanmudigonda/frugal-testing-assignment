import asyncio
import json
import subprocess
import sys
import socket
import time
from itertools import islice
from pathlib import Path

import httpx
import pytest
from Q1_Canvas_Automation.automation import delays, scenario


def test_fibonacci():
    assert list(islice(delays(),8))==[1000,1000,2000,3000,5000,8000,8000,8000]


@pytest.fixture(scope="module")
def base():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1",0))
        port=sock.getsockname()[1]
    process=subprocess.Popen([sys.executable,"-m","uvicorn","Q1_Canvas_Automation.app:app",
                              "--host","127.0.0.1","--port",str(port)])
    url=f"http://127.0.0.1:{port}"
    try:
        with httpx.Client(trust_env=False) as client:
            for _ in range(100):
                try:
                    if client.get(url).status_code==200:
                        break
                except httpx.ConnectError:
                    time.sleep(.05)
            else:
                pytest.fail("Server readiness deadline")
        yield url
    finally:
        process.terminate()
        process.wait(10)


@pytest.mark.parametrize("case",["normal1","normal2","normal3","drift","stale","fraction","scientific","numeric","range"])
def test_browser(base,case):
    value={"fraction":1.5,"scientific":"1e7","numeric":"42","range":-1}.get(case)
    result=asyncio.run(scenario(base,value,case))
    Path(f"Evidence/{case}.json").write_text(json.dumps(result,indent=2))
    assert [f["sequence"] for f in result["wire"]][:2]==[1,2]
    assert all(f["observed_ms"]>=f["requested_ms"]-1 for f in result["wire"])
    if value is not None:
        frame=result["wire"][1]
        assert frame["original_balance"]==25002 and frame["forwarded_balance"]==value
        assert result["recovered"]>=3
    if case=="drift":
        assert "OPEN" in result["states"] and "HALF_OPEN" in result["states"]
    if value is None and case!="stale":
        assert any(e["event"]=="accepted" for e in result["events"])
        drag=next(e for e in result["events"] if e["event"]=="drag")
        down=next(e for e in reversed(result["events"]) if e["event"]=="down")
        assert (drag["x"]-down["x"],drag["y"]-down["y"])==(15,0)
        assert 30<=result["latency_ms"]<=100


def test_simulation_controls(base):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page()
        page.goto(base)
        page.get_by_label("Position").select_option("fixed")
        page.get_by_label("Loading (ms)").fill("150")
        page.get_by_label("Active (ms)").fill("350")
        page.get_by_role("button", name="Apply controls").click()
        page.wait_for_function("current?.sequence >= 3 && current.x === 334 && current.y === 119")
        assert page.locator("#connection").inner_text() == "Connected"
        page.get_by_role("button", name="Pause display").click()
        frozen = page.locator("#frameValue").inner_text()
        page.wait_for_function("last > Number(frameValue.textContent)")
        assert page.locator("#frameValue").inner_text() == frozen
        page.get_by_role("button", name="Resume display").click()
        assert int(page.locator("#frameValue").inner_text()) > int(frozen)
        page.set_viewport_size({"width": 375, "height": 750})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.goto(base + "/?loading_ms=0")
        page.get_by_text("Disconnected", exact=True).wait_for()
        page.get_by_label("Loading (ms)").fill("450")
        page.get_by_role("button", name="Apply controls").click()
        page.wait_for_function("current?.state === 'active'")
        browser.close()
