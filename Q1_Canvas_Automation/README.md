# Frugal MarketStream

Run `python -m uvicorn Q1_Canvas_Automation.app:app --host 127.0.0.1 --port 8000` and visit http://127.0.0.1:8000/. Apply controls to start a new session. Loading and active durations accept whole milliseconds from 100 to 5000. Fixed position centers the tile. Moving position follows a repeatable random sequence. The optional seed query parameter changes that sequence. Pause freezes the displayed quote while the stream continues. Resume shows the newest valid frame. The monitor records pointer actions and rejected frames.

The server rotates three fictional instruments, one tile per quote. A WebSocket keeps a connection open so the server can push data without a new HTTP request per quote. Awaiting a timer lets the asynchronous server handle other connections between frames.

Canvas stores drawing pixels. The browser cannot locate the green tile by HTML role. The detector samples image data on animation frames, measures the green region's center, then scales its canvas coordinates by the displayed-to-internal size ratio and adds the canvas viewport offset. The mouse test drags 15 CSS pixels right, releases, then clicks there to confirm the same quote. It checks the event log and records elapsed browser time. Use a desktop-sized window for the gesture demonstration.

Run `python -m pytest Q1_Canvas_Automation -v`. Playwright launches real Chromium and waits for observable states. The test suite also exercises delayed updates, invalid balances, stale sequences and drifting tiles. Each timing is a local observation and depends on browser scheduling.
