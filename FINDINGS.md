# Does spectral similarity help retain a useful model shortlist?

## Registered retrospective result
The cohort contains27base datasets,93frequency/horizon tasks and51models from the upstream saved GIFT-Eval tables. Five nonfinite descriptor rows are omitted; kdd_cup_2018 has no finite matched Omega and is excluded. No model was removed from the common finite pool. All task variants belonging to a held-out base stay out of training. This is27dataset folds, not93independent datasets or540independent experiments.

At the primary budget of3models, nearest-five spectral ranking has macro excess saved sMAPE0.06810306261 versus0.07936280212 for training-only global ranking. Paired difference−0.01125973951, conditional paired-base bootstrap95%interval[−0.03207656553,−0.00007785702];6base wins,19ties,2losses. The upper bound is close to zero. Fold fits share training data; this resampling describes variability of these saved held-out fold differences and is not an independent external-validation guarantee.

The stronger competing paper-family heuristic has lower macro excess0.06236659985. Therefore the candidate is NOT the best tested method and has no demonstrated general improvement over the paper heuristic. At budget1 the candidate loses to global; at budget10 it also loses. All these outcomes must remain visible in the application.

## What the endpoint means
For each shortlist we inspect the best SAVED held-out error among its members. That is optimistic opportunity retention: it assumes one could identify that member. The release lacks a separate validation split for actually selecting a winner within each shortlist. No forecasting model was run, no compute/latency cost was measured, no benchmark-error reduction from retraining was achieved. Budget counts models, not seconds. Omega descriptors come from upstream aggregates, not independently recomputed live context windows. The paper already studied these datasets; this is a new prospectively frozen analysis of retrospective records, not a new untouched benchmark.

## Provenance and limits
Paper arXiv2511.08884v1 read in full; selected officialsource36515169f0e3db56f701f9530c9f236dfed9380f. RootLICENSEincludesApache2andexplicitUCLANESLBSD3notices,both retained. Cleanedresulttable is byte-identical to uncleanedresulttable; cleanedmetriclabelsaremateriallydifferent. No outcome-based alias fixes. CurrentFFTsource differs from printed Hann/DCexcludedmetric and its defaults differ from paper preprocessing; cachedscoresareused as supplied. Original GIFT-Eval forecast execution and exact raw-data preprocessing were not reproduced.

Protocol/input commit01b7942 and evaluator+independentchecker608ddce preceded first scoring. The checker reconstructs joins, pairwise ranks, training subsets, all540policy/budget/foldrows, all100random ordering outcomes and all per-task retained errors without importing evaluator functions. Primary CI is checked separately in a verification follow-up; no analysis parameters changed after viewing outcomes. Two preflight failures (wrong relative path; blank Omega conversion) were corrected before registration/scoring and recorded in COHORT_PREFLIGHT.json.
