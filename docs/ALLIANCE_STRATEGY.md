# Module 6 — joint alliance driver strategy

This module produces one pre-match driver brief for the two allied robots, using the private scouting source and separately verified tactical measurements. It does not replace the original Bayesian ranking and match-prediction modules, and it does not claim a calibrated win probability.

## Run

In an authorized Colab checkout of this repository:

~~~python
from google.colab import auth
import getpass, os
from src.alliance_strategy import from_private_sheet, driver_brief

auth.authenticate_user()
os.environ["BIOBUZZ_SCOUTING_SHEET_ID"] = getpass.getpass("Private Sheet ID: ")
# Synthetic team IDs for illustration only; enter actual scheduled IDs privately.
plan = from_private_sheet(
    season=2026, event="CURRENT_EVENT", match=10,
    ours=3470, partner=1001, opponents=[1002, 1003],
    prior_events=[], unavailable=[],
    allowed_ranges=["close", "far"], defense_legal=True,
)
print(driver_brief(plan))
~~~

Only supply ranges and defense permission after confirming applicable competition rules. Supply official match participants and known unavailable teams; do not assume historical roster or availability. For a later event, explicitly list earlier same-season event codes in prior_events; no future or other-season rows are included. Historical replay additionally requires a frozen data snapshot from the time of the decision. The notebook output is private: clear outputs before sharing, and never commit the Sheet ID, observations, credentials or private strategy reports.

The equivalent CLI is:

~~~bash
python -m src.alliance_strategy --event CURRENT_EVENT --match 10 --partner 1001 --opponents 1002 1003 --allowed-ranges close far --defense-legal
~~~

The identifiers above are illustrative, not a real match. Omit the range and defense flags when legality has not been confirmed.

## Output

- Matchup: four teams, verified average where available, separately labeled unverified handwritten average, strengths and weaknesses.
- Our robot and partner: offense, defense, hybrid or unavailable; preferred measured shooting range or a provisional range test; target opponent for legal positional defense if supported.
- One joint plan: autonomous coordination, scoring routes, endgame, and fallback triggers.

## Optional observation columns

Add these headers to the end of the private Observations tab as data becomes available. Existing observations remain unchanged; missing measurements remain blank. The loader reads the used range of the tab, including additional columns. These columns are not included in the existing paper scouting totals.

| Column | Definition |
| --- | --- |
| strategy_verified | Explicit human verification of the tactical measurements in this row; blank/false is not verified. |
| close_attempts, far_attempts | Number of attempts at each mutually agreed legal shooting range. |
| close_makes, far_makes | Successful attempts at each range, no greater than attempts. |
| close_points, far_points | Actual attributable scoring points from those successful attempts; not alliance totals. |
| close_seconds, far_seconds | Time spent on the corresponding scoring cycles, including travel and setup. Positive seconds; do not count overlapping time twice. |
| defense_target | Opponent team ID for the recorded legal defense segment. |
| defense_seconds | Measured time of the segment. |
| defense_points_denied | Conservative estimate of opponent scoring prevented versus an independently established comparison; leave unknown when attribution is uncertain. This is not official score. |
| defense_penalty_points | Points conceded through penalties in that segment; explicitly record zero only if verified. |

Keep measurements separated by robot, event and qualification match. Do not mark guessed values as verified. Keep scout identity and raw photos private.

## Decision logic and limits

Shooting rate is 60 × total attributable points / total observed seconds; accuracy is successful attempts / attempts. Range selection requires at least 2 match observations, 10 attempts and 30 seconds. Choose the highest measured points/min among legal eligible ranges. If no range qualifies, use a provisional warm-up check rather than inventing accuracy or claiming that close is inherently better.

Defense evaluates each allied robot against each available opponent. Estimate net denial rate after penalties; cap it by the opponent's observed scoring rate, then subtract the defender's own opportunity cost. Require verified range rates for both partners, verified target-specific defensive measurements, at least 2 defensive matches and 30 seconds, an observed target scoring rate, legal defense confirmation and a gain greater than 3 points/min. At most one defender is selected; with 2–3 defensive observations use a half-time hybrid, with at least 4 use the defense role. Otherwise both available robots start on offense. Coordinate lanes and leave endgame time. These thresholds are conservative **heuristic defaults**, not learned parameters or proven optimal roles. Target denial is an estimate, and a historical observation is not a causal experiment.

Existing photos and original notebook fields do not distinguish close/far attempt and cycle rates or provide validated target-specific denial. Therefore an initial run using those observations alone should produce provisional instructions. The public repo includes no private tactical measurements. The original V1 ranking notebook and Module 5 simulator remain separate; their scores must not be presented as measured tactical rates.

## Tests and handoff

~~~bash
python -m unittest discover -s tests -v
~~~

The six new synthetic tests cover independent preferred ranges, switching between offense/hybrid/defense, defense penalties, missing and unverified values, chronological filtering and unavailable teams, duplicate observations, and unconfirmed shooting ranges (several are covered within the same test). CLI help was exercised. The actual authorized Sheet-to-model OAuth runtime and real held-out strategic performance have not been verified. The current-event official schedule must be provided by the operator until populated and validated.
