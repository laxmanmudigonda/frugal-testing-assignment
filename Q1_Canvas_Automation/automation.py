import asyncio
import json
import time
from pathlib import Path

from playwright.async_api import async_playwright

HERE = Path(__file__).parent


def delays():
    a, b = 1, 1
    while True:
        yield 1000 * min(a, 8)
        a, b = min(b, 8), min(a+b, 8)


async def scenario(base, corruption=None, mode="normal"):
    evidence, tasks = [], set()
    detector = (HERE / "detect.js").read_text()
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        page = await browser.new_page(device_scale_factor=2 if mode=="normal2" else 1, viewport={"width":1000,"height":800})
        def route(client):
            server = client.connect_to_server()
            steps = delays()
            def intercept(raw):
                delay = next(steps)
                received = time.monotonic()
                frame = json.loads(raw)
                async def deliver():
                    await asyncio.sleep(delay/1000)
                    original_sequence = frame["sequence"]
                    if mode == "stale" and original_sequence == 2:
                        frame["sequence"] = 1
                    if corruption is not None and frame["sequence"] == 2:
                        frame["balance"] = corruption
                    client.send(json.dumps(frame))
                    sent = time.monotonic()
                    evidence.append(dict(sequence=original_sequence, received=received,
                                         scheduled=received+delay/1000, delivered=sent,
                                         original_balance=json.loads(raw)["balance"], forwarded_balance=frame["balance"], requested_ms=delay, observed_ms=(sent-received)*1000))
                tasks.add(asyncio.create_task(deliver()))
            server.on_message(intercept)
        await page.route_web_socket("**/stream", route)
        try:
            await page.goto(base+("?drift" if mode=="drift" else ""))
            if corruption is not None or mode=="stale":
                message = "Stale sequence" if mode=="stale" else "Invalid market update"
                await page.get_by_role("alert").get_by_text(message).wait_for(timeout=8000)
                assert await page.evaluate("current.sequence===1 && current.state==='loading'")
                await page.screenshot(path=str(HERE.parent/"Evidence"/("boundary-"+str(corruption)+".png")))
                await page.wait_for_function("current.sequence >= 3 && error.textContent === ''", timeout=9000)
                return {"rejection":message,"recovered":await page.evaluate("current.sequence"),"wire":evidence}
            target = await page.evaluate(detector,dict(transition=True,budget=7000))
            states = ["CLOSED"]
            failures = 0
            for attempt in range(16):
                if states[-1]=="OPEN":
                    await page.evaluate("()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
                    states.append("HALF_OPEN")
                    target = await page.evaluate(detector,dict(transition=False,budget=3000))
                fresh = await page.evaluate(detector,dict(transition=False,budget=3000))
                if (fresh["x"],fresh["y"])==(target["x"],target["y"]):
                    target=fresh
                    states.append("CLOSED")
                    break
                failures+=1
                target=fresh
                if failures>=2:
                    states.append("OPEN")
            else:
                raise RuntimeError("Target remained unstable after bounded probes")
            x,y=round(target["x"]),round(target["y"])
            await page.mouse.move(x,y)
            await page.mouse.down()
            await page.mouse.move(x+15,y)
            await page.mouse.up()
            await page.evaluate("t=>new Promise(resolve=>{function tick(){performance.now()>=t?resolve():requestAnimationFrame(tick)}tick()})",target["validated"]+31)
            await page.mouse.click(x+15,y)
            events = await page.evaluate("eventLog.slice()")
            latency = next(e["time"] for e in events if e["event"]=="click")-target["validated"]
            await page.screenshot(path=str(HERE.parent/"Evidence"/(mode+".png")))
            return dict(target=target,events=events,latency_ms=latency,wire=evidence,states=states)
        finally:
            for task in tasks:
                task.cancel()
            await asyncio.gather(*tasks,return_exceptions=True)
            await browser.close()
