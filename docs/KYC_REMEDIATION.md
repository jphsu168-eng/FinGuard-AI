# KYC exception queue and evidence follow-up

This offline CLI extension reads existing V1.0 synthetic runs. It checks development customers independently of transaction alerts. Rule KYC-1 compares raw names and flags any document status other than Complete. A mismatch requires review. It does not establish identity, misconduct or a risk rating.

## Reproduce

Use the README build with 1,000 customers and seed 73. Use a fresh run for the event examples. Do not enter personal information or real evidence.

```sh
python3 run.py kyc runs/demo
python3 run.py kyc runs/demo --standalone
python3 run.py kyc runs/demo --status Requested --json
python3 run.py kyc runs/demo --customer C-00023
```

The reference run has 96 distinct candidates, including 35 linked to an existing alert and 61 with no alert. The 167 AML alerts remain unchanged. Counts describe synthetic flags only. The status filter selects customers with at least one matching issue and includes their other issues for context. Each issue has its own revision, equal to its history length.

## Simulated reviewer actions

```sh
python3 run.py kyc-event runs/demo C-00023/documents request --revision 0 --role "Compliance Reviewer" --alias "Demo Analyst" --note "Request synthetic identity evidence." --confirm
python3 run.py kyc-event runs/demo C-00023/documents receive --revision 1 --role "Compliance Reviewer" --alias "Demo Analyst" --note "Record a fictional document reference." --reference SYN-DOC23 --confirm
python3 run.py kyc-event runs/demo C-00023/documents resolve --revision 2 --role "Compliance Reviewer" --alias "Demo Analyst" --note "Simulated review of the supplied reference." --confirm
python3 run.py kyc runs/demo --customer C-00023
```

Open issues permit request or escalation. Requested issues permit receipt or escalation. Received issues permit a new request, escalation or explicit human resolution. Escalated issues permit a new request. Resolved issues permit reopening. An escalation records status locally and sends no message. A reference is a simulated attestation, not an uploaded or independently verified document.

## Integration boundaries

The first successful event adds a separate SQLite kyc_history journal. The CLI verifies the split, source hashes and event chain and checks the revision under a write lock. The original snapshot stays unchanged. A decision in the AML journal cannot resolve a KYC exception. Simulated roles are not authentication. Local hashes cannot protect against database replacement or history truncation.

JSON output groups issues by customer with the optional alert, master name, KYC source ID, snapshot digest and rule version. Each issue supplies an ID, observed value, status and ordered history. Use this contract for future UI work. No changes to the HTML workbench or public demo. No holdout labels, outbound services, model retraining or paid dependencies.

Codex implemented this extension and its automated tests. Independent human validation remains pending.
