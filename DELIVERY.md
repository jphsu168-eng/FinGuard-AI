# FinGuard AI · V1.0 delivery report

**December 14, 2026 · Independent synthetic banking research prototype**

## Acceptance

The functional path from an existing monitoring alert to a persisted reviewer disposition passed with automated test inputs. No actual human assessment or human performance trial is claimed. The release snapshot starts with 167 open development alerts and zero human events.

| Status | Work |
|---|---|
| Implemented and tested | Reproducible generation, five-source reconciliation, profile lookup, expected versus observed analysis, three detectors, priority, evidence-linked findings, console review, journal integrity and SQLite persistence. |
| Implemented with partial verification | Offline investigation workbench, drill-down, role simulation, charts, report and journal downloads. JavaScript functions passed isolated tests. The environment blocked real browser navigation to local files, so visual layout, actual downloads and reload persistence require a browser smoke test. |
| Pending human work | Independent code review, personal coding exercises, analyst case adjudication and time benchmarks. |
| Deferred | Layered ownership graph, live regulatory research, RAG, local LLM drafting, agent tools, full lifecycle governance, rollback and business value validation. |

## Delivered files

- **run.py, pyproject.toml, src/finguard/** contain the Python entry point, project configuration, data integration, detector, investigation, audit, console and offline interface modules.
- **runs/demo/** contains the standalone workbench, bank.sqlite, five input feeds, labels, model artifact and full evaluation manifest. The original offline archive includes the generated run. A source checkout recreates it with python3 run.py build runs/demo. Generated runs are ignored by Git.
- **tests/** contains Python and JavaScript checks. **scripts/** contains reproducible error analysis and Python line measurement.
- **research/** contains the test predictions and experimental case study. **docs/** contains architecture, data and model cards, controls, learning assignments, contributions and curriculum alignment.

## Results and tradeoffs

Across 1,000 synthetic customers and 9,714 payments, 109 files had document gaps and 50 had conflicting names. On 200 holdout customers, Isolation Forest increased recall from 63.0% to 74.1% relative to the volume rule. Precision fell from 58.6% to 42.6%. The combined detector produced 60 alerts and 21 true positives. The study does not establish a reduction in investigation time or cost.

Python tests passed on CPython 3.9.6 and 3.12.14, with 28 passed, zero failed and zero skipped on each interpreter. CPython trace estimated 451 of 486 executable source lines reached (92.8%). This excludes JavaScript and branch coverage. Node 24.22.3 passed four tests with zero failures and zero skips. The view test used mocked document and storage objects. The forest, Web Crypto hashes and SQLite database were real implementations. The English script check detects selected non-English scripts and cannot certify prose quality.

A separate test generated a request for evidence followed by escalation for ALT-00572 using synthetic reviewer inputs. Python imported the JavaScript journal into a disposable database copy and confirmed the locked state. The original report remained available. No live filing, real customer data or external publication was involved.

## Environment and cost

The inspected machine ran macOS 26.5.2 on an Apple M5, with 10 CPU cores, 8 GPU cores, Metal support, 16 GB unified memory and about 262 GiB free storage. The operating system reported about 51% memory free at inspection. CPU execution was sufficient. A small quantized local language model may fit, but no runtime or weights were available and suitability remains unmeasured.

The supplied application needs no paid API, service, hosted database, subscription or payment account. Added application service expense was USD 0. Existing hardware, electricity and the development environment are excluded. There is no independent billing audit.

## Next priority

Complete one human walkthrough with the supplied synthetic company, compare source amounts and record any usability or judgment discrepancies. Then implement and test multi-layer beneficial ownership with path-level evidence. Maintain the same review boundary for later model and retrieval experiments.
