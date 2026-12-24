"""Run one seeded simulation per loopback WebSocket connection."""
import asyncio
import random
import time
from typing import Annotated
from fastapi import Query
from pathlib import Path

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

ROOT = Path(__file__).parent
app = FastAPI()
app.mount("/assets", StaticFiles(directory=ROOT / "frontend"), name="assets")


@app.get("/")
def dashboard():
    return FileResponse(ROOT / "frontend/index.html")


@app.websocket("/stream")
async def stream(socket: WebSocket, seed: int = 7,
                 loading_ms: Annotated[int, Query(ge=100, le=5000)] = 450,
                 active_ms: Annotated[int, Query(ge=100, le=5000)] = 1500,
                 layout: Annotated[str, Query(pattern="^(moving|fixed)$")] = "moving" ):
    await socket.accept()
    randomizer = random.Random(seed)
    sequence = 0
    try:
        while True:
            x, y = randomizer.randrange(40, 600), randomizer.randrange(50, 180)
            if layout == "fixed":
                x, y = 334, 119
            symbol = ("ASTER", "CIRRUS", "FERN")[(sequence // 2) % 3]
            for state in ("loading", "active"):
                sequence += 1
                await socket.send_json(dict(symbol=symbol, sequence=sequence, timestamp=time.time_ns()//1000000,
                                            state=state, x=x, y=y, balance=25000+sequence,
                                            price=round(randomizer.uniform(98, 105), 2)))
                await asyncio.sleep((loading_ms if state == "loading" else active_ms) / 1000)
    except WebSocketDisconnect:
        return
