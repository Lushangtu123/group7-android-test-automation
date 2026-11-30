# Sequential batch execution validation

The workbench now offers 23 executable scenarios: 19 original functional cases and four generated extensions. Users can select either group, mix individual cases, or select all. Runs per app accepts whole numbers from 1 through 100. Each new run freezes the selected catalog in queue order and records its source hashes.

## Real Android smoke test

Run ID: `20261130T010759Z_61fb1def`.

Executed on November 29, 2026 in America/Los_Angeles (November 30 UTC). The console API launched two single-turn scenarios on both signed-in Android apps, with two repetitions per app:

- `TC-FA-01`: the original Canada capital question.
- `MB-GEN-009`: the generated French translation scenario.

| App | Case | Repeat | Automatic result | Attempt ID |
| --- | --- | ---: | --- | --- |
| ChatGPT | TC-FA-01 | 1 | PASS | 32d6cdcd3d6d |
| ChatGPT | MB-GEN-009 | 1 | PASS | a3cc7310ceaa |
| ChatGPT | TC-FA-01 | 2 | PASS | 4712c4e747a5 |
| ChatGPT | MB-GEN-009 | 2 | PASS | b62199080d06 |
| Gemini | TC-FA-01 | 1 | PASS | 7412468320ae |
| Gemini | MB-GEN-009 | 1 | PASS | 579f05a1774c |
| Gemini | TC-FA-01 | 2 | PASS | cc891255f613 |
| Gemini | MB-GEN-009 | 2 | PASS | 580189eb33f4 |

Results: **8/8 recorded, 8 PASS, 0 FAIL, 0 REVIEW, 0 ERROR**, with 8/8 prompt turns captured. Execution wall time was 250.053 seconds. Recorded attempt durations totaled 240.0313 seconds. Environment startup time is excluded.

The verification checked queue order, unique attempt IDs, exact prompt/checkpoint/response correspondence, selected-catalog hashes and screenshot/XML presence. ChatGPT capture replaced the fresh clipboard sentinel and agreed with visible text on all four attempts. Gemini capture proved the current prompt and completed native response on all four attempts.

The run retained 38 screenshots, 38 XML files, CSV/JSON/JSONL results, logs, environment records and source snapshots. Raw evidence remains in the owner's local `demo/Group7_Live_Demo/runtime/runs/20261130T010759Z_61fb1def/` directory. That ignored runtime directory is not part of this public repository. This document summarizes the local verification rather than distributing the raw evidence. SHA-256 comparisons confirmed that ten pre-existing formal/demo result files remained unchanged.

Observed environment: Android 15/API 35, Appium 4.0.0, UiAutomator2 9.2.1, Appium Python Client 6.1.7, Selenium 4.52.0, ChatGPT 1.2026.314 and Gemini launcher 1.0.995038376.

This independent smoke test does not replace any original formal114 outcome. It covers two single-turn cases. It does not establish execution of all 23 scenarios or revalidate multi-turn memory and workflow collection. The new selector's event flow was checked with in-memory DOM fixtures, without a new visual browser inspection.

## Local regression checks

- 61 console tests, including mixed-catalog execution and continuing after a synthetic collection error.
- 197 engine tests.
- 12 JavaScript view-logic tests.

These local framework checks are separate from the eight real Android attempts above.

To reproduce a new batch, restart the existing local console, reload the page, select the two case IDs, choose both apps, set repeats to 2 and start the batch. Each execution saves new evidence independently.
