# Program decision log

Record the context, alternatives, evidence, effect on existing users and conditions for reconsideration. Distinguish owner instructions, observed implementation and proposals awaiting approval. When a decision changes, append a dated entry linking the superseded entry and its PR. Preserve the earlier rationale.

## D-01 · One official repository and explicit release authority

**Owner direction · December 15, 2026.** Use [FinGuard-AI](https://github.com/jphsu168-eng/FinGuard-AI) and preserve the existing history. Work on dedicated branches and submit pull requests. The owner retains merge and production publication authority. A parallel project would split evidence, decisions and release history. The gh-pages branch is restricted to generated website assets. Revisit only with explicit owner direction.

## D-02 · Evidence and human accountability

**Owner direction · December 15, 2026.** Keep the human disposition separate from the draft. Every material finding must point to evidence, method and uncertainty. New models may provide evidence or prioritize review. They cannot close cases, decide customer eligibility or file reports. A failure to enforce this boundary blocks release. Preserve both legacy drafts and their review chains when changing schemas.

## D-03 · Retain a local, reproducible baseline

**Observed in V1.0 · Reviewed December 15, 2026.** The [architecture record](docs/ARCHITECTURE.md) explains the standard-library implementation, separate evaluation labels and browser versus SQLite journal storage. This works without paid infrastructure. The tradeoffs are a custom forest that needs independent validation, simulated identity and two review channels with no automatic synchronization. Reconsider dependencies if a local alternative improves correctness or reproducibility within the cost constraint. Compare on frozen fixtures and preserve a recovery path.

## D-04 · Keep the current comparison until new evidence supports a change

**Program recommendation · December 15, 2026.** On the [held-out sample](research/EXPERIMENT_REPORT.md), replacing the volume rule with the forest gained three true positives and added 15 false positives. Combining all triggers produced 60 alerts compared with 29 from the volume rule. A blanket switch to the forest or a claim of reduced workload would be premature.

Keep each detector visible and retain the current thresholds for reproduction. Before changing ranking policy, compare missed critical evidence and yield at equal review capacity on new held-out cases. Require a human review of errors. No scoring change is authorized by this record.

## D-05 · Verify ownership calculations before building a graph interface

**Proposed for V1.1 · December 15, 2026.** An attractive graph can conceal double counting or uncertain matches. Start with a source-linked path table and independently checked percentages. Only after the path representation is stable should a visual graph reuse it. Defer a separate graph service unless a reproducible case demonstrates a need that the local design cannot meet.

The proposed work affects data ingestion, reports, existing journals and the UI. Preserve direct-only cases and test migration, ambiguous identities and cycles. If the contract cannot preserve prior evidence, keep the existing version available and return the design for review.

## D-06 · Central coordination with three specialist centers

**Owner direction · December 15, 2026.** Program Control coordinates Issues and Industry Research, Functional Optimization and UI/UX. Each center can develop, fix and propose changes on its own branch. Program Control checks the shared contracts and release evidence. The owner retains authority over core policy changes, main merges and formal releases. Shared records are the [board](TASK_BOARD.md) and [issue register](KNOWN_ISSUES.md). No separate development repository or fourth specialist center is required.

## D-07 · Stabilize review integrity before feature expansion

**Program recommendation · December 15, 2026.** All six checks in the [issue register](KNOWN_ISSUES.md) reproduced on the V1.0 baseline. Existing automated suites passing did not establish correct behavior under these conditions. Recommend a V1.0.1 patch with an explicit negative test and a valid control for every finding. Do not silently declare a fix or use a higher model score as a substitute for trustworthy evidence.

The [KYC extension](https://github.com/jphsu168-eng/FinGuard-AI/pull/2) addresses another problem. Keep it independently reviewable, avoid a duplicate queue and test its command registration alongside the patch. This preserves a small rollback boundary. Reconsider the sequence only if new evidence changes severity or dependencies. Neither a merge nor a release has been approved here.
