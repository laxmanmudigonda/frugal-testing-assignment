# Local implementation progress and requirement traceability

Scope: the eight tasks in the pasted local educational project request. The broader recruitment material has a separate matrix.

| Task | Implementation | Verified evidence |
|---|---|---|
| 1 Environment | Existing Python 3.12.10 venv, pinned requirements, cached Chromium, root setup guide and gitignore | Offline install found all pins satisfied. Real Chromium launched in browser tests. |
| 2 Dashboard | Q1 FastAPI stream, Canvas grid, fictional symbols, controls, pause/status/events | normal1.png, test_simulation_controls |
| 3 Browser automation | Pixel sampling on animation frames, coordinate scaling, bounded probes, mouse sequence, invalid frame recovery | normal1.json, drift.json, stale.json, boundary--1.png |
| 4 Transactions | Q2 in-memory lifecycle, duplicate key guard, signed updates, digest history, amount validation | api-loopback.log, replay.json, test_creation_and_errors, test_signed_lifecycle |
| 5 Components | Nested open mode, closed comparison, role-based keyboard activation and live status | keyboard.png, both Q3 tests |
| 6 Organization | Three application directories with individual guides and tests, requested supporting directories | Root README indexes launch instructions |
| 7 Execution | Pytest, loopback HTTP, headless browser and in-process API integration | Evidence/final-suite.log and final-suite.xml |
| 8 Learning material | Root and practical READMEs cover architecture, concepts, decisions and limitations | This matrix and troubleshooting record |

## Execution record

Inspected existing apps and environment, added validated simulation controls, creation-key support, open-root keyboard coverage and local usage guides. The first suite run recorded 13 passes and one failure in 38.85 seconds. In the drift test the detector reported two matching positions while the tile was alternating between positions. Consecutive observations can skip a paint. The simulation now uses distinct positions during its movement. The original assertion remains in place. Evidence/local-suite.log preserves the failure.

The full run passed all 16 tests in 40.45 seconds. Starlette emitted one deprecation warning about its httpx TestClient integration. The first normal run measured 42.2 ms from final pixel validation to click. This includes the intentional gesture delay. Evidence/api-loopback.log records the separate Uvicorn smoke check.

## Interview walkthrough

Start at the WebSocket handler. Each client gets a seeded generator, so a repeated seed reproduces a price and position sequence. Follow a frame into the browser validator and then the drawing function. A malformed frame produces an alert; a subsequent valid frame clears it. Explain why the test uses the bitmap dimensions for sampling and CSS dimensions for mouse input.

Compare the small delay-generator unit test with the transaction integration test, which sends requests through the FastAPI application, and the browser tests, which start a server and operate the rendered interface. Each catches a different kind of regression. JUnit XML lets a test runner summarize outcomes, while screenshots and timed events help explain individual failures.

The ledger is process-local and resets on restart. Transactions represent fictional integer amounts. Browser measurements cover this machine and Chromium. Keyboard and live-region assertions verify programmatic behavior; human screen-reader evaluation and cross-browser coverage remain unverified.
