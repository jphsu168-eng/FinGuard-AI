# FinGuard AI task board

**Planning snapshot · December 15, 2026**
[Project status](PROJECT_STATUS.md) · [Known issues](KNOWN_ISSUES.md) · [Release sequence](docs/ROADMAP.md) · [Coordination rules](CONTRIBUTING.md)

Program Control maintains this single board. The lead column identifies routing responsibility. A proposed lead has not necessarily accepted a task. Only a linked branch, PR or recorded acknowledgment establishes active work. The task IDs are internal references. GitHub PR numbers have a separate namespace.

## Integrity and validation

| ID | Priority | State | Lead | Scope and completion evidence |
|---|---|---|---|---|
| T-01 | P1 | Ready | UI/UX | FG-001. Make the queue, filters and detail agree on verified review state. Coordinate the result contract with T-03 before changing shared controls. |
| T-02 | P1 | Ready | Issues and Industry Research | FG-002 and FG-003. Align console inspection and queue integrity checks. Reuse one source verifier. Coordinate the command entry point with T-06. |
| T-03 | P2 | Ready | Issues and Industry Research | FG-004. Agree with UI/UX on timestamp handling, then compare the same journal fixtures in both runtimes. |
| T-04 | P2 | Ready | Functional Optimization | FG-005. Validate the current rating vocabulary at ingestion. Preserve valid seed-73 data and AML results. |
| T-05 | P2 | Sequenced | Issues and Industry Research | FG-006. Coordinate with T-02 and T-06 before editing the import dispatcher. Confirm clean failure and zero partial writes. |
| T-07 | P1 | Waiting for fixes | Program Control | Verify all six [closure criteria](KNOWN_ISSUES.md) on the proposed patch. Arrange a real user walkthrough with UI/UX. Record distinct results for automated, browser and human checks. |

## Product and research

| ID | Priority | State | Lead | Scope and completion evidence |
|---|---|---|---|---|
| T-06 | P1 | [PR #2 open](https://github.com/jphsu168-eng/FinGuard-AI/pull/2) | Functional Optimization | One standalone KYC exception queue and follow-up journal. Reuse its JSON schema. Test KYC versus AML separation, valid revisions and legacy runs after the CLI fixes. No UI or deployment is implied. |
| T-08 | P1 | Proposed | Functional Optimization | V1.1 ownership path contract and independent calculations. Provide the 24% indirect and 34% combined examples, cyclic and ambiguous cases, and a legacy evidence migration test. |
| T-09 | P2 | Waiting for contract | UI/UX | Design evidence drill-down from the agreed ownership and KYC fields. Give unresolved cases an accessible text alternative. Do not create a second scoring or queue engine. |
| T-10 | P1 | Proposed | Issues and Industry Research | Validate the custom forest on independently computed examples. Report missed scenarios and workload at equal review capacity. Preserve the published holdout. |
| T-11 | P2 | Proposed | Issues and Industry Research | Compare one documented banking workflow with the current KYC follow-up process. Cite public sources, dates, applicability, evidence gaps and one measurable improvement. Use no protected assets or confidential information. |
| T-12 | P1 | [PR #1 open](https://github.com/jphsu168-eng/FinGuard-AI/pull/1) | Program Control | Review the ten shared documents, priorities, overlap and owner approvals. Keep this proposal separate from application changes. |
| T-13 | P2 | Proposed | Program Control | Prepare a portfolio case study from an independently checked calculation, error analysis and honest attribution. Record human work only with evidence. |
| T-14 | P3 | Deferred | Program Control | Additional dashboards and infrastructure require a measured investigation benefit and an incremental cost of USD 0. |

## Handoffs

- **Ready** means the defect has evidence and an acceptance test. **Proposed** means a scope has been suggested. **Sequenced** and **Waiting** identify dependencies. An open PR is a candidate for review. No row here certifies completion.
- Claim work by linking a branch or PR, base SHA and intended paths to its task ID. If a second center needs the same function, agree on one editor and publish the interface and test expectations before coding. Keep isolated fixes available even when a feature PR is delayed.
- Program Control reconciles the board with GitHub before a handoff. Move to accepted only after relevant checks, named review evidence and owner-authorized integration. Record deployment separately. Restore a failed item to active review with its original ID.
