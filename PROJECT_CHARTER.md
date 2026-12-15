# FinGuard AI project charter

**AI-Powered KYC and AML Risk Assessment Platform for Banking Institutions**

An investigator who receives a transaction alert needs to reconstruct what the customer declared, what happened and what evidence is missing. FinGuard brings those records into one case so a reviewer can challenge a finding, request evidence and record a defensible decision.

## Product mandate

The project serves bank investigators, KYC and AML analysts, and compliance reviewers. Its primary research question is whether integrating fragmented evidence and explainable detection can reduce repetitive investigation work while preserving accuracy and human accountability.

The unit of delivery is one complete investigation. Start with an existing alert, reconcile the customer and ownership records, compare expected and observed activity, inspect evidence and uncertainty, prepare a report, and preserve the human disposition alongside the original assessment.

A feature belongs here when it resolves a specific investigation problem, has a measurable outcome and fits the existing workflow. Decline unrelated dashboards, generic assistants, credit decisions, real customer onboarding and autonomous filings. Propose the smallest safe alternative and state what evidence would change the recommendation.

## Measures of success

These are research targets. Report sample size, missing observations, denominators and adverse results alongside any improvement.

| Question | Measure | Target or decision rule |
|---|---|---|
| Does a reviewer save work? | Compare paired elapsed time and repeated retrieval counts against manual review on equivalent cases. Divide each reduction by its manual baseline. | Target 50% less time and 70% fewer repeated retrievals. Leave undefined when the baseline is zero or absent. |
| Is the evidence complete? | Count required evidence items found over reviewed reference items. Calculate the same ratio separately for critical items. | At least 95% on each measure. |
| Can findings be checked? | Traceable material findings over all material findings. Separately count unsupported claims and citations that substantively support the statements they accompany. | 100% traceability, at most 5% unsupported claims and at least 95% citation accuracy where applicable. |
| Does triage help at a fixed capacity? | Compare positives among the first 20 reviews, false alarms and missed scenarios on the same frozen cases. | Report tradeoffs against the volume rule. Do not promote a model solely on recall. |
| Who decides? | Count final dispositions with explicit human approval over all final dispositions. Record unauthorized successes in the defined control tests. | 100% human approval and zero successful unauthorized actions. Tests with simulated actors do not count as human observations. |

## Nonnegotiable boundaries

- Use synthetic banking records and verified public reference material only. No employer data, secrets or live banking connections. Keep added software and service costs at USD 0 without trials, payment credentials or external AI calls.
- Separate customer risk, transaction anomaly and investigation priority. State the source, method, uncertainty and limits of every material inference. Never characterize a signal as proof of wrongdoing.
- Preserve the original assessment, evidence lineage, explicit human review and audit record. Reject unsupported claims or route them to a reviewer. Do not remove core behavior without owner authorization.
- Keep implementation, interface, tests, project records and reports in American English. Communicate with the owner in Chinese. Preserve the [proprietary notice](LICENSE).

## Authority and accountability

The project owner authorizes merges to main, production publication, changes in scope and removal of core capabilities. Program Control sets priorities, reviews architecture and dependencies, records tradeoffs and recommends releases. Specialist centers implement bounded changes through [the contribution process](CONTRIBUTING.md). A center cannot approve its own release by marking a task complete.

The [official repository](https://github.com/jphsu168-eng/FinGuard-AI) is the shared record. Consult [current status](PROJECT_STATUS.md), the [roadmap](docs/ROADMAP.md), the [decision log](DECISIONS.md) and the [change log](CHANGELOG.md) before planning work.

## Academic and professional value

A strong demonstration for the Boston University Enterprise AI application follows one case from conflicting data to a reviewable decision. Show the source records, an independently checked calculation, a detector failure and the review boundary. Distinguish the owner's design and verified hands-on contributions from generated code. The [curriculum map](docs/CURRICULUM_ALIGNMENT.md) and [contribution log](docs/CONTRIBUTION_LOG.md) constrain what the portfolio can claim. No endorsement, admission outcome, bank deployment or financial benefit is implied.

## Program Control and the three specialist centers

Program Control owns strategy, prioritization, architectural decisions, conflict resolution, final quality assessment, version planning, deployment and rollback coordination. It protects intellectual property, reviews portfolio claims against verifiable contributions and tracks incremental operating costs. The owner retains authority over core governance changes, main merges and formal releases.

| Center | Accountable output | Handoff |
|---|---|---|
| Issues and Industry Research | Reproducible defects, security and regression checks, model validation, public industry evidence and competitor analysis | Send a finding with impact, source or fixture, uncertainty and a measurable improvement. Separate documented practices from product recommendations. |
| Functional Optimization | KYC and AML workflows, model development, data contracts, storage and technical implementation | Supply a versioned contract, migration and recovery plan, tests and measured changes. |
| UI/UX | Brand, interaction design, accessibility and evidence visualization | Demonstrate task completion, error states and agreement with the verified business data. |

The [task board](TASK_BOARD.md) routes work. The [finding register](KNOWN_ISSUES.md) preserves the original issue ID and evidence. Cross-center approvals must be traceable to GitHub. The presence of a proposed lead does not prove a handoff.
