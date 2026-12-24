# Final technical audit

## Extended verification

19 passed, 1 warning in 57.58s. The 19 cases comprise 13 Canvas, four transaction and two Web Components tests. JUnit recorded 0 failures, 0 errors and 0 skips. The warning concerns Starlette TestClient. See [full output](../Evidence/regression-verification.log) and [JUnit](../Evidence/regression-verification.xml).

- WebSocket routing: test_full_delay_progression compared seven original payloads to the client listener and rendered frame indicator, in order. Requested milliseconds: 1000, 1000, 2000, 3000, 5000, 8000, 8000. Observed: 1013.74, 1010.83, 2017.32, 3010.33, 5014.17, 8004.23, 8005.75. The cap applies to scheduling requests. Forwarding uses perf_counter and an asynchronous deadline recheck.
- Canvas: test_interaction_integrity recorded 2 raw clicks, 1 ignored and 1 accepted for ASTER frame 2. First active to final validation: 18.20 ms. Final validation to click dispatch: 41.30 ms. Final validation to acceptance: 41.60 ms. First sampled active to click: 59.50 ms. The 15 CSS pixel drag, chronological order and accepted scenario/frame/symbol are asserted. Measurements use the browser clock.
- API: test_live_http_lifecycle returned 201, 200 and 409 over loopback. Before/after GET histories matched with 1 settlement. Client dispatch interval 150.4382 ms, deviation +0.4382 ms. Exact equality: False. PUT round trips 2.0929 and 2.7139 ms. Arrival at the server is unmeasured. The simulated alert control and in-process suite retain their original scope.

Reproduction used a fresh project copy under Evidence/verification_run_03 with the root pytest.ini, the three practical source directories and an empty Evidence directory. From that copy, run the command below. Subsequent runs should use a new directory. The workspace archive Evidence/verification_runs_01-03.zip preserves all three original run directories, source snapshots and measurements. To reproduce the historical command, extract the archive under the workspace Evidence directory first.

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
..\..\.venv\Scripts\python.exe -m pytest -p no:cacheprovider -v --durations=19 --junitxml=Evidence/regression.xml *> Evidence/regression.log
```

Run 01 passed all 19 with the earlier timer. Run 02, using a finer clock, failed two cases because the asynchronous timer could wake early. Frame 6 forwarded after 7989.4 ms. Run 03 checks the deadline after every wake and uses the same assertions. Historical results follow.

## Earlier 16-case audit

The three localhost applications run from the staged submission. On Windows with Python 3.12.10 and Chromium, Pytest recorded **16 passed, one warning in 39.96 seconds** across 11 Canvas cases, three transaction cases and two accessibility cases. Review [terminal output](../Submission_Ready/Evidence/technical-audit.log) and [JUnit results](../Submission_Ready/Evidence/technical-audit.xml). The original dashboard-review run remains separately identifiable at 41.60 seconds. No application implementation or test assertion was changed for this audit.

## Findings by practical

| Area | Observed in this run | Coverage limit |
|---|---|---|
| Canvas target | The detector samples gray and green pixels using getImageData on animation frames, obtains a centroid, scales by displayed-to-bitmap size and adds viewport offset. Normal cases include device scale factors 1 and 2. | Only one active green region is expected. A single gray sample anywhere sets the loading flag. The logs retain derived targets and screenshots rather than every sampled bitmap. |
| Mouse outcome | Exactly one accepted event appears in each of normal1, normal2, normal3 and drift. The tests check the 15 CSS pixel drag and presence of acceptance. | They do not explicitly assert exactly one acceptance or attempt a second completed gesture on the same frame. The event list is bounded. |
| Timing | Final pixel-validation to latest click was 35.8, 41.8, 38.2 and 44.1 ms respectively. Drift logged OPEN, HALF_OPEN and CLOSED. | The interval includes a deliberate 31 ms threshold. It does not measure first activation to click or every action's latency. Matching samples cannot guarantee stability after validation. |
| Wire delay and recovery | Monotonic timestamps bracket receipt and forwarding. Fractional, numeric-string, scientific-string and out-of-range balances were rejected. A stale sequence was rejected and subsequent valid frames resumed display. | Browser evidence covers early delay steps; the generator unit test covers the 8000 ms cap. Receiver scheduling and network arrival are separate from forwarding time. |
| API | In-process TestClient checked creation, body validation, duplicate rejection, two linked events and the alert helper's negative control. The duplicate returned 409 with a 150.3773 ms dispatch offset. | Timer starts after the first PUT returns and its status assertion completes. Offset ends just before calling TestClient again. The wire arrival time is unknown. Historical live HTTP smoke covers health, create and read only. A signed loopback lifecycle and independent signature fixture remain unverified. |
| Accessibility | Chromium CDP exposes one eligible-by-role button in the closed example. The fixture hook tests activation separately. Open mode checks Tab focus, Enter, disabled state and status content. | The closed test counts nonignored buttons; it does not filter focusability or enabled state. Native assistive technology speech, OS accessibility adapters and cross-browser results remain pending. No model evaluation of the expanded semantic prompt was performed. |

## Submission coverage

See the [requirement matrix](Requirement_Traceability_Matrix.md) for individual statuses. The revised submission has 13 pages, Q4–Q20 answers within the 150-word ceiling and a Topic A article within the required length. The revised editable file is the submission text of record. The earlier Topic C article and Section_B notes are earlier working material. The embedded resume matches the current portfolio resume text with an added page number, and the seven resume link destinations match.

The candidate must confirm remaining disclosures, behavioral selections, social evidence, public resume URL, three distinct Drive folder URLs and workflow recordings, and the 2–3 minute Q23 recording and URL. Candidate sign-off and external delivery are pending. The draft motivations are present. The engineering audit concerns local verification; it does not establish recruiter acceptance.

## Dependencies and reproducibility

The six direct practical requirements are FastAPI, Uvicorn, websockets, HTTPX, Playwright and Pytest. Their Windows dependency closure is pinned in requirements-practical.txt and copied to the staged requirements.txt. The repository-wide requirements.txt retains the previous environment, including document tooling. Uvicorn needs a WebSocket protocol implementation at runtime even though the apps do not import websockets directly.

An offline pip dry run resolved all staged pins against the existing installation. The full suite ran with this environment and cached Chromium. Installation into a pristine machine from an independent wheelhouse remains unverified. Starlette warns about its HTTPX TestClient integration. The current test client works at the pinned versions; migration warrants a separate compatibility run before a dependency change.

[Submission_Ready](../Submission_Ready/README.md) contains the three named practical directories, their source, tests and guides, the Q3 prompt, the shared dependency lock, pytest discovery configuration and Evidence. Run from the package root on a disposable copy so the scenario writers preserve the recorded suite. The top-level pytest.ini restricts normal repository discovery to the original practical directories.

## Interview preparation

Trace one quote from WebSocket receipt through pixel validation to the accepted event. Explain the two different monotonic clocks and the reason for bounded probing. Use the 409 result to distinguish application behavior from network timing. Demonstrate why Chromium can expose an accessible button while ordinary JavaScript cannot traverse its closed root. Discuss which additional assertion or measurement would most improve confidence in each result.
