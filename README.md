# Forecast Desk

[Open the budget desk](https://harsh23kashyap.github.io/forecast-desk/) · [Findings](FINDINGS.md) · [Protocol](PROTOCOL.md)

A held-out shortlist study extending Oliver Wang, Pengrui Quan, Kang Yang and Mani Srivastava’s _Spectral Predictability as a Fast Reliability Indicator for Time Series Forecasting Model Selection_ ([paper](https://arxiv.org/abs/2511.08884), [official repository](https://github.com/nesl/Spectral-Predictability-TS)).

On saved benchmark records covering 27 base datasets, 93 tasks and 51 models, spectral-neighbour ranking retains lower best-saved error than global training-only ranking at the registered three-model budget. It wins 6 folds, ties 19 and loses 2. The paper-inspired family rule is stronger still. The candidate also loses to global at budgets 1 and 10; there is no overall best-method claim.

This evaluates best error AVAILABLE in a shortlist. A separate validation split to select that member is unavailable. It is not a fresh forecast benchmark, an online model selector or evidence of measured compute savings. The paper already studied these datasets. See the findings for the conditional confidence interval, source-estimator differences and excluded descriptors.

## Application

The desk exposes all 540 dataset/budget/policy combinations. Compare the five policies and four budgets, inspect retained model names and their mean saved errors, inspect every task, and download JSON/CSV evidence with a device-local review memo. The random control is an expectation across 100 fixed orderings, not a single selected subset. The full-pool oracle is labelled as a held-out-outcome reference.

## Reproduce and verify

Use Python 3.14 and a virtual environment:

```sh
python -m pip install -r requirements.txt
python study/check.py
python study/check_bootstrap.py
python study/check_site.py
node --check website/app.js
python -m http.server 4537 --directory website
```

`python study/run.py` recollects deterministic analysis outputs from the saved source CSVs, writing `results/records.json` and `results/summary.json`. Run it in a separate checkout to compare with preserved recorded outputs. It does not run any forecasting model. The complete fresh run reproduced both outputs byte for byte; see [FRESH_REPRODUCTION.json](FRESH_REPRODUCTION.json).

Protocol and exact inputs were committed at `01b7942`; evaluator and independent checker at `608ddce` before first scoring. Results were committed at `6b5dd8d`. A separate scalar bootstrap verification was added after result inspection without changing the registered calculation. The 11 scientific seals are checked before release. Full selected-paper and source-path reading coverage are recorded; the entire 1,453-entry repository was not read or executed.

## Attribution and license

Input records and taxonomy come unchanged from official revision `36515169f0e3db56f701f9530c9f236dfed9380f`. The complete upstream root license includes Apache 2.0 terms and a 2025 UCLA NESL BSD 3-Clause notice; both are retained in [licenses/UPSTREAM_LICENSE](licenses/UPSTREAM_LICENSE) and on the website. [Original authors](licenses/UPSTREAM_AUTHORS). No endorsement is implied. No upstream model or processing scripts are redistributed or executed. Cached descriptors are used as supplied; the exact raw-data invocation was not verified.
