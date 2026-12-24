from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

import pytest

@pytest.fixture
def url():
    handler = partial(SimpleHTTPRequestHandler, directory=str(Path(__file__).parent))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        worker = Thread(target=server.serve_forever)
        worker.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/index.html"
        finally:
            server.shutdown()
            worker.join()

from playwright.sync_api import sync_playwright


def test_closed_boundary(url):
    with sync_playwright() as p:
        browser=p.chromium.launch()
        page=browser.new_page()
        page.goto(url)
        assert page.locator("payment-terminal").evaluate("host=>host.shadowRoot===null")
        assert page.get_by_role("button").count()==0
        cdp=page.context.new_cdp_session(page)
        nodes=cdp.send("Accessibility.getFullAXTree")["nodes"]
        buttons=[n for n in nodes if not n["ignored"] and n["role"]["value"]=="button"]
        assert len(buttons)==1
        page.goto(url+"?fixture")
        handle=page.evaluate_handle("()=>fixtureRoot().querySelector('security-sandbox').shadowRoot.querySelector('button')")
        handle.as_element().click()
        assert handle.as_element().is_disabled()
        assert page.get_by_role("status").inner_text()=="Authorization recorded"
        browser.close()


def test_open_keyboard(url):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url + "?open")
        button = page.get_by_role("button", name="Authorize simulated ledger")
        assert button.is_enabled()
        page.keyboard.press("Tab")
        assert button.evaluate("b => b.matches(':focus')")
        page.keyboard.press("Enter")
        assert button.is_disabled()
        assert page.get_by_role("status").inner_text() == "Authorization recorded"
        page.screenshot(path="Evidence/keyboard.png")
        browser.close()
