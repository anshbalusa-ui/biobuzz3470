# Experiments and historical baselines

This ledger records source settings and reported experiments separately from measured results. No historical real-data metric or unsuccessful experimental result was recovered. No notebook execution, model fitting, or backtesting was performed in the initial audit.

## B-001 — Original shared Modules 2 and 3: inspected source

- Module 2 (cells 3–5): event-local empirical Bayes with distribution-specific conjugate updates; 95% posterior intervals. Weighted sample size is capped by `min(sum(weights), Kish effective n)`. These intervals describe abilities or metric parameters, not results of a new match.
- Module 3 (cells 6–13): default decay `0.90`; compare `0.85`, `0.90`, `0.95`, and `1.00`. Sort by trusted within-event/team chronology and multiply existing quality weights by `decay ** age`. Raw baseline uses weighted observed metric summaries (no prior) and event percentiles; pooled comparison uses Module 2 posteriors with the same recency scheme.
- Balanced weights (scoring/auto/cycle/reliability/discipline): `40/20/15/15/10`; alternates `30/25/20/15/10` and `50/15/10/15/10`. Scoring uses teleop plus endgame; auto combines points and success; reliability combines breakdown and scoring consistency; discipline combines penalty points and counts. Overall score requires all components. Rank range of at least three is a sensitivity flag, not an uncertainty interval.
- **Validation:** synthetic demo and invariants exist in source. No observed real-data baseline results or fitted tuning claims.

## B-002 — November 1 standalone ranking: team-reported baseline

- Reported partial pooling: `(effective_n * team_mean + 2 * event_mean) / (effective_n + 2)`. Do not equate its effective-sample-size calculation or event statistic with B-001 without reading the standalone code.
- Reported Beta-Binomial binary estimates, approximate 90% intervals, percentile scaling, and raw-versus-pooled comparisons. Decay `0.90` by default; sensitivity used `0.85`, `0.90`, `0.95`, and `1.00`.
- Reported overall weights: scoring 40%, autonomous 20%, cycle efficiency 15%, reliability 15%, penalty discipline 10%. Subjective defense separate. Keep the exact transformations from the standalone code when recovered; equal top-level weights do not prove equivalence with B-001.
- **Validation:** synthetic self-checks are reported. V1 source, ranked outputs, real-data performance, and inclusion of live observations are unverified. Manually chosen settings are reference points, not adjudicated optima.

## B-003 — Original shared Module 5 simulator: inspected source

- Original defaults: 300 ability worlds × 300 match draws, seed `3470`, and an 80% win-probability band. The notebook toggles breakdowns on, uses kept-teleop fraction `0.0–0.6` for breakdowns, retains `0.5` of auto on route clash, and adds penalties to the opponent's score. Extra crossing routes are not populated by default; thresholds and route smoothing are assumptions. Sensitivity varies selected assumptions on one match; it does not estimate them.
- Original backtest: join a current predictions table to supplied results by normalized `match_id`, then calculate Brier score (reference `0.25` for 50/50 on decisive matches), log loss, and calibration bins, excluding ties and rows without predictions. `RESULTS_PATH` is blank by default. This does not enforce as-of inputs or check held-out score errors.
- **Validation:** source has a self-check and evaluator. No calibrated probability, score interval coverage, or prediction lift has been established.

## Planned evaluation, not results

With an approved time-stamped dataset, first reconcile disputed rows and run a chronological replay. Use simple historical means/no recency and basic match-level baselines alongside the preserved V1 and original model configurations where they predict the same target. Compare score error, Brier/log loss, reliability plots and interval coverage as applicable; show inclusion rules for ties, missing predictions, replays and disqualifications. Evaluate rank sensitivity separately. Tune shrinkage, decay, and other adjustable settings on earlier data, not on the final holdout; add later events as independent checks when available.

For each run record question, source/commit, checksum and available-at cutoffs, train/validation/test events or match ranges, parameter values/seeds, controls, inclusion rules, sample sizes, results with units, and the decision. Log failed and rejected runs with the same detail; do not infer missing values or rerun unchanged work without a reason.

## E-001 — Joint strategy synthetic decision checks (2026-12-06)

Implementation `src/alliance_strategy.py`; fixture `tests/test_alliance_strategy.py`. Ran `python -m unittest discover -s tests -v` locally in isolated module directory: 6/6 passed; CLI `--help` succeeded. Scenarios: separate close/far rates, full vs hybrid defense, penalty costs and missing/unverified metrics, pre-match cutoff and absence, duplicate rejection, unconfirmed legal ranges. Thresholds: 2 matches/10 shots/30 seconds for shooting; 2 defensive matches/30 seconds; gain >3 points/min; 4 defensive observations for full-time assignment. No real data, model fit, OAuth or predictive-accuracy claim. Git source/test blobs verified against local tested code.
