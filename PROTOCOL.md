# Held-out shortlist study — prospective analysis protocol

This is a retrospective decision analysis of saved upstream benchmark errors, not fresh forecasting, retraining, validation on a new external dataset or a deployed policy test. A prospectively frozen new analysis cannot erase that the original paper already studied these datasets.

## Frozen rules
Use pinned cleaned metrics and results, sMAPE[0.5], and the upstream model taxonomy. Canonicalize only lower-case/space-and-hyphen-to-underscore as the source does. Group all frequency/horizon tasks of the same base dataset together. Average the provided finite Omega entries per base, without reading forecast errors to choose a descriptor. Report unmatched labels and every nonfinite exclusion. No alias guessing from forecast outcomes.

Use tasks whose base joins to finite Omega and models with finite nonnegative errors on every eligible task. Report this common-pool restriction and its possible coverage bias. Duplicate task/model entries stop analysis. At least10base datasets and10models required; otherwise preserve gate failure before revising prospectively.

Hold one entire base dataset out. On training datasets, rank model errors within each task (average ties), average those ranks over tasks within each base, then average over bases with equal weight. Global ranking uses all training bases. Candidate ranking uses the five training bases closest in absolute Omega distance (tie by canonicalbase). All held-out tasks/horizons remain absent from policy fitting. No tuning, inner result-driven choice or posthoc best-neighbour selection.

Policies: global rank; Omega-nearest-five rank; printed family heuristic (Omega>.5zero-shot,Omega<.4statistical+deep-learning, otherwise fullpool), with training global ranking within allowedfamily; lexicographic deterministic ordering as a neutral control; seeded pseudorandom ordering (100 fixed orderings, seed0..99; sort model names by SHA256 of UTF8 string "shortlist:{seed}:{model}"). For any family with insufficient models, fill remaining budget from global ranking and record fallback. Same common candidate pool and budgets1,3,5,10 (capped only if poolsmaller); primarybudget3.

Evaluate the best SAVED held-out error available in each shortlist, compare with full-pool best SAVED error on that task, then average task excesssMAPE within each held-out base and macro-average over bases. This is an optimistic opportunity-retention endpoint: the records do not supply a separate validation split to actually select a winner within the shortlist. Do not claim online selection performance or measured time savings. Budget is model count, not seconds or money.

Primary paired difference: nearest-five minus global excesssMAPE atbudget3. Report every held-out dataset, wins/ties/losses tolerance1e-12, and paired base-bootstrap95%percentileCI using10000resamples seed20261213. Other policies/budgets are secondary. Random control is expected average across100seeds perbase, not bestseed. No removal of losses. Equal-base and equal-task overall aggregation both reported, primaryequal-base.

Independent checker must reconstruct joins/ranks/folds/policies without calling study ranking functions and verify chosen sets and per-task values. Fresh rerun compares saved outputs. All inputs/protocol and runner/checker committed before first scoring. No policy outcomes inspected at registration. Cohort preflight is structural only. Exact score ties use model-name lexicographic ordering. Finite metric rows receive equal weight in base Omega means, matching upstream plot aggregation. Random control retains all100seed outcomes. NumPy default_rng20261213 produces10000draws of nbase indices with replacement, percentile[2.5,97.5]. No sign-selected tests.

## Application
Expose a held-out dataset, Omega, budget, selected models and per-task saved errors; show strongest control and losses rather than only favourable examples. Source-bound memo/export, no upload or recommendation of realhealth/financialuse. Originalpaper fullread and all provenance/metric-definition gaps remain visible.
