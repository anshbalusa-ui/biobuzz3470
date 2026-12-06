# Data registry

Use raw artifacts at their authorized source. Register each acquired dataset's source/version or checksum, event/season/rule version, row-level unit, observation and availability windows, schema, received and usable counts, duplicate/conflict counts, exclusions, and access policy. Unknown counts are not zeros. Do not put private rows, access links, or scout identifiers in this repository.

## Notebook sources

| Artifact | Location and evidence | Access and status |
| --- | --- | --- |
| Original shared FTC Team 3470 Colab notebook | Team Drive, original shared notebook. Recovered via Drive download from the team-provided link: nbformat 4, 33 cells, 19 code cells, 11 cells with saved outputs, no cell attachments. SHA-256 `210b086be4ad156ff4e611be32b22e058c60c08e7738fa1df226bba927aa21ac`. | Source inspected. Not republished. Obtain the exact snapshot using the team link or authorized export; `shasum -a 256` of the unmodified file identifies the audited snapshot. Saved output is not counted as verified scouting. |
| November 1 standalone Colab notebook | Team Drive, November 1 competition notebook; reportedly 13 cells and `TEMPLATE` mode. No hash or source inspection. | Anonymous download led to Google Drive sign-in and file view returned 401. Obtain an authorized export privately; do not change sharing settings just to reach it. |
| Synthetic examples | Original shared cells 4–5 and 18 generate independent demos. Cell 18 defaults to 16 teams and 20 scheduled matches. The standalone notebook's synthetic tests are reported separately. | Not observation data, not validation for live use, and not joined to official/real data. |

## Official FIRST data

