# Running the technical submission

Use Windows PowerShell and Python 3.12. Start in this directory, with Q1_Canvas_Automation, Q2_API_Replay_Testing, Q3_Shadow_DOM and Evidence as siblings. The tests import modules by those folder names. Several tests write paths relative to the current directory; Q1 also saves screenshots relative to its source.

## Reproduce the run

Work on a **copy of this package** to preserve the included evidence. From the package root in the original workspace, the existing environment can run the suite directly.

```powershell
$env:PYTHONDONTWRITEBYTECODE = '1'
..\.venv\Scripts\python.exe -m pytest -p no:cacheprovider -v --durations=16 --junitxml=Evidence/reviewer.xml
```

For a standalone copy, create a virtual environment outside the package. Supply an offline wheel directory containing the pinned Windows packages and the Chromium binaries matching the pinned Playwright version. Set PLAYWRIGHT_BROWSERS_PATH if the browser cache is in a custom location. Replace C:\wheels with the local wheel directory.

```powershell
py -3.12 -m venv ..\frugal-env
..\frugal-env\Scripts\python.exe -m pip install --no-index --find-links C:\wheels -r requirements.txt
..\frugal-env\Scripts\python.exe -m pip check
..\frugal-env\Scripts\python.exe -m pytest -v --junitxml=Evidence/reviewer.xml
```

Choose one folder name as a pytest argument to run only that practical. The README inside each folder provides launch commands. Use the selected environment's Python executable for those commands. When transferring a single practical, retain the named Q folder beneath a parent containing the top-level requirements.txt and Evidence folder. Run from that parent. Each nested requirements file references the parent lock.

Evidence/technical-audit.log and technical-audit.xml record the complete package regression. Scenario JSON and screenshots were produced by that run. Historical dashboard-review and api-loopback reports are included for comparison. The test suite writes fixed scenario filenames on subsequent runs.

## Extended verification

The 19-case regression is recorded in [the latest log](Evidence/regression-verification.log). The two Q1 checks and the live Q2 test are documented in their practical READMEs. The earlier 16-case run remains in technical-audit.log.
