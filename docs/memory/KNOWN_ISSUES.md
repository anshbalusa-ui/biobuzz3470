# Known issues and investigation queue

No live incident has been reproduced. The source findings below are not claims about what caused the November 1 errors.

## Verified source findings (open)

| ID | Finding and evidence | Next check |
| --- | --- | --- |
| KI-01 | Original Modules 1, 4, and 6 are not standalone implementations in the inspected snapshot. Module 3 hands off long-form `m3_bayesian_profiles`; Module 5 loads a separate wide `team_table` plus `schedule` (cells 13, 17–18, 33). No adapter is shown. | Locate separate sources. Verify metric units, availability, and estimated ability vs match variance at the interface before claiming integration. |
| KI-02 | Module 5 scores existing predictions against results by normalized `match_id` and drops ties/unpredicted rows (cells 31–32). It does not enforce observation cutoffs or unique result IDs; duplicate result IDs can multiply scored rows. | Replay with frozen predictions and full event match keys. Assert one outcome per predicted match and report coverage and tie policy. |
| KI-03 | Module 5 casts `n_matches` via `int(...)` in `profiles_from_df` without checking that the supplied count is integral (cell 15). A numeric fractional count can be truncated. | When porting, validate counts at the boundary and test rejection rather than preserving the coercion. |
| KI-04 | Module 5 assumes upstream teleop excludes breakdown matches, but the table does not carry proof of that selection (cells 15, 33). If failed matches already reduce the input estimate and simulated losses are then applied, modeled teleop can be biased downward. | Audit the source filter and score units before adapting Module 2; compare the simulated and non-simulated loss treatment. |
| KI-05 | Original Module 3 tests rank range under chosen scenarios; Module 5's demo and confidence thresholds are not calibrated against real outcomes (cells 6–13, 15–16, 28, 31–32). | Keep the signals labeled correctly and measure calibration/coverage at a pre-match cutoff. |

## Verified event reconciliation edge (not a diagnosed bug)

[Team 3470's official Meet 1 assignments](https://ftc-events.firstinspires.org/2026/team/3470) include Q9 as a surrogate. Counting that loss as a regular result yields 3–3 instead of the [league table](https://ftc-events.firstinspires.org/2026/region/USCANO/league/EBH)'s 3–2. Preserve the assignment for provenance; apply the correct eligibility rule for the question being answered. The official snapshot also retains disqualification markings. Neither flag is a robot scoring observation.

## Reported live inaccuracy — hypotheses, not root causes

| Hypothesis | Evidence needed to resolve |
| --- | --- |
| Arithmetic, denominator, or robot-versus-alliance confusion | Recompute one disputed team aggregate from exact raw rows and rules. Compare missing versus zero, units, eligibility, and whether both robots were credited with the same alliance total. |
| Wrong team/match, missing history, duplicate batches, or stale data | Compare original input and cutoff against official station assignments, sheet revisions, chronological ordering, and expected/observed match coverage; do not impute absent scouting rows. |
| Small samples or manually selected parameters yielded overconfident ranks | Compare raw and pooled estimates, effective sample sizes and rank sensitivity at the original cutoff. Evaluate chosen settings on historical holdouts rather than on the same ranking table. |
| Recommendations were not driven by calibrated predictions | Find the exact decision inputs/outputs and check which prediction, rules, and risk quantities reached strategy. A good-looking rank table does not validate an alliance recommendation. |

Recover the original disputed input, as-of config, output, and expected result before recording a cause as verified. The source and access blockers are in [CURRENT_STATE.md](CURRENT_STATE.md).

## KI-06 — Missing tactical measurements and runtime integration

**Open, 2026-12-06.** Module 6 planner exists and passes synthetic checks. Neither the existing private photo transcription nor original V1 schema establishes close/far attributable points per minute or target-specific defensive point denial. Fallback is provisional offense, not a calibrated tactic. Collect and verify these measurements; confirm field rules, availability and roster. Historical snapshots must be frozen before match cutoff; event-order filtering alone does not prove availability. Meet 2 schedule CSV was blank, and original Module 5 adapter and live OAuth run still need verification.
