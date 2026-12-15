# Working on FinGuard AI

This guide governs authorized work in [jphsu168-eng/FinGuard-AI](https://github.com/jphsu168-eng/FinGuard-AI). It does not expand the permissions in the [proprietary notice](LICENSE).

## Start with the shared record

1. Read the latest remote main commit, [agent instructions](AGENTS.md), [charter](PROJECT_CHARTER.md), [status](PROJECT_STATUS.md), [roadmap](docs/ROADMAP.md), relevant decisions, code and tests. Check local changes before switching branches. Preserve other contributors' work.
2. Search [Issues](https://github.com/jphsu168-eng/FinGuard-AI/issues) and [pull requests](https://github.com/jphsu168-eng/FinGuard-AI/pulls) for equivalent work. Compare affected files, shared data structures, test fixtures and branches. Another chat's unreported work is unknown.
3. Reuse an existing work item when possible. In its Issue or PR, record the problem, priority, lead center, base SHA, affected files, exclusions, acceptance checks and dependencies. If scopes overlap, agree on the shared interface and merge order before editing it. Report unrelated defects separately with a minimal synthetic example.
4. Start a dedicated branch from current main. Use a short descriptive name such as feature/ownership-paths or docs/program-governance. Keep gh-pages for generated deployment assets. Do not rewrite history, create another project, push directly to main or overwrite another center's work.

## Triage

| Priority | Meaning | Response |
|---|---|---|
| P0 | Data exposure, a severe correctness defect, approval bypass or core workflow outage | Stop affected releases, contain the failure and test the repair. Never post confidential evidence in a public issue. |
| P1 | Core KYC or AML functionality, evidence quality, AI capability or validation | Define a measurable acceptance case and schedule it against the next relevant milestone. |
| P2 | Usability, accessibility or performance improvement | Record the affected user task and compare behavior before and after. Escalate if the core task is blocked. |
| P3 | Optional enhancement | Defer unless a specific banking need and affordable maintenance plan are demonstrated. |

Severity depends on actual impact. A visual defect that prevents reviewing source records may be P0. A complex technology proposal with no investigation benefit can be declined altogether.

## Coordination boundaries

| Work area | Lead responsibility | Coordination required |
|---|---|---|
| Program Control | Charter, roadmap, prioritization, technical debt, decision record and release recommendations | Refer scope changes and merge or publication decisions to the owner. |
| Functional Optimization | Business rules, data reconciliation, ownership logic and case workflow | Document the report and data contract before changing fields consumed by the UI. |
| UI/UX | Navigation, accessibility, evidence presentation and interaction tests | Use approved fields and labels. Never recalculate a risk score independently in the view. |
| Model and control review | Detection logic, evaluation separation, evidence integrity and human gates | Identify a qualified reviewer for the specific change. Record when no independent reviewer is available. |

These are responsibility boundaries. They do not establish staffing or prove that anyone has accepted an assignment. Share decisions in repository records. A reviewer should be able to reconstruct the change without access to another chat.

## Validate the change

Use synthetic inputs and the [README verification commands](README.md#reproduce-the-checks). Use fresh run directories. Exercise the changed behavior, failure paths and legacy behavior. For documentation changes, check paths, internal links, language, examples and version claims. Run relevant tests and record actual passes, failures, skips and untested conditions. A simulated reviewer test cannot establish human performance.

For cross-module changes, record schema migration, old-report readability, review journal integrity, rollback and additional cost. Update [decisions](DECISIONS.md) for material architecture or control changes. Keep added service cost at USD 0. Inspect staged files and all outgoing commits for credentials, customer details, internal documents and generated records. Preserve the frozen evaluation set. Keep project text in American English.

## Submit and hand off

Open a focused PR to main. Recheck current main, overlapping work and changed paths before requesting review. If the base changes, reconcile without overwriting concurrent changes and rerun affected checks. Include these eight items in the handoff.

1. Problem and evidence.
2. Work completed and scope limits.
3. Files changed.
4. Commands, test outcomes and gaps.
5. Effects on other modules, compatibility and cost.
6. Branch, commit and PR references.
7. Remaining risks or blockers.
8. Next recommended action and responsible role.

Update the relevant project records in the same PR. Program Control reviews major architectural tradeoffs and release readiness. Only the owner can authorize a merge into main, removal of a core function or production publication. An approved merge does not separately authorize deployment. Preserve the change history and keep the previous working version recoverable.
