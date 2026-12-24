# Frugal Testing · Software Engineering Lab

Three local applications explore how to test software whose state changes between actions. Follow a synthetic quote from a FastAPI WebSocket to a Canvas tile, trace a transaction from creation to settlement, or use a keyboard to authorize an action inside nested Web Components.

[Run the dashboard](#run-the-dashboard) · [Explore the applications](#explore-the-applications) · [Verify the build](#verify-the-build)

![MarketStream dashboard with a live Canvas quote, simulation controls and session events](Evidence/normal1.png)

## Run the dashboard

From the project root in Windows PowerShell, start the existing Python environment directly.

```powershell
.\.venv\Scripts\python.exe -m uvicorn Q1_Canvas_Automation.app:app --host 127.0.0.1 --port 8000
```

Open [Frugal MarketStream on localhost](http://127.0.0.1:8000). Choose **fixed** under Position, set **Loading (ms)** to **2000**, and select **Apply controls**. Watch the tile switch from loading to active at the same position. **Pause display** freezes the quote and frame counter. Resume to see the newest valid update. Stop the server with **Ctrl+C**.

## Explore the applications

| Application | What to try | What the tests check |
| --- | --- | --- |
| [MarketStream](Q1_Canvas_Automation/README.md) | Change tile timing and position. Watch frame numbers as the three fictional instruments rotate. | Playwright samples Canvas pixels, converts the tile center to viewport coordinates, and interacts with the active quote. |
| [Transaction API](Q2_API_Replay_Testing/README.md) | Create a pending transaction and inspect its history. Repeat a creation key to see the duplicate response. | Pytest checks settlement, amount validation, duplicate handling and the consistency of the recorded events. |
| [Web Components](Q3_Shadow_DOM/README.md) | Open the demo in open-root mode, press Tab to focus the authorization button, then press Enter. | Browser checks cover accessible names, keyboard activation, disabled state and the live status message. |

Each guide includes its own launch command. All three applications run locally and use synthetic data. Restarting the transaction service clears its in-memory ledger.

## Verify the build

```powershell
.\.venv\Scripts\python.exe -m pytest -v --durations=16 --junitxml=Evidence/run.xml
```

The suite starts its own local test servers and launches headless Chromium. To inspect a single feature, append its test directory to the command, for example `Q1_Canvas_Automation`.

| Evidence | How to read it |
| --- | --- |
| [Regression run](Evidence/dashboard-review.log) · [JUnit XML](Evidence/dashboard-review.xml) | Individual outcomes, warnings and elapsed time for the dashboard revision. |
| [Normal interaction](Evidence/normal1.json) | Compare the final pixel observation with the click timestamp. Latency includes the intentional gesture delay. |
| [Stale frame recovery](Evidence/stale.json) | Find the rejection and the later sequence that restored valid updates. |
| [Implementation and interview guide](Documentation/Local_Requirements.md) | Trace requirements to their tests and read how the drifting-tile failure was diagnosed. |

## Set up another Windows machine

The verified workspace uses Python 3.12 and Playwright Chromium. For an offline setup, supply the pinned packages as local wheels and copy the matching Playwright browser cache to the new machine. Replace the example wheel path with your own.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index --find-links C:\wheels -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
```

If Chromium cannot launch, check that its build matches the Playwright version in [requirements.txt](requirements.txt). Browser timings vary with the machine and display scheduling.
