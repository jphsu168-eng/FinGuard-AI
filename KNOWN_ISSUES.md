# Known issues

**Verification snapshot · December 15, 2026**
Program Control checked the six reported IDs against [main at 9f0f2f8](https://github.com/jphsu168-eng/FinGuard-AI/tree/9f0f2f8c8b80c642e2b0562b2240d0f0f7cd5548). These are project IDs, separate from GitHub issue numbers. The table preserves the original priorities. All six expected behaviors failed in isolated synthetic checks. None has a verified fix in this baseline.

| ID | Priority | Finding | Status | Work item |
|---|---|---|---|---|
| FG-001 | P1 | A damaged review journal can still appear as Recorded in the queue. | Reproduced | [T-01](TASK_BOARD.md#integrity-and-validation) |
| FG-002 | P1 | Case inspection can present a report without warning when a cited source is missing. | Reproduced | [T-02](TASK_BOARD.md#integrity-and-validation) |
| FG-003 | P1 | The console queue displays a priority from a report that fails its integrity check. | Reproduced | [T-02](TASK_BOARD.md#integrity-and-validation) |
| FG-004 | P2 | Review events in reverse chronological order pass validation. | Reproduced | [T-03](TASK_BOARD.md#integrity-and-validation) |
| FG-005 | P2 | The feed importer accepts an undefined customer risk rating. | Reproduced | [T-04](TASK_BOARD.md#integrity-and-validation) |
| FG-006 | P2 | Incomplete journal input causes an unhandled command-line exception. | Reproduced | [T-05](TASK_BOARD.md#integrity-and-validation) |

## Verification record

Use a fresh seed-73 build with 1,000 customers. Keep the source run unchanged and use separate disposable fixtures for negative tests. The following observations came from temporary Python and Node checks outside the shipped test suite. The UI check used mocked document and storage objects. No real customer, live service or production browser was involved.

### FG-001 · Queue status

**Observed.** In the [queue state function](src/finguard/ui/app.js), the last action determines the label before validation. A simulated final event with an invalid digest still appeared in the Recorded filter. The [case detail](src/finguard/ui/actions.js) reported Review blocked. This establishes a misleading display, not a completed unauthorized review.

**Acceptance.** Verify before classifying. The row, status filter, count, detail and audit view must agree after selection, stale reads and reload. An invalid record must never count as completed. Verify valid pending, requested and final states too.

### FG-002 · Missing evidence

**Observed.** In a synthetic copy, the source for payment T-0003883 was missing from ALT-00398. The [show path](src/finguard/console.py) still returned success and displayed the embedded record without a gap warning. [Journal import](src/finguard/audit.py) rejected the same source mismatch.

**Acceptance.** Check cited sources on inspection and before action. Missing or changed records must give an explicit, non-actionable integrity state. Preserve the original draft for audit. A valid case must remain viewable and reviewable.

### FG-003 · Queue priority

**Observed.** A mismatched report and digest fixture for ALT-00398 displayed Standard instead of High in the [console queue](src/finguard/__main__.py). The individual show command rejected the same report. The defect concerns trust in the displayed priority, not the learned model.

**Acceptance.** Use a shared report check before exposing priority. Isolate unreadable rows without hiding unaffected cases. Test corrupt and clean cases together and compare queue and detail behavior.

### FG-004 · Event time

**Observed.** Both [Python](src/finguard/audit.py) and [JavaScript](src/finguard/ui/controls.js) accepted a correctly chained request followed by a final action dated earlier. Digest order alone does not establish event chronology.

**Acceptance.** Agree on UTC parsing, precision, equal timestamps and backwards clock handling across runtimes. Reject earlier events without a partial write. Include valid sequences and explicit treatment of legacy histories. Never silently reorder signed-off records.

### FG-005 · Rating vocabulary

**Observed.** [Feed integration](src/finguard/data.py) stored one synthetic customer with the unsupported rating UndefinedRating. Current generated categories are Standard, Elevated and High. This is an input quality concern, separate from the calculation of investigation priority.

**Acceptance.** Validate the agreed categories before persistence. Exercise each valid rating, whitespace, missing values and unknown labels. An invalid rating must not be silently mapped to a higher tier.

### FG-006 · Import errors

**Observed.** A structurally incomplete test journal raised an uncaught KeyError for the row field in the [import path](src/finguard/audit.py). The command exited with status 1. The isolated database contained zero review events afterward.

**Acceptance.** Validate structure before accessing nested fields. Return a concise English diagnostic and a nonzero exit status without a traceback or writes. Include malformed, empty, partial and valid inputs. Confirm that a subsequent valid import succeeds.

## Closure rules

The Issues and Industry Research Center records the failing baseline and a passing regression run against a named fix. Program Control checks cross-module behavior and the final main commit before closing an ID. Keep prior evidence and link the fixing PR. Reopen the same ID if the symptom recurs. Escalate confirmed unauthorized decisions, exposure or critical outages immediately. Keep sensitive details out of the public repository.
