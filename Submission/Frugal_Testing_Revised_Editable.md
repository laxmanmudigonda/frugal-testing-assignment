# Frugal Testing | AI-Native Software Engineer Intern

Laxman Mudigonda | GITAM (Deemed to be University), Hyderabad

Roll number: 2023005703

Review copy — candidate confirmations, recordings, screenshots and sharing links remain pending.


# Section 0 — Pre-Evaluation Disclosures & Alignment

1. Consent to sign a 30-month bond including a 12-month internship: [CONFIRM YES OR NO].
2. Comfort with the bond: [CONFIRM AFTER REVIEWING TERMS].
3. Stipend and CTC details received: [ENTER ACTUAL COMMUNICATED TERMS].
4. Willingness to relocate to Gachibowli, Hyderabad: [CONFIRM].
5. Motivation: My backend internship and distributed systems projects made me interested in building reliable software and validating its behavior. I want to use AI to accelerate implementation while retaining responsibility for design, testing and debugging. This role aligns with my interest in asynchronous systems, automation and measurable software quality.
6. Why Frugal Testing: I am interested in an engineering environment where quality is integrated into development rather than treated as a final check. The assignment combines API testing, browser automation, fault handling and AI-assisted engineering, which aligns with my project experience and the skills I want to develop.


# Section A — Practical Anti-AI Engineering & Automation

Recorded regression: 16 passed, 1 Starlette TestClient deprecation warning, 41.60 seconds (Evidence/dashboard-review.log and dashboard-review.xml). Results are from the supplied workspace, not a new independent run.

## Q1. Dynamic HTML5 Canvas State Drifts & Asynchronous Race Interceptions
Google Drive Folder Link: [INSERT Q1 FOLDER URL]

Implemented a local FastAPI/WebSocket Canvas dashboard with browser-side delay scheduling, animation-frame pixel detection, dynamic coordinates, timed pointer actions, bounded circuit-breaker recovery and invalid-state rejection. Eleven Q1 tests passed in the recorded dashboard review. The full capped delay sequence is unit-tested; the supplied browser logs demonstrate initial delays, not the entire progression. Timing is measured from final pixel validation.

## Q2. Cryptographic Replay Testing, Stateful Nonces & Hash-Chain API Chaining
Google Drive Folder Link: [INSERT Q2 FOLDER URL]

Implemented a local synthetic transaction service with dynamic identifiers, HMAC-SHA512 validation, single-use challenges, atomic settlement and hash-linked events. Three Q2 tests passed in the recorded review. The earlier in-process replay test recorded HTTP 409 at 150.512 ms after the initial response; the separate loopback smoke test is not a full signed lifecycle test. The alert test uses a simulated successful duplicate response.

## Q3. Sealed Closed-Boundary Shadow DOM Pathfinding & Accessibility Tree Refactoring
Google Drive Folder Link: [INSERT Q3 FOLDER URL]

Implemented nested Web Components with randomized classes, open and closed roots, Chromium accessibility inspection and keyboard activation. Two Q3 tests passed in the recorded review. Ordinary traversal cannot access closed roots; the local fixture provides a controlled comparison. Native OS accessibility and cross-browser behavior remain unverified.


# Section B — Core Competencies, AI Reasoning & Scenarios


## Q4. Architectural Critique: Cascading Drift in Multi-Agent Synthesis Pipelines

If A accidentally accepts a negative debit, B can snapshot the increased balance as expected. C then rewards agreement between two artifacts descended from the same mistake. A different model reading the same implementation still inherits that oracle. Freeze independently reviewed requirements with the build. Run contract tests and conservation invariants in a gate the agents cannot edit. Seed an independent mutation that reverses the debit sign and verify that the suite fails. Require review when a specification changes alongside the implementation.


## Q5. Garbage Collection Leaks & Microtask Loop Starvation

