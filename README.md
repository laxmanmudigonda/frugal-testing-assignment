# Frugal Testing | Software Engineering Lab

Three local projects for the AI-Native Software Engineer internship assignment. Each uses synthetic data and can be demonstrated independently.

| Project | Open locally | Recorded verification | Walkthrough |
| --- | --- | --- | --- |
| **[Q1 · MarketStream Canvas dashboard](Q1_Canvas_Automation/README.md)** | [Dashboard · port 8000](http://127.0.0.1:8000/) | 13 tests covering delayed WebSocket frames, pixel detection, pointer gestures and recovery | [Q1 video](Q1_workflow%20video.mp4) |
| **[Q2 · Transaction API](Q2_API_Replay_Testing/README.md)** | [Swagger UI · port 8001](http://127.0.0.1:8001/docs) | 4 tests covering signed settlement, duplicate requests and transaction history | [Q2 video](Q2_workflow%20video.mp4) |
| **[Q3 · Accessible Web Components](Q3_Shadow_DOM/README.md)** | [Keyboard demo · port 8002](http://127.0.0.1:8002/?open) | 2 tests covering closed-root visibility, keyboard focus and status updates | [Q3 video](Q3_workflow%20video.mp4) |

**Latest recorded full run:** 19 passed in 57.58 seconds on Windows with Python 3.12 and Chromium. Starlette emitted one TestClient deprecation warning. [Terminal log](Evidence/regression-verification.log) · [JUnit results](Evidence/regression-verification.xml)

## Run a project

From the repository root in PowerShell, start the server for the project you want, then open its local link in the table above. Press **Ctrl+C** to stop a server. For a fresh checkout, complete the setup below first.

### Q1 · MarketStream Canvas dashboard

```powershell
.\.venv\Scripts\python.exe -m uvicorn Q1_Canvas_Automation.app:app --host 127.0.0.1 --port 8000
```

Choose **fixed** under Position and increase **Loading (ms)** to see the gray tile turn green. The automation locates the active tile from its pixels and drags it 15 CSS pixels. In the recorded gesture, two browser clicks produced one accepted operation. [Gesture evidence](Evidence/canvas_interaction_integrity.json) · [Pixel-to-click timings](Evidence/canvas_interaction_timing.json) · [Seven delayed frames](Evidence/fibonacci_full_sequence.json)

![MarketStream displaying a synthetic quote and simulation controls](Evidence/normal1.png)

### Q2 · Transaction API

```powershell
.\.venv\Scripts\python.exe -m uvicorn Q2_API_Replay_Testing.app:app --host 127.0.0.1 --port 8001
```

In Swagger UI, execute **GET /health**, then **POST /transactions**. The live HTTP test also performs a signed settlement and repeats it. The server returned 201 for creation, 200 for settlement and 409 for the duplicate. Comparing the two histories confirmed exactly one settlement. [Live HTTP evidence](Evidence/q2_live_http_lifecycle.json) · [Recording demo script](Video_Presentation/run_q2_demo.py)

### Q3 · Accessible Web Components

```powershell
.\.venv\Scripts\python.exe -m http.server 8002 --bind 127.0.0.1 --directory Q3_Shadow_DOM
```

On the keyboard demo page, press **Tab** to focus the authorization button and **Enter** to activate it. The button disables and the status changes to **Authorization recorded**. A separate test inspects the closed-root example through Chromium's accessibility tree. [Keyboard screenshot](Evidence/keyboard.png) · [Accessibility analysis prompt](Q3_Shadow_DOM/accessibility_system_prompt.md)

## Setup and test

Install Git LFS before cloning to retrieve the walkthrough videos. In an existing clone, run `git lfs pull`. For an offline Python setup, supply a local wheel directory and the matching cached Playwright Chromium binaries. Replace the example wheel path with your local directory.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index --find-links C:\wheels -r requirements-practical.txt
.\.venv\Scripts\python.exe -m pip check
```

The tests launch their own servers and browser sessions. To preserve committed screenshots and measurements, follow the [clean-copy test instructions](Submission_Ready/README.md). To run a single project, pass its directory to pytest, for example:

```powershell
.\.venv\Scripts\python.exe -m pytest Q3_Shadow_DOM -v
```

## Submission and evidence

- [Submission PDF](Submission/Laxman_Mudigonda_GITAM_University_Hyderabad_2023005703.pdf) · [Editable submission](Submission/Frugal_Testing_Revised_Editable.md)
- [Technical audit](Documentation/Final_Technical_Audit.md) · [Requirement traceability matrix](Documentation/Requirement_Traceability_Matrix.md)
- [Practical walkthrough guide](Video_Presentation/Practical_Walkthrough.md) · [Packaged projects](Submission_Ready/README.md)
