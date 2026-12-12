# Research intake — questions to resolve before registration

## Read evidence
The paper is an empirical study of spectral predictability as an inexpensive first-pass guide to forecasting-model families. It explicitly recommends subsequent validation, discusses aggregate-descriptor bias, truncates GIFT-Eval streams at4096 steps and warns about nonstationarity/exogenous dynamics/short series. It reports a high-Omega exception where statistical models win. An extension should test a decision, rather than merely redraw the existing correlation.

## Proposed substantive direction — not registered, no outcomes inspected
Evaluate whether an Omega-conditioned shortlist actually retains a strong model on an unseen dataset at a fixed model-validation budget. Compare the printed family heuristic against an unconditional shortlist learned only from other datasets, an Omega-neighbour shortlist, a seeded random shortlist and a full-pool oracle. Group all task variants from the same source dataset into one held-out unit to avoid near-duplicate leakage. Use identical coverage, metric, budgets and available-model pools for all policies. Count retained error and missed winners, not alleged GPU/time savings without measurements.

Primary design remains pending source inspection. Freeze exact dataset/model inclusion, duplicate handling, normalization, distances, neighbour count, tie breaks, budgets, metric, interval method and failure gates before computing outcomes. A retrospectively assembled paper benchmark remains retrospective even with a prospectively frozen new analysis; it is not an untouched external benchmark or a deployed-model trial.

## Application concept
A validation-budget desk: choose a held-out dataset and candidate budget, see each policy's shortlist and the actual saved errors, compare the cost proxy (number of models checked) against regret, and export a review memo. Keep the full-pool oracle visibly marked as using held-out outcomes; it must never select for the learned policies. Show cases where the candidate loses. Keep paper correlations, new policy evaluation, and unrun deployment hypotheses distinct.

## Acquisition / limits
Officialsource pinned36515169f0e3db56f701f9530c9f236dfed9380f. Fulltree1453entriesinventoried; selectedREADME/AUTHORS/LICENSE read. RootLICENSE contains Apache2 text plus2025NESL BSD3 notice. Preserve complete notices and inspect selected-file headers/subtrees before redistribution. Remaining selected script/table acquisition is live exec88925; no source execution or scoring. Do not infer completion from this draft.
