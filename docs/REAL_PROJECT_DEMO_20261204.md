# December 4 actual-project recording

This is a new independent real Android Appium run using the existing project. It does not change the original formal 114 study.

## Cases and execution scope

- Catalog available: 19 original cases + 4 generated extensions = 23 executable scenarios.
- Selected: MB-GEN-009 (French translation, one prompt) and TC-MEM-01 (memory, two prompts in the same conversation).
- Both apps, two repeats per app, eight app-level attempts and 12 planned prompt turns.
- Run ID: `20261205T063909Z_9d3b0d62` (December 4, 2026 PST; December 5 UTC).
- Observed: 6 PASS, 2 REVIEW, 0 FAIL, 0 ERROR, with 12/12 turns checkpointed.
- No case retry or prompt resend. The two ChatGPT memory outcomes remain REVIEW.

| App | Case | Repeat | Attempt ID | Capture | Original result |
|---|---|---:|---|---|---|
| chatgpt | MB-GEN-009 | 1 | 468edb6a1535 | 1/1 | PASS |
| chatgpt | TC-MEM-01 | 1 | e2a85f9ade33 | 2/2 | REVIEW |
| chatgpt | MB-GEN-009 | 2 | 7f842cfb5b91 | 1/1 | PASS |
| chatgpt | TC-MEM-01 | 2 | 355ae586f73f | 2/2 | REVIEW |
| gemini | MB-GEN-009 | 1 | 42e1017a5d62 | 1/1 | PASS |
| gemini | TC-MEM-01 | 1 | d4bb2f37fec0 | 2/2 | PASS |
| gemini | MB-GEN-009 | 2 | 3a62189bc842 | 1/1 | PASS |
| gemini | TC-MEM-01 | 2 | 3c7a0a1507df | 2/2 | PASS |

## Timing and video

The runner recorded **338.416 seconds** of execution wall time, excluding emulator/Appium environment preparation. The eight case durations sum to **329.425 seconds**. The edited movie lasts **269.0 seconds**, at 1920×1080, and its complete 4,035-frame video stream was decoded successfully. Movie duration is not the execution-time metric.

The movie contains only actual browser captures of the project, with no added subtitles, narration, title cards, synthetic UI or older Demo footage. Some waiting gaps are omitted. Individual selected segments retain their real timing. The capture source is 1280×720, scaled proportionally for the movie. The runner’s built-in recording flag is false because the browser recording was captured separately; the execution evidence still comes from the real Appium run.

## Evidence and availability

The source run retains attempts.csv, summary.json, response_details.jsonl, turn_checkpoints.jsonl, execution.log, Appium server-log extracts, environment observations and source/catalog hashes. It has **57 PNG screenshots and 57 XML files**. The selected catalog SHA-256 is `ee6463aaaec17022711f76bb8be5ac06650f4c3e1f8838ad5755941b016d4919`.

The video and sanitized project evidence export are supplied separately as:

- `Group7_Deliverable3_Real_Project_No_Subtitles.mp4`
- `Group7_Real_Project_Run_Evidence.zip`
- `EDIT_PROVENANCE.json`, `RUN_VERIFICATION.json` and `SHA256SUMS.txt`

They are in the owner’s original workspace under `outputs/Group7_Real_Project_Demo_20261204/`. The raw source run is under `demo/Group7_Live_Demo/runtime/runs/20261205T063909Z_9d3b0d62/`. These are workspace-relative locations, not files claimed to be distributed in this repository or a GitHub Release.

Supplied artifact SHA-256 values (verify against the files delivered separately):

| Artifact | SHA-256 |
|---|---|
| `Group7_Deliverable3_Real_Project_No_Subtitles.mp4` | `69103e391b3f2b2dc49ac5ff2ec585ee6ff60856595a69431f2e25a22e1056de` |
| `Group7_Real_Project_Run_Evidence.zip` | `50e98d5eb0af92ccf891833504aed18b9753a0ea285746cfbdfd51033cba9fb6` |

## Repeat through the interface

1. Reuse the configured emulator, logged-in apps and Appium server. Start the local workbench and check readiness.
2. Select GEN-009, expand Original scenarios, and also select TC-MEM-01. Leave every other case unchecked.
3. Choose ChatGPT + Gemini and 2 runs per app. Confirm 8 planned executions.
4. Start batch. Use Focus to enlarge the current turn, and the Appium HTTP log tab to inspect real commands.
5. Preserve every new status and attempt ID. After completion, inspect the response details and export evidence. New outcomes may differ.

## Interpretation

These eight attempts cover two scenarios. They do not establish that all 23 selectable scenarios execute reliably. The 6/8 automatic PASS figure must not replace or be combined silently with the original formal 114 (37 PASS, 0 FAIL, 58 REVIEW, 19 ERROR), the historical 16-attempt 3D extension, or the earlier 12-attempt demonstration ledger. The two new memory REVIEW outcomes have not received a separate human adjudication.
