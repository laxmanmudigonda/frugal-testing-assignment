# Recording walkthrough for the practical demonstrations

Record Q1, Q2 and Q3 separately. For each, show the output, scroll through its source directory and scripts, then show the relevant original prompts and follow-up changes from your chat. Use your own words. The links below open the workspace files for rehearsal.

## Q1 · Follow one quote from pixels to acceptance

1. Open the [gesture trace](../Evidence/canvas_interaction_integrity.json) beside the [timing report](../Evidence/canvas_interaction_timing.json). In VS Code, open the first file, split the editor, then open the second in that group. The scenario IDs match.
2. In the trace, follow ASTER frame 2. Hover and pointer-down occur at (412, 330). Drag and release occur at (427, 330). The x coordinate increases by 15 CSS pixels while y stays fixed. Drag release generates a raw click. The confirmation click produces the single accepted event for this scenario. The capture listener records click dispatch before the application finishes logging that click.
3. Point to the two timing boundaries. Final pixel validation to dispatch took 41.30 ms. First sampled active frame to the same dispatch took 59.50 ms. Both are browser-clock intervals. Acceptance was recorded 41.60 ms after final validation.
4. Open the [frame log](../Evidence/fibonacci_full_sequence.json). Compare the sixth and seventh requested delays of 8000 ms with their observed times and displayed sequence numbers. Show [the detector](../Q1_Canvas_Automation/detect.js), [route and pointer workflow](../Q1_Canvas_Automation/automation.py), [test assertions](../Q1_Canvas_Automation/test_canvas.py), and the backend and frontend files. In your prompt history, show the early-wake finding and the change to recheck the deadline.

## Q2 · Follow the transaction across two PUT requests

1. Open the [live HTTP report](../Evidence/q2_live_http_lifecycle.json). Show the 201 create, 200 settlement and 409 duplicate response. The duplicate detail says the challenge was already consumed.
2. Expand the before and after arrays. Both contain the same pending entry followed by the same settled entry for 42 synthetic units. The second entry points to the first digest. The settlement count is one. This comparison checks what happened to the ledger after the rejection.
3. Show dispatch_interval_ms. The duplicate was dispatched 150.4382 ms after the first PUT returned. The +0.4382 ms deviation is client-side; the two RTT fields measure separate request durations.
4. Walk through the [server](../Q2_API_Replay_Testing/app.py), [live fixture and assertions](../Q2_API_Replay_Testing/test_live_http.py) and [in-process tests](../Q2_API_Replay_Testing/test_transactions.py). Identify the negative control as a simulated status used to test the alert helper. Show the original prompt requesting live-server verification.

## Q3 · Show keyboard activation and the closed-root boundary

1. From the workspace root, run the command below. Open http://127.0.0.1:8002/?open, press Tab to focus the authorization button, then Enter. Show the disabled button and the updated status. Stop the server with Ctrl+C.

   ```powershell
   .\.venv\Scripts\python.exe -m http.server 8002 --bind 127.0.0.1 --directory Q3_Shadow_DOM
   ```

2. Show the [component source](../Q3_Shadow_DOM/index.html), [tests](../Q3_Shadow_DOM/test_shadow.py) and [accessibility prompt](../Q3_Shadow_DOM/accessibility_system_prompt.md). In closed mode the test observes the role in Chromium's accessibility tree. A separate fixture-owned reference is used for the activation check. The live-region assertion checks status text; native screen-reader speech was not measured.
3. Show the two Q3 outcomes in the [full regression log](../Evidence/regression-verification.log) and the relevant prompt history.
