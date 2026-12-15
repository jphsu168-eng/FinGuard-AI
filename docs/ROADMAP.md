# FinGuard AI roadmap

This is the sole product roadmap. [Project status](../PROJECT_STATUS.md) records actual progress. Future versions below are proposed milestones with acceptance criteria. They carry no release dates or authorization to publish.

## Current sequence

| Stage | Priority | Outcome and acceptance evidence |
|---|---|---|
| V0.1 · Foundation | Baseline | Implemented. A seeded build generates synthetic feeds, validates them and reproduces the development data. |
| V1.0 · Alert investigation | Baseline | Implemented with automated evidence. An alert resolves to a profile, payment analysis, traceable report and simulated review journal. A human walkthrough remains outstanding. |
| V1.0.1 · Integrity patch, proposed | P1 and P2 | Reproduce, repair and independently retest [FG-001 through FG-006](../KNOWN_ISSUES.md). Preserve valid histories and behavior. Keep version metadata at V1.0 until the release is authorized. |
| V1.0.1 · Validation before expansion | P1 | Use the existing workbench to trace ALT-00398. Compare the eight April payments to KYC, check one contrary or missing record in a second case, request evidence, record a human disposition and verify the journal against the original draft. Record actual limitations. |
| V1.1 · Ownership evidence | P1 | Resolve direct and indirect ownership paths with source IDs, dates and uncertainty. Reconcile the totals independently. Retain ambiguous matches for human review. Preserve V1.0 cases, report interpretation and journal verification. |
| V1.2 · Grounded drafting | P1 | Verify applicability and revision dates of official sources before indexing. Evaluate local retrieval, citations, abstention and unsupported claims on held-out questions. Keep a functional deterministic path when inference is unavailable. |

### V1.0.1 release recommendation

1. Address the P1 queue, source and priority failures first. Use one verified status for the list and details, and one report check for console reads. Preserve the original evidence and manual approval gate.
2. Align event times in both runtimes, constrain imported ratings and handle incomplete review files without partial writes. Document any incompatible legacy record and provide a read-only recovery path.
3. Run the six negative checks with valid controls, the full existing suites and a human walkthrough. Compare the 167 baseline alerts and 200 held-out predictions with the frozen reference. Record remaining gaps and cost. Require explicit owner authorization before integration or release.
4. Keep [PR #2](https://github.com/jphsu168-eng/FinGuard-AI/pull/2) out of the patch. In a separate candidate build, verify its KYC command routing after the CLI fixes. Preserve separate KYC and AML histories. Rerun both test sets if either head changes.

For rollback, identify the last authorized revision, preserve journals, verify whether existing records are readable and test restoration in a disposable environment. Never silently restore a known integrity defect. Suspend the affected action if no safe version is available.

### V1.1 delivery order

Evaluate PR #2 as a separately scoped compatible feature after stabilization. Its proposed queue covers customers without transaction alerts. Reuse the existing output contract if accepted. Do not build another KYC queue or treat an exception as a suspicious activity finding. The principal V1.1 objective remains ownership evidence.

1. **Agree on the evidence contract.** Specify stable entity and edge IDs, ownership percentages, effective dates, provenance and verification status. Document how legacy direct ownership records map into the new representation without fabricating missing dates.
2. **Prove the arithmetic before visualization.** With synthetic holdings of 60% in an intermediary and 40% from that intermediary to a customer, the indirect interest is 24%. A separate 10% direct interest raises the total to 34% only when the two paths are distinct. Test repeated edges, cycles, missing shares, contradictory records and same-name entities. Unresolved paths must not quietly produce a verified percentage.
3. **Expose the evidence in the same investigation.** Give reviewers a path-by-path breakdown, original records and an accessible table alongside any graph. Keep unresolved identity matches separate from confirmed ownership. Verify parity across the workbench, report and export.
4. **Measure the contribution.** Compare direct-only and path-aware review on the same frozen synthetic fixtures. Report missed owners, erroneous matches, critical evidence recall and review steps. Demonstrate that existing direct-only cases and review controls still pass before recommending a release.

## Longer-term plan

| Stage | Dependency | Evidence required for a release recommendation |
|---|---|---|
| V2 · Controlled investigation workflow | Trusted retrieval and a stable evidence contract | Compare a bounded read-only tool workflow with the fixed workflow. Test step limits, timeouts, denied actions and human approval. Retain the simpler workflow if utility is unchanged. |
| V3 · Governance and assurance | A defined inventory of models, tools and data | Exercise incident handling, untrusted document controls, independent challenge cases and control failures. Keep essential protections active from V1.0 onward. |
| V4 · Model lifecycle | Versioned, reproducible artifacts and evaluation records | Demonstrate model approval, drift monitoring, recovery and rollback. Separate changing input distributions from confirmed performance degradation. |
| V5 · Research and business value | A frozen benchmark and documented human participation | Target at least 30 human-verified unseen cases. Compare manual, conventional AI-assisted and integrated review with balanced order, equal evidence access and identical human gates. Report participant counts, uncertainty, limitations and costs. |

## Prioritization and release policy

P0 safety or availability failures interrupt the sequence. P1 work advances the investigation itself. P2 work requires an observed usability or performance problem. P3 work waits until its expected contribution outweighs its maintenance cost. Use the [priority definitions](../CONTRIBUTING.md) when ownership or urgency is disputed.

Program Control proposes patch releases for compatible fixes, minor releases for compatible capabilities and major releases for changes requiring migration or a new operating model. An existing milestone name does not waive compatibility review. Record schema impact, recovery instructions and failing or skipped checks before recommending any version change. Update the [change log](../CHANGELOG.md) only with actual changes and keep unreleased work separate.
