# Data card and dictionary

**Source** · Original, seeded synthetic generator in data.py. The project owner controls the local snapshot. No third-party dataset, real customer, employer policy or banking connection was used. Fictional names can coincide with real names. The proprietary notice permits limited evaluation. It grants no general redistribution rights.

**Reference run** · Seed 73, January through April 2026. The normalized dataset version is the SHA-256 value in runs/demo/evaluation.json. The full input feeds are in runs/demo/sources. Record keys are prefixed and unique across sources.

| Feed | Fields and interpretation | Rows |
|---|---|---:|
| customer.csv | id, name, kind, industry, rating. A pre-existing fictional risk tier. | 1,000 |
| kyc.json | id, customer, name, expected_cents, documents, explanation. Expected outflows are monthly. Explanations are statements awaiting corroboration. | 1,000 |
| account.csv | id, customer, currency. One USD account per customer. | 1,000 |
| payment.csv | id, account, day, payee, channel, cents. Positive outgoing amounts in integer cents. | 9,714 |
| ownership.json | id, customer, owner, percentage. Two direct personal interests per business, totaling 100%. | 1,432 |
| evaluation_labels.json | Customer ID mapped to a latent scenario bit. Restricted to synthetic evaluation and validation cutoff selection. | 1,000 |

The SQLite records table stores the source name, customer link, canonical original payload and digest for each row. The alerts table preserves original drafts and hashes. The events table holds imported or terminal review events. The HTML evidence map inherits the draft's retrieval time, synthetic dataset version and model version.

## Generation assumptions

Each month starts with a declared volume, a customer-specific activity factor and lognormal variation. A latent scenario draw can increase April volume, payment frequency or exposure to new payees. Legitimate seasonal purchases and renovation activity can resemble those cases. Labels are weak simulation targets. They were never checked against real outcomes or adjudicated by analysts.

The snapshot has 109 missing-document flags and 50 customer-name discrepancies. Those facts remain visible and never independently raise transaction priority. No real person is screened. Histories are short and sparse. No incoming flows, multi-account customers, layered ownership, currencies beyond USD or realistic interbank network are modeled. The generator accepts 100 to 20,000 customers. Larger runs need separate memory and usability checks.
