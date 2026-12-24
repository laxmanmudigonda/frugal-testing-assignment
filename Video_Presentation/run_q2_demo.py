"""Run the Q2 recording demo without overwriting submission evidence."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import mkdtemp

root = Path(__file__).resolve().parents[1]
demo = Path(mkdtemp(prefix="Frugal-Q2-"))
shutil.copytree(root / "Q2_API_Replay_Testing", demo / "Q2_API_Replay_Testing",
                ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
(demo / "Evidence").mkdir()
print(f"Recording evidence: {demo / 'Evidence'}", flush=True)
subprocess.run([sys.executable, "-m", "pytest", "Q2_API_Replay_Testing", "-v",
                "--color=no", "--tb=short", "--junitxml=Evidence/Q2-recording.xml"],
               cwd=demo, check=True)
report = json.loads((demo / "Evidence/q2_live_http_lifecycle.json").read_text())
for field in ("create_status", "first_status", "duplicate_status", "settlements", "dispatch_interval_ms"):
    print(f"{field}: {report[field]}")
for stage in ("before", "after"):
    print(f"History {stage} duplicate request:")
    for event in report[stage]:
        print(f"  {event['state']:8} {event['amount']:4}  {event['digest']}")