Descriptor 12 overflowed, a promise rejected, 68,240 closures remained unresolved and compaction recurred every 12 ms at 98.4% heap use. These observations fit a producer outpacing its consumer. Retained callbacks can keep buffers reachable while microtasks delay socket processing. The log does not establish which object retained them. Compare heap dominators before load, at saturation and after drain. Correlate retained bytes, queue depth, event-loop delay and throughput. Bound outstanding work, handle rejection and honor stream backpressure. Low-concurrency UI runs can finish before the queue grows.


## Q6. AI Code Safety Review & Prompt Engineering Mitigation

All three interpolated values enter SQL syntax. Binding parameters alone still lets a caller choose another tenant. Derive tenant identity from the authenticated session, authorize the metric, validate the date, select only required columns and cap rows. Return the connection to its pool on every path. Developer prompt: Generate a read-only query with driver-bound values, a server-derived tenant predicate and least-privilege credentials. Use context-managed resources, bounded pagination and redacted error handling. If authentication context is missing, stop. Return JSON containing query_template, bound_parameter_sources, authorization_check, cleanup and tests for isolation.


## Q7. Flaky Test Code Review & Clock-Drift Desynchronization

A 15-second timer measures elapsed scheduler time. CPU contention on a shared VM, a delayed event loop or replication lag can leave the ledger pending when it fires. Reloading also discards evidence. Keep the committed transaction ID, wait for its durable UI state under a deadline and capture diagnostics on timeout. For a fixture with transaction-specific rows:

```js
const row = page.getByTestId(transactionId);
await expect(row.getByRole('status')).toHaveText('Committed', {timeout: 30000});
await row.getByRole('button', {name: 'Confirm'}).click();
```
A bounded assertion exposes a missed deadline even if replication eventually succeeds.


## Q8. Systems Concurrency & Connection Pool Leak Mechanics

A 30-second Hikari acquisition timeout identifies the waiter. With 200 runners, graph active, idle and pending connections alongside acquisition p95/p99 and checkout duration. Sample database lock waits and blocker IDs during the spike. A few long queries with high execution time and low lock wait suggest query-plan work. Long idle transactions after requests finish suggest missing returns. Take several thread dumps: blocked borrowers, workers holding locks and runnable workers competing for saturated cores imply different fixes. Compare runnable threads per core, context switches and CPU utilization before adjusting limits. Cap concurrency and rerun identical load.


## Q9. Operational Ambiguity: Headless CSS Layout Tree Thread Collapses

A DOM assertion can pass when a CSS-in-JS bundle hides the root or gives it zero height. Run a cold production build in headless Chromium with matching viewport, fonts and resource loading. Capture console and stylesheet errors. Assert that a meaningful heading occupies painted viewport space and that the primary action works. Compare a screenshot to a reviewed baseline and sample content-region pixels to detect uniform output. A colored background can pass a global nonblank check. Collect layout and paint traces for the first divergent frame.


## Q10. Next-Generation Agentic Loops: Autonomous Multi-Branch Cascading Loops

Place each job in an ephemeral sandbox with scoped branch writes. Give its supervisor a hard branch quota, elapsed-time limit, compute and token budgets, and a bounded retry count. Record patch hashes, failure signatures, branch rate, spend and unsuccessful iterations in an external audit log. Repeating the same patch and failure stops the job even before budget exhaustion. Require human review to expand scope or merge. An independent kill switch revokes credentials and terminates queued workers so a runaway job cannot approve its own restart.


## Q11. AST-Driven Test Selection Frameworks & Contextual Path Dependency Mapping

Resolve changed AST nodes to symbols, traverse reverse caller and dependency edges and join the resulting symbols to recent per-test coverage. Include consumer contracts for changed exported schemas plus a mandatory critical suite. Dynamic dispatch, configuration changes, stale coverage and unknown edges widen selection to the component or full suite. Across 150 daily PRs, shard selected integration tests by historical duration. Run all 4,000 periodically and compare misses against selection decisions. Record the reason for every selected suite and expand fallback rules after a miss.


