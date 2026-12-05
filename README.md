# Group 7 — Android Test Automation

Python/Appium testing of the **ChatGPT and Gemini Android apps**, with an English workbench for scenario selection, live device views, execution logs and traceable results. Developed for CMPE 187, Deliverable #3.

![Actual Gemini memory result in the current workbench](docs/images/live-workbench-20261204.png)

Actual project capture from December 4, 2026: a completed memory attempt in Focus view. The device image is labelled **last live frame**. [Screenshot provenance](docs/images/README_SCREENSHOT_PROVENANCE.json).

## What the project does

- Runs **23 selectable scenarios**: 19 original functional cases and four generated extensions, covering facts, memory, language understanding and fixed conversation flows.
- Executes selected cases sequentially on either app or both, with **1–100 repeats per app**. Each attempt starts fresh conversations and retains its own ID, captured turns and outcome.
- Shows the device view, current prompt/response and actual Python or Appium HTTP logs. **Focus** enlarges the current turn for presentation.
- Runs the Python 3D case generator and retains its output: **16 Input × Context × Output candidates**, four with executable scenarios. This is partial model coverage.
- Preserves **PASS, FAIL, REVIEW and ERROR**, with CSV/JSON/JSONL results, screenshots, XML, logs and source/environment records for each new run.

## First-time deployment (macOS / Apple silicon)

Use the [complete first-time setup guide](docs/FIRST_TIME_SETUP.md) for installation commands and configuration steps. The recorded environment uses Python 3.13, Node.js 24.22.3, JDK 21, Appium 4.0.0, UiAutomator2 9.2.1 and a Pixel 7 ARM64 emulator running Android 15 / API 35.

1. Install the host tools, Android Studio and SDK components. Create and boot a Google Play ARM64 AVD.
2. Clone this repository, create `.venv`, and install `engine/requirements-mac-installed.txt`.
3. Install the recorded Appium and UiAutomator2 versions, configure the SDK/Java environment, and resolve required Appium Doctor checks.
4. Install and log in to ChatGPT and Gemini in the emulator. Back up and adapt `engine/data/android_appium_config.local.json` to the actual device and inspected app controls.
5. Start Appium and the workbench as below. First verify GEN-009 once per app, then test multi-turn collection before expanding the batch.

The launchers start existing services; they do not install dependencies or log in. App updates can require selector changes. The setup guide has not been validated as a new clean-machine installation during this documentation update.

## Start and run a batch

After setup, open two Terminals in the repository root with the SDK/Java environment configured. Terminal 1 also needs the Appium PATH and APPIUM_HOME from the setup guide.

**Terminal 1 — Appium:**

```bash
bash "Start Appium.command"
```

**Terminal 2 — workbench:**

```bash
GROUP7_PYTHON="$PWD/.venv/bin/python" bash "Start Live Demo.command"
```

Open **http://127.0.0.1:8770** and click **Check readiness**. Select individual cases or use **Original 19**, **Generated 4** or **Select all 23**. Group buttons replace the current selection. Choose the apps and repeat count, check the planned total, then click **Start real demo** or **Start batch**.

The planned total is **selected scenarios × apps × repeats**. All 23 cases on both apps with three repeats plans 138 new attempts; it does not mean those attempts have already run. The queue runs by app, repeat, then scenario. Ordinary case errors are retained and do not discard later queued cases. **Stop run** preserves completed and partial evidence. The preview picker changes only the displayed scenario.

New files go to `runtime/runs/<run-id>/`, including the selected `execution_catalog.csv` and hashes. Inspect results by Attempt ID and use **Export evidence** for a privacy derivative. Readiness checks do not establish login, backend health or collector correctness. See the [operating guide](docs/LOCAL_DEMO_GUIDE.md) for streaming, response details and recovery behavior.

## Recorded results and limitations

Each row below is a separate execution scope. Retests and demonstrations do not replace historical outcomes.

