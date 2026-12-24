# Q21. Professional Technical Article — Topic A

## Architectural Chaos: Engineering Asynchronous Network Interception and Fault-Injection Frameworks inside Playwright CI/CD Pipelines

## Abstract
Modern web applications receive updates asynchronously, and the state visible to a user can change between locating a control and interacting with it. Conventional automation often verifies the successful path under stable network conditions, leaving timing-dependent defects undiscovered. This article presents a local Canvas market simulator and a Playwright test architecture for examining delayed WebSocket updates, pixel-derived targeting, coordinate drift and invalid application state. The approach combines controlled fault injection with bounded recovery and measurable assertions. Results are drawn from the supplied project evidence, not an independently repeated experiment.

## 1. Why asynchronous interfaces need different tests
A typical browser test locates an HTML element and waits until it becomes actionable. This is useful for ordinary document-based interfaces, but a Canvas application renders many controls into a single bitmap. A tile inside that bitmap is not an individual HTML element. Its visible position can change as the browser processes incoming data and paints another frame. A successful locator operation therefore does not establish that a previously observed coordinate remains correct.

Network delay adds another source of uncertainty. A message may have been emitted by a server but not yet delivered to the browser. A delivered message may also be waiting for validation or rendering. Tests must distinguish transport readiness, application state and displayed state. Increasing a fixed sleep cannot reliably establish these conditions and can make the suite unnecessarily slow.

## 2. Local testbed architecture
The Frugal MarketStream project uses FastAPI and Uvicorn to host a synthetic market dashboard on localhost. A WebSocket streams fictional instrument updates with sequence information and balances. JavaScript validates each update before drawing the current tile on an HTML5 Canvas. The frontend includes diagnostic information for reviewing the session, but the automation discovers its interaction target from visible pixels.

Playwright launches Chromium and runs browser tests against this controlled environment. Pytest coordinates scenarios and records execution outcomes. Keeping the testbed local removes dependency on a third-party trading website, protects real customer data and allows the experiment to be repeated with known input conditions. The resulting evidence includes screenshots, JSON event records and JUnit XML reports.

## 3. Network interception and controlled delay
The browser test registers a WebSocket route before navigating to the dashboard. Incoming messages are received through the routed connection and forwarded asynchronously after a scheduled delay. The delay generator uses Fibonacci values multiplied by one second, capped at eight seconds. Its expected progression is 1, 1, 2, 3, 5, 8 and 8 seconds.

Intentional fault-injection timers serve a different purpose from fixed readiness sleeps: the former create the experimental condition, whereas the latter merely guess when a state becomes available. The test records requested and observed delivery delays. Independent scheduled forwarding can affect message ordering, so sequence validation is important. Pending asynchronous tasks must also be cleaned up when the browser closes to avoid leaking work into later tests.

The supplied unit test verifies the complete capped delay sequence. The normal browser records show the initial one-second deliveries. These records demonstrate actual interception but do not establish that every later delay was observed on the wire. A longer dedicated run would provide stronger evidence for the full network schedule.

## 4. Pixel-derived synchronization
The detector reads Canvas image data on animation frames, identifies grey loading pixels and observes an active green region. It calculates the region centroid and converts bitmap coordinates into CSS viewport coordinates using the Canvas dimensions and rendered rectangle. A deadline bounds detection so a missing target cannot suspend a test indefinitely.

This technique avoids depending on the server-provided target coordinates. It also tests what is rendered rather than assuming that a successful network request means the interface is ready. Nevertheless, colour thresholds are application-specific. Multiple regions with similar colours, anti-aliasing and changes in visual design can reduce accuracy. Region segmentation and explicit visual invariants would improve portability.

## 5. Interaction timing and circuit breaking
The test performs pointer movement, a horizontal drag of fifteen CSS pixels and a final click. Timing is recorded using the browser's monotonic performance clock. Before interacting, the automation compares fresh pixel observations and retries when the target position is unstable. Repeated mismatches trigger an OPEN circuit-breaker state, followed by a bounded HALF_OPEN recovery attempt. A stable target returns the breaker to CLOSED.

The supplied normal runs recorded 39.7, 39.3 and 38.4 milliseconds from final pixel validation to the recorded click. The drift run recorded 65.4 milliseconds. All four measurements fall inside the specified 30–100 millisecond window under this measurement definition. They do not establish a hard real-time guarantee or necessarily measure the entire interval from the original loading-to-active transition. The browser event records also contain a click after drag release, so a stronger test would distinguish gesture-generated events from the explicit confirmation and verify exactly one accepted mutation.

## 6. State validation and recovery
The frontend rejects invalid balance representations and stale sequence numbers, preserving the last valid state until another valid update is received. Recorded scenarios include fractional, string and negative balance inputs. Scientific notation deserves careful interpretation: a JSON numeric literal expressed in scientific notation can represent a valid number, whereas a string containing that notation can violate an integer-only contract. Tests should verify business-domain constraints instead of assuming that all scientific notation is malformed.

The important assertion is not simply whether an error appears. It is whether invalid data is rejected without silently changing the valid application state and whether normal processing can resume afterward.

## 7. Integration into continuous delivery
A CI pipeline could run fast deterministic unit tests first, followed by isolated browser scenarios. Each job should use pinned dependencies, a matching browser version and a fresh local server. JUnit results can summarize failures while screenshots and structured event logs preserve diagnostic context. Timing-sensitive scenarios should be reported separately from deterministic correctness checks. Repeated measurements across representative runners can reveal scheduler-dependent variability without hiding failures through unlimited retries.

The supplied dashboard-review.log reports sixteen passing tests in 41.60 seconds, with one TestClient deprecation warning, across its three applications. This is a useful regression baseline, not proof of exhaustive correctness. A release gate should also check requirement coverage, preserve failed-run artifacts and avoid treating a green summary as evidence for scenarios that were never executed.

## 8. Trade-offs and conclusion
Browser-level fault injection provides realistic evidence about frontend behavior but consumes more resources than unit testing. Pixel sampling improves independence from DOM locators at the cost of computational overhead and sensitivity to visual changes. Circuit breakers limit unsafe repeated actions but require carefully defined recovery conditions. Local simulation provides reproducibility, while cross-browser and production-like load experiments are necessary to assess generalization.

Reliable asynchronous automation depends on observable state, bounded execution, meaningful assertions and honest interpretation of measurements. The objective is not to make every test appear green. It is to discover conditions under which software becomes unreliable and produce evidence that engineers can use to improve it.

## References
- Playwright Python API documentation: https://playwright.dev/python/docs/api/class-websocketroute
- MDN Canvas getImageData: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/getImageData
- MDN requestAnimationFrame: https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame
- FastAPI WebSockets: https://fastapi.tiangolo.com/advanced/websockets/
- Project evidence: Evidence/dashboard-review.xml, final-suite.xml, normal1.json, normal2.json, normal3.json, drift.json and Q1_Canvas_Automation source files.
