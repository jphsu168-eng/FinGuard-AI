# Independent learning plan

All exercises are **open**. A passing generated test does not establish independent technical understanding. Record your own commit, reasoning, new test output and any assistance before marking an exercise complete.

## 1. Reconcile banking records

Read generate, read_feed, integrate and profile in data.py in order. Dictionaries map accounts to customers. Sets detect repeated keys and missing months. SQLite stores canonical evidence payloads with parameterized queries. Integer cents avoid accumulating binary rounding errors. The current one-account assumption rejects legitimate multiple accounts.

**Exercise** · Write a SQL query returning April amounts per customer from the payment payloads. Reconcile ALT-00398 to the original eight records. Add one failing test for repeated payment IDs and explain why silently dropping a duplicate could distort the total.

## 2. Explain an anomaly

Trace analyze, grow, path and score in aml.py. Lists hold monthly buckets and tuples represent binary branches. Uniform random feature and split choices can isolate an outlier early. The normalization makes a constant sample score 0.5. The path tests cover exact small leaves. Sparse histories, overlapping indicators and the latent generator drive uncertainty.

**Exercise** · Hand-calculate the two branches in test_exact_paths. Implement an alternative median-based historical comparison on a fresh development sample. Write a test for a zero historical spread. Freeze a new validation rule before looking at new test outcomes.

## 3. Evaluate a ranking

Read split, metrics and experiment. Sorting groups tied scores for AP and ROC area. The highest validation F1 determines one frozen threshold. The separation test changes held-out labels and compares trees and threshold. A stronger recall figure can imply more work.

**Exercise** · Recreate precision at 20 using only the exported held-out CSV. Explain why the top-20 comparison answers a different operational question from total alert volume. Do not tune against this CSV.

## 4. Bind decisions to evidence

Follow report and verify into controls.js, audit.py and console.py. A report hash anchors a list of ordered events. A state transition can add a request or lock a disposition. Both paths check roles and evidence attestation. Hashes cannot authenticate a local user. The test fixtures deliberately model unauthorized roles and changed rationales.

**Exercise** · Design a test for two journals that share an initial event but diverge later. Explain which journal SQLite should accept first and why it must reject the other. Verify the original report digest stays unchanged.

## 5. Inspect the view

Trace the embedded JSON through app.js and actions.js. The chart reads monthly totals and routes a selection to the transaction view. The reviewer confirmation produces an event with Web Crypto. Node tests use a simulated document. They cannot identify a clipped chart label or broken browser download.

**Exercise** · In a desktop browser, check the April bar, open one source, record a synthetic request, reload, inspect the journal and compare an exported report with the console. Save your own observations and any correction as a separate commit.
