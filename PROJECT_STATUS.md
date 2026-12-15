# FinGuard AI project status

**Assessment date** · December 15, 2026

**Source baseline** · [V1.0 on main at 9f0f2f8](https://github.com/jphsu168-eng/FinGuard-AI/commit/9f0f2f8c8b80c642e2b0562b2240d0f0f7cd5548)

**Recommendation** · Validate one end-to-end investigation with a person before expanding ownership analysis. No version upgrade or publication is proposed in this documentation change.

## What the evidence supports

| Area | Current evidence | Remaining limitation |
|---|---|---|
| Investigation | [Source and workflow](README.md) connect five synthetic feeds, direct ownership, transaction analysis, draft evidence and a simulated review journal. | No independent human walkthrough or measured analyst time savings. |
| Detection | [Experiment](research/EXPERIMENT_REPORT.md) covers 200 held-out customers including 27 designated positives. At 20 reviews the combined ranking found 15 positives, compared with 14 for the volume ranking. | One synthetic seed. The difference is too small to justify a superiority claim. |
| Controls | [Audit code](src/finguard/audit.py) checks role, rationale, confirmation, event ordering and hashes. | Simulated identities and local custody. No production access-control assurance. |
| Demonstration | [Deployment instructions](docs/DEPLOYMENT.md) describe a separate eight-case static build. | A prepared branch does not prove a live site. Real browser behavior remains unverified in the recorded baseline. |
| Coordination | Initial inventory found main and gh-pages, with no open Issues or PRs before this proposal. | A point-in-time inventory cannot rule out unreported work. Repeat the check before every change. |

## Work queue and technical debt

The entries below are proposed work items. They are not GitHub Issue numbers or assignments accepted by other centers. Program Control records a lead and links the corresponding Issue or PR when work starts.

| Order | Priority | Proposed lead | Work and completion evidence |
|---|---|---|---|
| 1 | P1 | Functional Optimization with UI/UX | Walk through ALT-00398 plus one conflicting or missing record. Verify source drill-down, journal export, reload behavior and a final disposition in a separate synthetic run. Record browser, version, findings and human participation. |
| 2 | P1 | Functional Optimization | Define a compatible ownership path contract before UI implementation. Include the 24% and 34% reference examples, duplicate and circular paths, ambiguous names and legacy cases in the [roadmap](docs/ROADMAP.md). |
| 3 | P1 | Model and control review | Independently check isolation depth, score ordering and cutoff handling on fixed examples. Explain expected implementation differences before making equivalence claims. Do not tune against the published holdout. |
| 4 | P2 | UI/UX | Check whether users can distinguish a browser-only decision from an imported SQLite journal. Test one export and import before proposing a synchronization layer. |
| Deferred | P3 | Program Control | Reconsider new dashboards or an additional graph service only if the existing investigation view fails a measured task. |

No P0 incident was identified in this planning review. This is not a security certification. Escalate any newly discovered data exposure, approval bypass or severe workflow failure immediately.

## Portfolio assessment

The strongest evidence for a Boston University Enterprise AI application is the combination of a reproducible data pipeline, a model comparison with unfavorable results disclosed, and a reviewer-controlled investigation. The largest credibility gap is evidence of independent human technical work. The [contribution log](docs/CONTRIBUTION_LOG.md) currently attributes implementation to Codex.

A useful next artifact is an owner-authored test for overlapping ownership paths, with a manual calculation and an explanation of one failure. Record the actual commit, test output and assistance used. Keep LLM, agent and business impact claims out of the portfolio until verified. See [curriculum alignment](docs/CURRICULUM_ALIGNMENT.md).

## Maintenance

At each accepted scope change, material finding or release review, Program Control updates the date, baseline, evidence links, blockers and next recommendation in a PR. Use the [decision log](DECISIONS.md) for rationale and the [change log](CHANGELOG.md) for delivered changes. Record real test outcomes in the relevant PR and release record. A plan alone never changes the implementation status.
