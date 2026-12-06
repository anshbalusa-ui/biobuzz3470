# Decisions

## D-001 — Preserve both reference implementations

**Accepted.** Keep the original module boundaries and November 1 ranking approach identifiable. Use audited source, original attribution, and distinct baseline labels; port working code at reviewed interfaces instead of rewriting from the V1 summary. A single all-new model would lose reproducibility and ignore original Module 5. Treat `team_table` and the proposed strategy view as contracts to verify, not as existing pipeline connections. Evidence: [original source audit](PROJECT_CONTEXT.md) and [baseline ledger](EXPERIMENTS.md).

## D-002 — Partition evidence by source and granularity

**Accepted.** Separate official schedules/results, verified robot observations, unverified claims, and synthetic fixtures. Use official assignments/results for reconciliation and match-level evaluation. November 1 ranking inputs remain verified in-game robot observations; subjective defense is separate. Mixing sources would mistake alliance output for individual output or reward pregame claims. Record why a row was quarantined instead of silently dropping it or filling missing fields with zeros. Evidence: [official source and scouting gaps](DATA_REGISTRY.md).

## D-003 — Identify matches by season, event, level, and number

**Accepted constraint, not a runtime schema.** The snapshot uses `(season, event_code, match_level, match_number)` and explicit red/blue slots. A future robot observation references the applicable match/attempt and team, with provenance and observed/available times retained. `match_id` alone is not globally unique, and a surrogate or disqualified station is not equivalent to an ordinary ranked appearance. DECODE and BIOBUZZ reuse event codes but not scoring semantics. Keep season/rule versions separate; derive chronology from trusted timestamps or schedule ordering, not arbitrary labels. Evidence: [data registry](DATA_REGISTRY.md) and original cells 6–9 and 32.

## D-004 — Compare predictions at a real pre-match cutoff

**Accepted validation policy; evaluations planned.** Score a chronological replay in which all observations, event priors, preprocessing, and tuned settings are available at the evaluated cutoff. Compare outcomes with simple and historical baselines using the same inclusion rules and score units. Report coverage, score error, calibration, sample counts, and uncertainty; do not substitute rank sensitivity or in-sample metrics for prediction validation. Existing Module 5 one-shot scoring is reusable for scoring already frozen predictions, not for enforcing the train/test boundary. Evidence: original cells 31–32 and [experiment ledger](EXPERIMENTS.md).

## D-005 — Separate recovered metadata from private artifacts

**Accepted.** Commit only the sanitized audit and public match facts at this checkpoint. Do not publish unlisted team Drive references, raw notebooks with stored outputs, private scouting records, or credentials to make a checkout self-contained. Keep raw artifacts in an approved team workspace; identify them here by role, verification state and fingerprint when available. This preserves recoverability without broadening access. The public snapshot is a source fixture, not the final V2 data contract.

## D-006 — Owner-only scouting data and code-only bridge

**Accepted / input bridge implemented (2026-12-06).** Keep private team scouting in an owner-only Drive Sheet; publish only a generic authenticated read-only loader, synthetic tests, and usage guidance. Do not publish sheet IDs/links, photos, raw records, scouts' identities or fetched outputs. Preserve missing observations and gate unverified handwritten overall values from verified individual robot scores. This is not end-to-end model integration: the team's actual strategy runner and verified scoring contract remain unavailable. See [guide](../PRIVATE_SCOUTING_INTEGRATION.md).

## D-007 — Joint tactical roles before numerical win claims

**Implemented, synthetic-tested (2026-12-06).** Use measured range-specific attributable points per minute, with accuracy and sample counts as context. Minimum 2 matches, 10 shots and 30 seconds per range. Defense compares verified target-specific denial minus penalties against own scoring opportunity cost; requires legal confirmation, two defensive matches/30 seconds, known opponent rate and a heuristic gain above 3 points/min. At most one defender; 2–3 matches imply hybrid, 4+ imply defense. Otherwise score first. These are conservative policy assumptions, not calibrated thresholds. Reject ranking-derived shot rates and unverifiable score attribution. See `docs/ALLIANCE_STRATEGY.md`.
