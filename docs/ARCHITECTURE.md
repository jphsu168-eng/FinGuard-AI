# Architecture and decisions

The unit of work is one monitoring alert, one synthetic customer, one USD account, one KYC record, four months of outgoing payments, optional direct owners, an immutable-by-convention assessment and a separate review journal.

| Stage | Component | Input and output |
|---|---|---|
| Ingestion | data.py | Five feeds become typed, ID-linked SQLite rows with record hashes. Duplicate IDs, broken account links, invalid amounts and incomplete month coverage fail the build. |
| Customer intelligence | profile and analyze | Parameterized retrieval by customer ID reconstructs evidence. The KYC name may disagree with the master. Both originals survive. |
| Detection | aml.py | Four monthly buckets become five behavioral features. The rule, statistical baseline and fitted trees produce distinct signals. |
| Investigation | investigation.py | A fixed workflow selects development alerts, records source IDs and generates findings from known functions. No agent or external tool is invoked. |
| Evidence and review | audit.py, console.py and ui | A second read regenerates the entire draft for equality. Browser and console enforce confirmation. The reviewer can append a correction without revising the original. |

## Decision 01 · Local execution

The machine exposed CPython 3.9.6 and 3.12.14. NumPy and pandas were present only in the bundled environment. Scikit-learn, Streamlit, pytest, Ruff, Ollama and local model weights were unavailable in the inspected runtimes. Package resolution and binding a loopback server failed in the development environment. A Python standard-library implementation and self-contained HTML keep a clean checkout runnable offline. The tree implementation needs independent comparison with a reference library in a future validation cycle.

## Decision 02 · Protect evaluation data

One customer belongs to exactly one partition. The build keeps labels separate from the feeds, model input, workbench and evidence database. The research CSV deliberately includes labels and must remain outside development inputs. The HTML contains authorized synthetic development cases only. The dataset digest covers normalized feed content. The model digest covers structure, threshold, feature names, medians, seed and sample size. Wall times, retrieval timestamps and event IDs vary by build.

## Decision 03 · Local review storage

Hash the canonical UTF-8 report bytes. Use the digest as the first parent in the review journal. Each event hashes a JSON array containing a random event ID, UTC timestamp, alert, simulated role, disposition, reviewer alias, rationale, affirmative attestation and parent digest. The report carries a separate initial workflow event and evidence inventory. Browser import into SQLite verifies the exact report and record digests, enforces the same fields, checks the existing prefix in a write transaction and rejects rewrites. Review-only changes in one interface do not update the other.

An investigator may inspect or export. Only the simulated Compliance Reviewer may attest. An Internal Auditor has read access. The role selector models permissions, without authenticating a person. Single-user operation is assumed. Audit logging covers draft creation and review actions. It does not log every read, filter or role change.

## Engineering boundary

A regenerated report detects edits against the source snapshot but shares code with its authoring function. Independent arithmetic assertions address some common-mode errors. Human judgment is still needed for source truth, ambiguous identities and recommendation quality. There is no regulator connection, filing capability, sanctions lookup, external model or autonomous action.