## Q12. Self-Healing Testing Engines: Graph-Based Structural Neighbor Analysis

Veto candidates whose action is destructive, permission differs, control is disabled or expected role changes. For remaining candidates, score accessible purpose (0.4), labeled group and neighbor graph (0.35), state (0.15) and normalized Levenshtein similarity (0.1). As an initial policy, require 0.90 confidence and a 0.15 margin over the runner-up. Calibrate these thresholds against reviewed historical changes. Abstain when ambiguous and record the candidate evidence. A missing Save button beside Delete must stop execution even if both occupy the same layout slot.


## Q13. Model Context Protocol (MCP) Sandboxing: Zero-Trust Schema Configurations

Replace unrestricted terminal execution with an authorized log-reader tool:

```json
{
  "name": "read_log_tail",
  "input_schema": {
    "type": "object",
    "properties": {
      "log": {"enum": ["worker", "gateway"]},
      "lines": {"type": "integer", "minimum": 1,
                "maximum": 150, "default": 150}
    },
    "required": ["log"],
    "additionalProperties": false
  }
}
```
Authorize callers and map identifiers to preopened, read-only regular files inside `/var/log/frugal/` (example approved directory). Reject links, reparse points and file-identity changes; bound output bytes and read only the trailing requested lines. No input reaches a shell or path resolver, preventing command chaining, pipes and subshells. Enforce read-only permissions and audit outcomes independently of schema validation.


## Q14. Systems Scalability: Asynchronous Log Ingestion Topographies for Enterprise Triage

35,000 arrivals in 30 seconds average 1,167 per second. Size ingress against peak bytes per second and payload limits. Compress logs, store binary screenshots by digest and enqueue object references through a durable outbox. Acknowledge after durable persistence. Use request IDs and unique constraints so retries converge. Bounded workers pull batches, lease database connections briefly and checkpoint completed work. Limit LLM tokens with a shared bucket and back off on throttling. Route exhausted retries to a dead-letter queue with retained payloads. Monitor oldest message age and free capacity. Reject before acknowledgment when storage reaches its reserve.


## Q15. Distributed Tracing & Cascade Failures

Gateway span 1 failed at 2,150 ms. Its children were TokenService span 2 (OK, 12 ms) and LedgerEngine span 3 (ERROR, 2,138 ms). Under span 3, AccountService span 4 succeeded in 95 ms. LedgerDB span 5 spent 2,043 ms waiting to debit account 92 and timed out. Propagate trace context across calls: one trace ID groups the request and parent span IDs preserve causality. Ask the database team for the blocking transaction, transaction age, plan and indexed row access. Shorten lock ownership, standardize acquisition order and retain atomic conditional updates. Evaluate isolation changes against consistency requirements. Retry transient conflicts only with idempotency and a bounded budget.


## Q16. Cognitive Prompt Critiques: Halting Context Contraction in Refinement Cycles

Incremental prompts fragmented the input grammar and left success undefined. Supply the whole contract: “Parse records beginning with an ISO 8601 timestamp followed by JSON. Recognize an offset or Z. Use a streaming JSON decoder for balanced objects, multiline arrays and escaped quotes. Preserve the timestamp and decoded value. Emit line number and error for malformed records, then resume at a verified record boundary. Never silently drop a record.” Acceptance examples: `2026-01-01T00:00:00Z {"a":[[1]]}` yields nested arrays; splitting after the colon preserves the same value. An unterminated string followed by another valid record yields one error and one success. A regex may locate candidate timestamps. A parser owns nesting.


## Q17. Quality Engineering Blueprint

