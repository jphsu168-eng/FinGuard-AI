# Model card and risk assessment methodology

**IF-1.0** · Experimental, unapproved, local. Intended owner is the project maintainer. No independent model validator has signed off. The sole use is ranking synthetic reviews. Prohibited uses include customer approval, sanctions decisions, misconduct attribution, case closure and regulatory filing.

## Features

| Input | Calculation | Interpretation and caveat |
|---|---|---|
| Expected volume ratio | April cents / KYC monthly cents | A stale declaration can exaggerate a change. |
| Historical volume ratio | April cents / January–March monthly mean | Sensitive to a short history. |
| Frequency ratio | April count / prior mean monthly count | A few payments can move this sharply. |
| New payee share | April cents paid to payees absent in the prior period / April total | Missing history can make regular payees appear new. |
| Top payee share | Largest April payee total / April total | Concentration may be normal for a single supplier. |

## Detectors and priority

The volume baseline fires at twice declared outflows. The statistical baseline fires at three standardized units. Its numerator is April volume less the prior monthly mean. Its denominator is the larger of the sample standard deviation and 15% of that mean. The floor limits unstable divisions. These are research choices with no regulatory standing.

The forest fits 100 random isolation trees on up to 128 distinct development rows per tree. Each internal node chooses a nonconstant feature uniformly and splits at a random point in its range. Recursion stops at a singleton, a constant subpopulation or the ceiling of log base two of the sample size. A terminal leaf with n rows contributes the exact expected correction c(n) = 2H(n−1) − 2(n−1)/n for n > 1, otherwise zero. The anomaly score is 2 raised to the negative mean corrected depth divided by c(sample size). Short isolation paths yield larger scores. No class probability is estimated.

Validation selects the largest cutoff among tied maximum F1 values. The reference cutoff is 0.5121111158. A case's sensitivity statement replaces each feature individually with its development median and reports the largest absolute change, with sign. Correlation and unrealistic combinations limit this diagnostic. It does not imply causality.

Any hit opens an alert. One hit gives Standard review priority, two Elevated and three High. Within a priority, higher forest scores come first in the workbench. These indicators depend on shared transactions and cannot be treated as independent votes. The input customer tier stays unchanged. Documentation gaps call for follow-up. A model result remains partially supported even when its numeric calculation reproduces. A customer explanation establishes that the statement exists, with its truth unverified.

## Validation limits

A single synthetic seed, short histories, a small positive class and an artificial scenario mechanism constrain generalization. No fairness, calibration, drift, real-world accuracy, production throughput or legal compliance claim is supported. Rebuilding with a different seed creates another experiment. Keep the reported holdout frozen and use a fresh evaluation sample for future design changes.
