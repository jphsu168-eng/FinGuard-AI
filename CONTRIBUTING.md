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

| Responsibility | Primary scope | Cross-center check |
|---|---|---|
| Program Control | The ten management documents, task allocation, architecture decisions, IP, cost, integration, quality acceptance and release or rollback planning | Confirm the owner decision before changing core policy, merging main or publishing. Preserve the prior reviewed revision. |
| Issues and Industry Research | Defect isolation and fixes, security review, tests, independent model validation, public research and competitive analysis | Attach a synthetic reproduction or dated sources, limitations and expected behavior. For a self-authored fix, identify a separate reviewer or disclose that independent review remains pending. |
| Functional Optimization | Models, databases, workflow logic, schemas and technical architecture | Propose contracts and migration tests before downstream work. Route major architecture decisions through Program Control. |
| UI/UX | Frontend behavior, accessibility, visualization and original visual design | Render the verified contract. Report data conflicts upstream and avoid independent recalculation of decisions. |

### Shared work protocol

1. Check the [task board](TASK_BOARD.md) and [known issues](KNOWN_ISSUES.md). In the relevant PR or Issue, state the task ID, center, base SHA, files and test plan. Use one editor for a shared function. Keep a fix and an unrelated enhancement in separate PRs.
2. For a conflict, stop overlapping edits, preserve both branches and compare the contract, assumptions and change order. Program Control records a recommendation and a joint test. No automatic merge is allowed.
3. Centers may update their PR evidence independently. Program Control reconciles the board, status, release notes and known issue state from actual GitHub evidence. Do not assume another chat received instructions. A proposed assignment is not an acknowledgment.
4. Before release, check the exact candidate SHA, all affected regressions, compatibility, unresolved risks, [license](LICENSE), data provenance, additional cost and rollback evidence. Link the owner's authorization for the specific action. For a site change, follow the [deployment guide](docs/DEPLOYMENT.md), verify the live URL and retain the previous verified tree. Apply any authorized rollback as an additive change and record the outcome.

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