Allocate 25% to unit tests for unit conversion, ordering and deduplication. Put 20% into security tests for tenant access, audit trails and protected-data handling. Assign 15% to consumer contracts for wearable schema evolution, 20% to API workflows for durable acknowledgment and recovery, 5% to visual regression for clinically meaningful labels and 15% to load tests for burst ingestion and drain time. Use synthetic records, reconcile accepted IDs against stored events and measure data freshness under load. Evaluate operational access and retention controls separately during compliance review.


## Q18. OpenAPI Specification Boundary Exploitation

Require one UUID X-Idempotency-Key. Accept absent targetRegion or us-east-1, ap-south-1 and eu-central-1. Reject ambiguous duplicate parameters. Require tenantId (integer 1000–999999), transactionAmount (number 0.01–50000.00) and metadataPayload (object). Cover endpoints and values immediately outside each range. Reject coercion and extra top-level fields. Optional accountPasscode accepts four to eight uppercase ASCII letters or digits. NestedMetaTag allows tagName up to 32 characters and recursive childTag. Depth and byte limits require explicit service policy because the schema supplies neither. Verify controlled 4xx responses, bounded work and zero ledger changes on rejection. Verify an identical accepted request with the same key produces one mutation.


## Q19. Automated Quality Release Sign-Off Gates

Join signed coverage, integration history, scan findings and open defects by candidate commit and image digest. Fail closed on missing evidence, a critical open defect, an unmitigated release-blocking finding or a failed critical journey. Apply risk-weighted thresholds to changed-branch coverage and recent flakiness after these vetoes. Record inputs, policy revision, decision and owner of any expiring exception. Promote a passing image to canary. Roll back to the previous verified digest when the error-budget burn or critical journey threshold is breached.


## Q20. Closed-Loop Observability: Adaptive Production-Driven Stress Testing

Aggregate sanitized production route traffic, error rate and latency by deployment and dependency. Map high-volume or regressing edges to staging workloads and UI journeys. Scale isolated runners within a fixed resource budget. Replay synthetic traffic with the observed mix and inject bounded delays into the mapped staging channel. Stop when saturation or error limits trip. Compare baseline and stressed traces for the same build. Feed confirmed regressions into CI prioritization and expire temporary weights after traffic normalizes. Never copy customer payloads into test fixtures.


# Behavioral & Fit Evaluation

Situation A — Undocumented Legacy Crash: [SELECT i OR ii]

Situation B — Autonomous AI Agent Alignment Conflicts: [SELECT i OR ii]

Situation C — Technical Ambiguity vs. Speed to Market: [SELECT i OR ii]

Situation D — Code-Coverage Metric Divergence: [SELECT i OR ii]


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


# Q22. Profile & Technical Portfolio Compilation


[LinkedIn](https://www.linkedin.com/in/laxman-mudigonda-526877302) | [GitHub](https://github.com/laxmanmudigonda) | [Personal portfolio](https://laxmanmudigonda.github.io/)

Tailored resume: attached on the following page of the PDF.

## Featured projects

- [QueueMaster](https://github.com/laxmanmudigonda/Queue-Master) uses expiring worker leases to recover abandoned jobs. The repository includes Pytest checks for worker behavior.
- [HookRelay](https://github.com/laxmanmudigonda/Hook-Relay) records webhook events and their pending deliveries in one database transaction. Workers support retries and dead-letter handling.
- [EventLens](https://github.com/laxmanmudigonda/Event-Lens) streams logs through Kafka into OpenSearch. Indexing by event ID handles repeated messages. The project includes JUnit tests and end-to-end scripts.


Resume public PDF download link: [INSERT PUBLIC URL]

Social engagement screenshots: [INSERT GENUINE SCREENSHOTS FOR REQUESTED CHANNELS]

Additional project: [OpsPilot](https://github.com/laxmanmudigonda/OpsPilot) — incident workflows, monitoring, signed webhook processing and automated tests.


# Q23. Video Evaluation Presentation

Google Drive Video CV Link: [INSERT PUBLIC VIDEO LINK]