| Scope | Attempts | PASS | FAIL | REVIEW | ERROR |
|---|---:|---:|---:|---:|---:|
| Original study: 19 cases × 2 apps × 3 rounds | 114 | 37 | 0 | 58 | 19 |
| Historical 3D extension | 16 | 12 | 0 | 1 | 3 |
| Historical live-workbench demonstrations | 12 | 12 | 0 | 0 | 0 |
| November 29 batch smoke test | 8 | 8 | 0 | 0 | 0 |
| December 4 translation + memory recording | 8 | 6 | 0 | 2 | 0 |

The original study has **114 outcome records, 95 without ERROR (83.33%)**, and **209/252 captured prompt turns**. Primary submission evidence covers 111 slots; three have separate linked coverage retests. REVIEW is excluded from automatic PASS, and ERROR does not establish a wrong model answer. Collector versions changed between rounds, so the results support descriptive reporting rather than a controlled app ranking.

Separately supplied materials record **owner-reported human agreement** for the original 58 REVIEW IDs: 54 PASS, three FAIL and one INCONCLUSIVE. This later layer leaves the original automatic rows intact; independent rater agreement was not measured. The historical pre-assessment worksheet is retained. The two REVIEW outcomes in the December 4 batch have not received a separate human adjudication.

## Actual-project Demo

The **4 min 29 s** December 4 recording shows the current project running `MB-GEN-009` (French translation) and `TC-MEM-01` (two-turn memory) on both apps, twice each: **eight outcomes, 6 PASS and 2 REVIEW, with 12/12 turns captured**. It uses existing scenarios, with no added subtitles, title cards or narration. Some waiting gaps are omitted; it is an edited recording of the same batch.

![Completed independent batch with PASS and REVIEW preserved](docs/images/batch-results-20261204.png)

The scrolled result table shows six of eight rows. All eight Attempt IDs and reproduction instructions are in the [December 4 run record](docs/REAL_PROJECT_DEMO_20261204.md); the [November 29 smoke test](docs/BATCH_EXECUTION_VALIDATION.md) is documented separately.

The new MP4 and its exported evidence ZIP are supplied separately from this repository. Their filenames, hashes and local evidence locations are described in the run record. They are not presented as downloadable GitHub assets. This eight-attempt batch does not validate every selectable scenario.

## Evidence and source map

- [Original case catalog](engine/data/test_cases.csv), [generated scenarios](engine/data/model_based_extension.csv) and [3D traceability](reference/documents/3D_MODEL_TRACEABILITY.csv).
- [Three formal rounds](evidence/formal/runs): attempt rows, captured response details, checkpoints, logs and environment records. This repository retains selected visuals, not all raw screenshots/XML.
- [Formal statistics](evidence/formal/statistics/full114_statistics.json), [repeatability](evidence/formal/statistics/repeated_case_stability.csv) and [source/batch mapping](evidence/formal/BATCH_SOURCE_VERSION_MAP.csv).
- [Historical pre-assessment worksheet](reference/documents/HUMAN_REVIEW_WORKSHEET.csv), [execution costs](evidence/formal/statistics/execution_costs.json) and [engine complexity](reference/complexity.json).
- [Historical demo ledger](evidence/LIVE_DEMO_LEDGER.csv) and [archive mapping](evidence/SOURCE_ARCHIVE_MAPPING.json).

Original evidence and earlier source snapshots remain unchanged. New runtime files, credentials, browser profiles and installed environments are excluded from Git. A matching checksum verifies file integrity, not answer correctness.

## Local verification

From the repository root, use the project Python environment:

```bash
.venv/bin/python -m unittest discover -s tests -v
PYTHONPATH=engine .venv/bin/python -m unittest discover -s engine/tests
node --test tests/view_logic.test.mjs
```

These are local framework checks, not real Android attempts. GitHub Actions also checks console formatting and the checksum manifest. On an unmodified checkout, verify file integrity with:

```bash
shasum -a 256 -c --quiet MANIFEST.sha256
```

Adapting the tracked device configuration changes its hash; preserve the original and record local changes instead of treating a mismatch as a verified original checkout. Use the [operating guide](docs/LOCAL_DEMO_GUIDE.md) for further execution details.
