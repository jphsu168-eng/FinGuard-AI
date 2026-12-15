# Threat model and controls

Use the software in a private local research context with generated records only. Anyone who can edit the local files can change program logic. Anyone with the archive can read the synthetic records and research labels.

| Asset or risk | Implemented control | Evidence and remaining exposure |
|---|---|---|
| Inaccurate source joins | Reject orphan payments, duplicates, unsupported currency, missing months and unreconciled shares. Keep inconsistent names separate. | Feed tests exercise rejection paths. Exact IDs cannot resolve ambiguous real entities. |
| Label leakage | Separate labels, allowlisted numeric features and customer-level split. | Reversing every test label leaves the model and cutoff unchanged. The simulation mechanism still shapes the features. |
| Fabricated finding | Rebuild drafts from source data and compare canonical bytes before publishing. | Semantic edit test preserves citations while changing a claim and confirms rejection. Shared implementation bugs remain possible. |
| Improper disposition | Explicit reviewer role, allowlisted outcomes, confirmation, reason, locked terminal state. | Browser and Python negative tests reject other roles. No authenticated identities or enforceable organizational segregation. |
| Journal modification | SHA-256 chain, report anchor, SQLite prefix check and update/delete triggers. | Tamper and rollback tests. A local owner could rewrite the database and recompute hashes or clear storage. No external trust anchor. |
| Data exposure | No external scripts or network requests. Local JSON/text export only. User text is escaped for display. | The content policy blocks connections. Keep fictional aliases only. Exports and browser data are unencrypted. |
| Model overreach | Sensitivity, limitations, distinct customer risk and review priority, human disposition. | No model can submit or finalize a decision through an application function. A person can still over-rely on the score. |

## Operating procedure

Use a separate folder for every run. Retain journals only for the research period. After preserving required evidence, the owner should remove unneeded local copies and clear the corresponding browser storage. There is no automatic purge. If a digest fails, suspend review, preserve the affected files, compare them with the original archive and investigate before rebuilding. The research owner is responsible for any future release approval. Model validation and reviewer roles are simulations.

This version accepts no outside documents, generative model output, arbitrary tools or banking connections. Agent authorization, indirect prompt injection, regulatory retrieval and model rollback have not been tested. The workbench records draft creation and disposition history. Full interaction logging, concurrency control across browsers, real access control and operational incident handling remain future work.
