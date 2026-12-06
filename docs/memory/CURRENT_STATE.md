# Current state

## Recovered at the initial checkpoint

- The [GitHub remote](https://github.com/anshbalusa-ui/biobuzz3470) was public and had no refs, prior commits, or issues when checked. The initial repository work is the memory system and one public-source result snapshot, not a V2 runtime.
- The original shared Colab JSON was recovered and fingerprinted; all six module responsibilities were audited against the 33 cells. Modules 2, 3, and 5 are present in source; 1, 4, and 6 are not present as standalone implementations. Only the 2 → 3 model integration is in the notebook. No runtime checks or real-data experiments were run. See [source audit](PROJECT_CONTEXT.md#original-shared-snapshot-static-source-audit).
- The [official November 1 qualification snapshot](../../data/official/2026/USCANOEBHM1/qualifications.csv) consolidates the event schedule assignments and final alliance scores. Public DECODE history and later BIOBUZZ event schedules were located and registered; they are not merged with the snapshot or robot scouting.

## Blockers and unverified work

| Item | Evidence/status | Required to proceed |
| --- | --- | --- |
| Full V2 requirements | The referenced master prompt was not attached and was absent from the initial GitHub repository and targeted project history search. | Supply the master prompt so deliverables and acceptance checks can be mapped to the existing module contracts. |
| November 1 V1 notebook | Colab presented sign-in; Drive download returned sign-in HTML and the direct file view returned HTTP 401 without authorized access. The reported 13 cells, `TEMPLATE` setting, code, and outputs are not source-verified. | Obtain an authorized `.ipynb` export, not credentials or a public sharing change. Keep the raw copy in the team workspace. |
| Live and historical robot observations | No authorized scouting spreadsheet, November 1 live batch, prior CSV export, or later scouting batch was located. Availability/counts are unknown, not proof that they are empty. | Obtain timestamped, privacy-reviewed input batches and any output snapshots. Keep private records out of Git. |
| Missing module sources | Original snapshot alone cannot establish what the team produced separately for Modules 1, 4, or 6. | Locate separate sources and audit them before replacement. |
| Live competition accuracy | No reproduced wrong ranking, numerical error, or causal link from the audited source to a live incident. | Replay a reported incident using the original as-of input/output and official roster/results, then verify the specific fix. |

## Next priorities

1. Resolve the specification and source access above; review both notebooks side by side and map real data to a season-aware contract.
2. Reconcile at least one timestamped batch with official match participants, rebuild expected robot aggregates by hand for disputed cases, and replay the V1 output. Measure coverage and lag before fitting anything.
3. Record same-cutoff results for the existing V1, original pooled/weighted, and simple baselines as available. Port and test the needed module boundaries against the master prompt; do not declare predictions or strategy validated without held-out evidence.

See [HANDOFF.md](HANDOFF.md) for the ordered restart workflow and [KNOWN_ISSUES.md](KNOWN_ISSUES.md) for confirmed risks versus hypotheses.

## Private scouting input bridge (2026-12-06)

- Owner-only Google Sheet created outside the public repo: 65 photo-transcribed team/match slots, 13 team IDs, unresolved IDs and provenance tracked separately. Permissions verified owner-only. No private Sheet link or scout names committed.
- Public code-only adapter [src/private_scout_bridge.py](../../src/private_scout_bridge.py), synthetic tests, and [integration guide](../PRIVATE_SCOUTING_INTEGRATION.md) implemented. Local synthetic tests passed; actual OAuth read from the notebook and full prediction runtime not validated.
- Handwritten totals are unverified; do not use as individual robot ability estimates. The V1/V2 strategy runner is still missing; full integration awaits its authorized source, verified point units, and chronological replay.

## Joint strategy module (2026-12-06)

- Implemented `src/alliance_strategy.py` as a separate Module 6 heuristic planner, using the private Sheet bridge. It returns four-team matchup and two coordinated driver roles, range recommendations, legal defense target, auto/endgame and fallback. Six synthetic tests passed; CLI help exercised. Source/test Git blobs matched local tested versions.
- Recovered authorized copies of both original notebooks from project attachments and inspected the 33-cell shared source and 13-cell V1 schema. Do not publish those notebooks. V1 has no close/far shot observations or target-specific point denial.
- Missing tactical measurements produce provisional scoring-first plans; optional fields are documented, not fabricated. The current Meet 2 schedule file is blank. The actual Module 5 integration, real-data replay, OAuth runtime, and measured strategic effectiveness remain unverified. Supply confirmed roster and legal ranges and begin recording verified tactical measurements privately.
