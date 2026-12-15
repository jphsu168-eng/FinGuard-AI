# Do more anomaly signals improve the review queue?

**FinGuard AI · V1.0 · December 14, 2026 · Synthetic benchmark**

The fixed volume rule gave the highest F1 score. The forest found more designated scenarios at the cost of more false alarms. In this sample, a reviewer with capacity for only 20 cases would have seen 15 positives in the combined ranking, 14 by volume ratio and 13 by forest score. A difference of one or two cases is weak evidence. Replication is needed before changing a workflow.

## Setup

The experiment uses seed 73, five source feeds and one row per customer. An independent shuffle with seed 74 assigned 600 customers to development, 200 to validation and 200 to testing. No customer spans partitions. The forest fitted unlabeled development rows. Its cutoff maximized validation F1. The other two detectors used fixed cutoffs. Test labels were reserved for reporting. The held-out set contains 27 generated scenario positives and 173 negatives.

| Detector | Alerts | TP | FP | FN | TN | Precision | Recall | F1 | AP | ROC AUC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Volume ratio | 29 | 17 | 12 | 10 | 161 | 58.6% | 63.0% | 0.607 | 0.529 | 0.860 |
| Standardized deviation | 34 | 15 | 19 | 12 | 154 | 44.1% | 55.6% | 0.492 | 0.552 | 0.877 |
| Isolation Forest | 47 | 20 | 27 | 7 | 146 | 42.6% | 74.1% | 0.541 | 0.551 | 0.889 |
| Any detector | 60 | 21 | 39 | 6 | 134 | 35.0% | 77.8% | 0.483 | — | — |

| Detector | False-positive rate | False-negative rate | Precision at 20 | Recall at 20 |
|---|---:|---:|---:|---:|
| Volume ratio | 6.9% | 37.0% | 70% | 51.9% |
| Standardized deviation | 11.0% | 44.4% | 70% | 51.9% |
| Isolation Forest | 15.6% | 25.9% | 65% | 48.1% |
| Combined ranking | 22.5% | 22.2% | 75% | 55.6% |

True positives are flagged generated positives. False positives are flagged generated negatives. Precision divides true positives by alerts. Recall divides them by all positives. F1 is their harmonic mean. False-positive and false-negative rates divide errors by actual negatives and positives respectively. AP is stepwise area under the precision-recall curve, grouping tied scores. ROC AUC counts correctly ranked positive-negative pairs with half credit for ties. At 20, precision divides top-20 positives by 20 and recall divides them by 27. The combined queue sorts by hit count and then anomaly score. Its binary alert rule is evaluated separately from the individual continuous scores.

The reference run took 48.9 ms to fit the forest and averaged 0.096 ms per customer to score in one local pass. Those timings exclude ingestion, reporting, analyst review and the overhead of starting Python. They are not service-level guarantees. See runs/demo/evaluation.json for full-precision results.

## Error review and workload

- **C-00814** had a recorded seasonal purchase and 3.13 times expected outflows. All three detectors flagged it. The generator labels it negative. An analyst would still need supporting records.
- **C-00610** was a simulated positive with 1.50 times declared outflows, 1.38 standardized units and an anomaly score of 0.458. All three missed it.
- The forest uniquely recovered four positives the volume rule missed and lost one the rule found. It introduced 18 new false alarms and avoided three others. Replacing the rule would therefore add three net detections and 15 net false positives.
- Keeping all alerts from any detector instead of volume alone would add 31 reviews for four additional positives. Of those extra reviews, 27 would be false positives. At a fixed cost per review, workload would rise. These observations do not establish faster investigations or monetary savings.

## Reproduction and next study

Run scripts/error_analysis.py against the matching run to reproduce research/test_predictions.csv. The last three columns contain outcome codes per detector. Count codes ending in P per row to form the combined queue, then rank by that count and the isolation column descending. The development queue has 167 alerts. It is separate from the 60 held-out hits.

Manual investigation, conventional LLM assistance and the full governed generative workflow are **Not Evaluated**. No human participants, independently reviewed reference cases, time savings, evidence recall, regulatory citation accuracy, human correction rate or business savings were measured. A meaningful next experiment would freeze at least 30 unseen cases and have people verify critical evidence sets, counterbalance task order and log retrievals and elapsed time. Compare time and duplicate retrievals per completed case, verified evidence found over required evidence, supported citations over reviewed citations, and unsupported material claims over all reviewed claims. Keep the same approval gate across conditions.
