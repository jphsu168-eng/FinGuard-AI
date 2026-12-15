# FinGuard AI

**Banking KYC and AML investigations · V1.0 · Independent research prototype**

A bank investigator sees an alert for a freight company. The company declared monthly outflows of **$144,633**, yet eight April payments total **$1,016,659.83**. Which records explain the difference, how unusual is the activity, and what still needs a human decision?

FinGuard AI brings the customer file, KYC declaration, account, direct ownership and payment records into one investigation. Each finding points to the records used to produce it. An investigator can review the calculations, challenge the assessment and record a reasoned disposition. All cases are fictional.

[Run the workbench](#run-the-workbench) · [Study the experiment](research/EXPERIMENT_REPORT.md) · [Inspect the model](docs/MODEL_CARD.md) · [Review the controls](docs/SECURITY.md) · [Deployment guide](docs/DEPLOYMENT.md)

## Research question

Can banks reduce repetitive evidence gathering while preserving the accuracy, traceability and accountability of financial crime investigations?

V1.0 tests how three detection methods affect review volume and missed scenarios. It also implements a complete path from an existing alert to a recorded reviewer decision. Measuring analyst time, decision quality and real-world outcomes requires a separate human study.

## Run the workbench

Use Python 3.9 or later with SQLite support. The application uses the standard library and requires no package installation, API key, hosted database or paid subscription. Use a new output folder for each run.

```sh
git clone https://github.com/jphsu168-eng/FinGuard-AI.git
cd FinGuard-AI
python3 run.py build runs/demo --customers 1000 --seed 73
```

Open **runs/demo/FinGuard-AI.html** in a modern desktop browser. The command generates the data, trains the model and creates the interactive file locally. Generated runs are excluded from Git.

| Explore the sample | What to verify |
|---|---|
| Search for **ALT-00398** | Blue Bend Logistics 1 LLC is a fictional freight forwarder. Its customer risk tier and alert priority serve different purposes. |
| Select the April bar | Inspect the eight underlying payments and compare their sum with the KYC expectation. |
| Open **Evidence** | Follow direct ownership records, calculations and the model sensitivity explanation to their source IDs. |
| Open **Report** | Read the limitations and export the text or structured JSON draft. |
| Choose **Review case** | Switch to the simulated Compliance Reviewer. Use a fictional alias and record a rationale. A request for evidence keeps the review open. Other dispositions lock it. |
| Open **Audit** | Verify the draft digest and review history. Export the journal if you need a durable copy. |

**Static demonstration.** The [deployment branch](https://github.com/jphsu168-eng/FinGuard-AI/tree/gh-pages) packages eight synthetic cases for GitHub Pages. It uses a fixed alias and tab-scoped review events. [Deployment and verification](docs/DEPLOYMENT.md) are separate from running the full local application. No live service is assumed.

### Console review

If browser storage is unavailable, the terminal supports the same decision gate.

```sh
python3 run.py queue runs/demo
python3 run.py show runs/demo ALT-00398
python3 run.py review runs/demo ALT-00398 --role "Compliance Reviewer"
python3 run.py show runs/demo ALT-00398
```

Use one review channel per case. Offline HTML stores reviews in the browser. The console writes to SQLite. To archive a browser review, use the matching original run and replace the example path below. The HTML does not automatically read back SQLite changes.

```sh
python3 run.py import-review runs/demo /path/to/INV-00398-journal.json
```

## What the experiment found

The seeded run generated **1,000 customers**, **9,714 outgoing payments** and **1,432 direct ownership records**. It produced 167 development alerts. Training, validation and testing used separate groups of 600, 200 and 200 customers. The held-out group included 27 synthetic positive scenarios.

| Method | Alerts | True positives | False positives | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| Volume rule | 29 | 17 | 12 | 58.6% | 63.0% | 0.607 |
| Statistical deviation | 34 | 15 | 19 | 44.1% | 55.6% | 0.492 |
| Isolation Forest | 47 | 20 | 27 | 42.6% | 74.1% | 0.541 |
| Any detector fires | 60 | 21 | 39 | 35.0% | 77.8% | 0.483 |

The forest caught three more scenarios than the volume rule and added 15 false alarms. With capacity for only 20 reviews, the combined ranking surfaced 15 positives, compared with 14 for the volume ranking. A single synthetic sample provides limited evidence for choosing a policy. Anomaly scores do not measure the probability of wrongdoing.

[Experimental design and error analysis](research/EXPERIMENT_REPORT.md) · [Held-out results](research/test_predictions.csv) · [Data provenance and limitations](docs/DATA_CARD.md)

## How the system works

| Component | Responsibility |
|---|---|
| [Data integration](src/finguard/data.py) | Generate five feeds, validate keys, reconcile ownership and organize evidence in SQLite. |
| [Detection](src/finguard/aml.py) | Compute five behavioral features, fit 100 isolation trees and select a threshold using validation data. |
| [Investigation](src/finguard/investigation.py) | Derive traceable findings, preserve contradictions and regenerate the draft from source records for comparison. |
| [Workbench](src/finguard/ui) | Explore transactions and model results, inspect evidence and export reports. |
| [Review controls](src/finguard/audit.py) | Verify reviewer authority in the simulation, require an explicit decision and check the SHA-256 journal chain. |

The Python implementation includes a custom Isolation Forest. Draft narratives use deterministic templates. There is no generative model, regulatory retrieval, autonomous action or live bank connection in V1.0. Roles are simulated. Local hashes cannot authenticate a reviewer or guarantee protection from a privileged user. Never enter real customer, employer or confidential information.

## Reproduce the checks

Run these after building the local workbench. Node.js 24 is used only for JavaScript tests. The website builder requires a fresh destination.

```sh
python3 -m unittest discover -s tests -v
python3 scripts/coverage_check.py
python3 scripts/error_analysis.py runs/demo > runs/predictions.csv
node tests/review.test.js runs/demo
python3 scripts/build_demo.py site/release
node tests/demo.test.js site/release
```

The Python tests exercise data quality, model fitting, leakage checks, evidence validation and decision controls. JavaScript tests use Web Crypto and simulated document and storage objects. Browser rendering, downloads and a live Pages deployment require separate checks.

## Project record

[Task board](TASK_BOARD.md) · [Known issues and regression criteria](KNOWN_ISSUES.md) · [Coordination rules](AGENTS.md)

The V1.0 review found six reproducible issues in status display, evidence checks and input handling. The proposed V1.0.1 patch has not shipped. Check the linked records before evaluating the prototype.

[Project charter](PROJECT_CHARTER.md) · [Current status](PROJECT_STATUS.md) · [Contributing](CONTRIBUTING.md) · [Decisions](DECISIONS.md)

- [Architecture](docs/ARCHITECTURE.md) · [Data card](docs/DATA_CARD.md) · [Model card](docs/MODEL_CARD.md) · [Threat model](docs/SECURITY.md)
- [Release record](DELIVERY.md) · [Change log](CHANGELOG.md) · [Import history](docs/IMPORT.md) · [Roadmap](docs/ROADMAP.md)
- [Learning exercises](docs/LEARNING_LOG.md) · [Curriculum alignment](docs/CURRICULUM_ALIGNMENT.md) · [Contribution and AI assistance disclosure](docs/CONTRIBUTION_LOG.md)

The project owner defined the problem, constraints and acceptance criteria. Codex generated the implementation, tests and documentation. Independent human validation is pending. This project has no university or financial institution endorsement.

## Copyright and evaluation

**Copyright © 2026 jphsu168-eng. All rights reserved.** This public repository carries a [proprietary notice with limited evaluation permission](LICENSE). Academic and professional reviewers may inspect and run an unmodified copy under those terms. Commercial use, redistribution and independent hosting require permission except where applicable law or GitHub terms provide otherwise.

[github.com/jphsu168-eng/FinGuard-AI](https://github.com/jphsu168-eng/FinGuard-AI) is the sole official development repository. The main branch holds source and documentation. The gh-pages branch contains generated web assets only.
