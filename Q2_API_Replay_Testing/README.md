# Synthetic transaction service

Run `python -m uvicorn Q2_API_Replay_Testing.app:app --host 127.0.0.1 --port 8001`. Browse http://127.0.0.1:8001/docs for the interactive API. Run `python -m pytest Q2_API_Replay_Testing -v` for a working client example, validation checks and duplicate handling.

| Request | Outcome |
|---|---|
| GET /health | 200 with service status |
| POST /transactions | 201 with a pending ID and server timestamp in microseconds. An optional Idempotency-Key prevents repeated creation, returning 409 on reuse. |
| GET /transactions/{id} | 200 with ordered events, or 404 for an unknown ID |
| PUT /transactions/{id} | 200 settles a pending transaction once. A consumed challenge returns 409, unknown ID 404, invalid or expired signature/timestamp 401, invalid amount 422. |

REST represents each transaction with a URL. The HTTP method names the operation and the status code reports its outcome. Amount is an integer in synthetic units from 1 through 1,000,000. Errors include a JSON detail field. For a separate local client, set the same FRUGAL_DEMO_KEY in both processes before startup. Follow test_signed_lifecycle for the exact request headers and byte encoding. A lock keeps validation and settlement together, so two updates cannot settle one ID twice. Each event includes the previous digest. The integration test recomputes both entries and compares them with the returned history. Restart clears all records. Run a single worker.
