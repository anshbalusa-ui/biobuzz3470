# Project memory

## Durable facts

- FTC Team 3470 is rebuilding a collaborative competition intelligence system for BIOBUZZ (FIRST season `2026`). Preserve the six module responsibilities: ingestion → Bayesian performance → recency/rankings → risk → match prediction → strategy.
- Two Colab artifacts must not be confused. The original shared snapshot was inspected: 33 cells, Modules 2, 3, and 5 implemented in source, Modules 1, 4, and 6 not standalone implementations in that snapshot. Only the 2 → 3 handoff is wired; Module 5 has its own demo and an unconnected pipeline input contract. See [the cell audit](docs/memory/PROJECT_CONTEXT.md).
- The November 1, 2026 standalone notebook is reported to mainly cover Modules 1–3 and to have been saved in `TEMPLATE` mode. Its code and any live-data run are not verified. The reported pooling strength `2`, default decay `0.90`, and `40/20/15/15/10` ranking weights are baselines, not V2 tuning results. [Experiments and baseline definitions](docs/memory/EXPERIMENTS.md) distinguish the two notebooks.
- NorCal EBH Meet 1 is FIRST event `2026/USCANOEBHM1`. The [official snapshot](data/official/2026/USCANOEBHM1/qualifications.csv) has 19 qualification matches. Scores are alliance totals; surrogate and disqualified assignments are retained explicitly. No verified robot scouting rows have been recovered. See the [data registry](docs/memory/DATA_REGISTRY.md).

## Persistent constraints

Use verified in-game robot observations for scouting rankings; do not mix in pregame claims, synthetic fixtures, or alliance scores as robot measurements. Preserve missingness, chronology, season boundaries, and attribution. Show defense separately from official scoring. Diagnose live errors from saved inputs and outputs rather than assuming complexity will fix them. Use chronological holdouts and simple baselines before claiming predictive improvement; record each experiment and its data cutoff.

Read [current state](docs/memory/CURRENT_STATE.md) and [handoff](docs/memory/HANDOFF.md) before acting. The V2 master requirements and authorized November 1 source/data are not in the public checkout. See [decisions](docs/memory/DECISIONS.md) and [known issues](docs/memory/KNOWN_ISSUES.md) for rationale and open investigations.

## Private scouting input (December 6, 2026)

- An owner-only Google Sheet outside this repository holds an initial photo-transcribed BIOBUZZ Meet 1 batch (65 robot/match slots for 13 team IDs). No scout names or photos were copied to the Sheet; its URL/ID is deliberately absent from Git.
- Generic read-only adapter: [src/private_scout_bridge.py](src/private_scout_bridge.py). Synthetic tests: [tests/test_private_scout_bridge.py](tests/test_private_scout_bridge.py). Usage and limits: [private scouting integration](docs/PRIVATE_SCOUTING_INTEGRATION.md).
- Every imported handwritten overall value remains explicitly unverified as robot points. Actual strategy notebook/Module 6 was not recovered; this is a tested input bridge, not a running or validated prediction/strategy system.

## Joint driver strategy (December 6, 2026)

- Module 6 now has a standalone tactical planner, `src/alliance_strategy.py`, with a private-loader entrypoint, readable driver brief and CLI. Assigns both allied robots' roles, range, legal defensive target, coordination and contingencies. See `docs/ALLIANCE_STRATEGY.md`.
- Six synthetic tests passed locally. Range/defense require verified measurements; legacy handwritten scores cannot determine tactical roles. Original notebooks recovered from authorized project attachments and inspected; V1 has no close/far split. No real strategic accuracy or OAuth run claimed.
