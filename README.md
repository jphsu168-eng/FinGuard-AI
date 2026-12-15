# FinGuard AI

**Evidence-grounded banking investigations | V1.0 research prototype**

A reviewer starting with a payment alert needs to reconstruct what a customer declared, what the account actually did and which records support the discrepancy. FinGuard connects five synthetic banking feeds, produces traceable findings and leaves disposition to a human reviewer.

The research question is whether combining fragmented KYC and payment evidence with anomaly detection can improve investigation efficiency, accuracy and accountability. This release measures detection on synthetic customers. Human effort and decision quality remain unmeasured.

## Try the included snapshot

1. Extract the entire archive. Open **runs/demo/FinGuard-AI.html** in a modern desktop browser. No server, network, package installation or API key is needed. Browser previews that disable JavaScript, Web Crypto or file storage may block review. The console below is an independent option.
2. Search for **ALT-00398**. Select Blue Bend Logistics 1 LLC. Compare expected monthly outflows with April. Select the April bar to see eight payments. Select a transaction ID to inspect its amount and source digest.
3. Check the KYC record, direct owners and individual findings in **Evidence**. Inspect the **Report** draft and export text or JSON. This version uses deterministic English templates and a trained anomaly detector. It has no LLM or regulatory corpus.
4. Choose **Review case**. Only the simulated Compliance Reviewer can record a decision. Use a fictional alias, explain the rationale and explicitly confirm evidence review. Request evidence leaves the review open. Acceptance, rejection, correction and escalation lock the assessment. These are simulated review actions with no external effect.
5. Inspect **Audit** and export the journal. Local browser storage can be cleared or isolated by file path. Preserve the journal before moving the file. The UI and SQLite are separate snapshots. To archive browser decisions, import the journal into its original run with the command below. Changes made in SQLite do not synchronize back into the HTML. Use one review channel per case.
6. Inspect **Models** for independent test results. The workbench displays development alerts only.

## Reproduce locally

Run from this directory with CPython 3.9+ and SQLite support. No pip installation is needed. Use a fresh output folder each time. The included snapshot was generated with the defaults, 1,000 customers and seed 73.

```sh
python3 run.py build runs/new --customers 1000 --seed 73
python3 run.py queue runs/new
python3 run.py show runs/new ALT-00398
python3 run.py review runs/new ALT-00398 --role "Compliance Reviewer"
python3 run.py show runs/new ALT-00398
```

The review command displays original evidence and waits for a human response. Use only fictional identifiers. To archive an exported HTML journal, substitute its actual path and use the folder that generated that HTML.

```sh
python3 run.py import-review runs/demo /path/to/INV-00398-journal.json
python3 run.py show runs/demo ALT-00398
```

## Verify

```sh
python3 -m unittest discover -s tests -v
python3 scripts/coverage_check.py
python3 scripts/error_analysis.py runs/demo > predictions.csv
node tests/review.test.js runs/demo
```

Node is optional and only used for the JavaScript tests. The validation environment used Node 24.22.3. The coverage helper uses CPython's internal trace line enumeration and may vary by version. It covers Python source lines only.

## What the experiment showed

The generator produced 9,714 payments and 1,432 direct ownership links. The 600 development customers yielded 167 alerts. The forest trained on development features alone. Its threshold maximized F1 on 200 validation customers. On 200 held-out customers, the forest detected 20 of 27 designated scenarios and produced 27 false positives. The fixed volume rule detected 17 with 12 false positives. The rule had higher F1. The combined queue caught 21 and produced 39 false positives. The generator labels describe scenarios, never criminality.

The release checks passed 28 Python tests on each of two interpreters and four JavaScript tests using real Web Crypto and mocked document/storage interfaces. A separate cross-runtime journal import succeeded in a test copy. Browser layout, file downloads and persistence in a real browser remain unverified. No person has completed a benchmark investigation.

## Architecture and safeguards

A Python modular monolith ingests CSV and JSON into SQLite, trains an inspectable Isolation Forest, regenerates findings from source rows for comparison, then exports a self-contained workbench. Review events chain to the original draft with SHA-256. This local role simulation provides no authenticated identity, independent custody or production authorization. Never load employer records, real personal information or confidential policies.

- [Architecture and data flow](docs/ARCHITECTURE.md)
- [Data card and dictionary](docs/DATA_CARD.md)
- [Model and risk methodology](docs/MODEL_CARD.md)
- [Controls and threat model](docs/SECURITY.md)
- [Experiment and error analysis](research/EXPERIMENT_REPORT.md)
- [Learning exercises](docs/LEARNING_LOG.md)
- [Contributions and AI disclosure](docs/CONTRIBUTION_LOG.md)
- [Curriculum alignment](docs/CURRICULUM_ALIGNMENT.md)
- [Delivery and limitations](DELIVERY.md)

The project owner supplied the banking problem, scope, constraints and acceptance criteria. Codex generated this implementation, tests and documentation. Human code authorship, review, validation and time savings have not been established. This independent prototype carries no institutional endorsement, certification or production approval.