| Source and season | Coverage and use | Status |
| --- | --- | --- |
| [NorCal EBH Meet 1 qualifications](https://ftc-events.firstinspires.org/2026/USCANOEBHM1/qualifications), BIOBUZZ `2026`, Nov 1, 2026 | All 19 listed qualification matches (1–19), 76 station assignments, 15 distinct teams. Four assignments marked disqualified, one surrogate assignment. Final red/blue alliance totals only. | Public; consolidated in [qualifications.csv](../../data/official/2026/USCANOEBHM1/qualifications.csv). See schema below. |
| [Team 3470 BIOBUZZ event history](https://ftc-events.firstinspires.org/2026/team/3470) | Six listed match assignments at Meet 1, including surrogate Q9. Use the event-wide table for complete event coverage; repeated renderings of the same event are not extra matches. Individual [match details](https://ftc-events.firstinspires.org/2026/USCANOEBHM1/qualifications/4) show alliance phase and penalty breakdowns. | Public; reference only. Breakdown is not a complete robot-level scoring decomposition. |
| [NorCal East Bay Hills League schedule](https://ftc-events.firstinspires.org/2026/region/USCANO/league/EBH), BIOBUZZ `2026` | [Meet 2](https://ftc-events.firstinspires.org/2026/USCANOEBHM2), Dec 6, 2026; Meet 3 `USCANOEBHM3`, Jan 9, 2027; League Tournament `USCANOEBHLT`, Jan 31, 2027. Dates are scheduled, not observations. | Public; no later completed event results identified at initial audit. Meet 2 page explicitly showed not yet begun. |
| [Team 3470 DECODE event history](https://ftc-events.firstinspires.org/2025/team/3470), `2025` | Prior-season official schedule/results links; FIRST summary reports five official events with results. The dates of some of these events fall in calendar 2026. | Public reference; not imported or pooled with BIOBUZZ. Prior-season scouting sheets not located. |

FIRST's [BIOBUZZ season materials](https://ftc-resources.firstinspires.org/ftc/game) provide scoring rules and dated team updates. Use the version applicable at the event for any score reconstruction. The [FTC Event API](https://ftc-events.firstinspires.org/services/API) requires an authorized username/token; the snapshot came from public Event Web pages, without that API.

### `qualifications.csv` schema

One row per official qualification result, keyed by `season` (FIRST season start year), `event_code`, `match_level`, and `match_number`. `actual_start_local` is the page's displayed actual start, minute precision and local offset `-08:00` (PST, November 1). `red_1`, `red_2`, `blue_1`, `blue_2` are team IDs in the displayed slots. `red_alliance_score`/`blue_alliance_score` are posted final totals, including the source's penalty scoring, not calculated robot scores. `surrogate_teams` and `disqualified_teams` are semicolon-delimited marked team IDs (empty means no such marking on this source). `source_url` selects the corresponding FIRST match page. The snapshot does not reconstruct individual scores, video observations, or result publication times.

## Restricted or unrecovered artifacts

| Artifact sought | Location/access | Evidence and quality to check |
| --- | --- | --- |
| Original scouting spreadsheets; November 1 competition observations | Team-maintained Drive or local scout submissions; no sheets or exports retrieved. Ask for approved CSV/XLSX snapshots with batch and match timing preserved. | Exact schema/counts, team and match attribution, scout conflicts, duplicate imports, missing matches, and whether any verified rows fed the standalone notebook are unknown. Keep verified observations separate from claims. |
| Prior exports and live outputs | Team notebook export/download destinations; no prior files recovered. | Request versions paired with their original inputs, configurations, and cutoffs. Output filenames alone are not evidence that a live export occurred. |
| Later scouting batches | Subsequent event team submissions, if any; no source retrieved. | Verify event/season, source revision, dates, sample counts, and coverage when supplied. |
| Separate original module sources | Team notebook/repository exports, if written separately; none retrieved for Modules 1, 4, or 6. | Review contracts and runnable checks before replacing them. The shared notebook's references alone do not prove these artifacts exist. |

Reported November 1 output names: `team_rankings.csv`, `scoring_leaders.csv`, `defense_leaders.csv`, `merged_robot_match_observations.csv`, `rank_sensitivity.csv`, `trends.csv`, `quality_flags.csv`, `quarantined_rows.csv`, `clean_scout_rows.csv`, `sample_counts.csv`.

Original shared code writes `module3_team_comparison.csv`, `module3_sensitivity.csv`, `module3_trends.csv`, `module3_metric_comparison.csv`, `module3_autonomous_path_profiles.csv`, and `module3_recency_weights.csv` when enabled (cell 13); Module 5 has `module5_predictions.csv` and `module5_our_matches.csv` exports (cell 30). These names identify code paths, not recovered historical CSV files.

## Private photo-transcribed Meet 1 batch (2026-12-06)

- Source: scouting photographs supplied in team conversation for BIOBUZZ 2026, FIRST event `2026/USCANOEBHM1`. Initial private transcription completed 2026-12-06.
- Storage/access: owner-only Google Sheet in authorized user's Drive. No public file ID, URL, scout name, raw record or photograph is committed here.
- Scope: 65 team/match slots covering 13 team IDs, plus unresolved attribution and attendance notes. All handwritten overall entries are unverified. Blank means unknown, not zero; some totals have unresolved conflicts with official alliance results.
- Code-only read adapter and provenance policy: [private bridge](../../src/private_scout_bridge.py), [integration guide](../PRIVATE_SCOUTING_INTEGRATION.md). Synthetic tests passed but the real strategy runner and chronological verification are unavailable.

## Tactical input schema (2026-12-06)

Private tactical columns are defined in `docs/ALLIANCE_STRATEGY.md`. Existing photo-derived observations lack verified close/far and target-specific defense measurements. No new tactical measurements were fabricated or published. Loader reads the used Observations tab including optional future columns. Source notebooks were recovered in authorized project attachments and inspected; do not commit raw copies or access links. Meet 2 qualification CSV at `data/official/2026/USCANOEBHM2/qualifcations.csv` was inspected and blank; operator must supply actual matchup until populated.
