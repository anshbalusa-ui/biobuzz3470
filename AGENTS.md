# AGENTS.md — FTC Team 3470 competition intelligence

This is a continuation of the team's research for scouting, match prediction, and strategy. Preserve working implementations and published baselines. Rankings describe scouted performance; they are not official results, win probabilities, or evidence of predictive accuracy.

## Start every session

1. Read this file, then [MEMORY.md](MEMORY.md), [CURRENT_STATE.md](docs/memory/CURRENT_STATE.md), and [HANDOFF.md](docs/memory/HANDOFF.md).
2. Inspect the worktree and recent Git commits. Identify existing implementations and their callers before changing or replacing anything. Preserve unrelated edits.
3. Read the relevant module notes in [PROJECT_CONTEXT.md](docs/memory/PROJECT_CONTEXT.md), applicable [DECISIONS.md](docs/memory/DECISIONS.md) and [KNOWN_ISSUES.md](docs/memory/KNOWN_ISSUES.md), and the data and experiment records for work that uses them. Obtain the V2 master prompt before choosing scope or acceptance criteria for the full implementation.

## Engineering and evidence

- Keep the six original module responsibilities legible. Port or adapt working code at explicit boundaries; retain attribution in authorized source imports. A proposed handoff is not a working integration.
- Keep season, event, match level and number, alliance/station, team, and chronology unambiguous. Resolve duplicate, conflicting, misattributed, and stale observations before modeling. Preserve missing observations; do not silently convert them to zero.
- Keep verified robot observations, official results, unverified observations, and synthetic fixtures distinct. Never treat alliance totals as robot points or use pregame claims in scouting rankings. Never pool DECODE and BIOBUZZ scores on the assumption that they are comparable.
- Retain historical baselines and record exact parameter values, source versions, units, and evaluation cutoffs. Fit/tune only on information available before the prediction cutoff. Check plumbing, arithmetic, attribution, and coverage before increasing model complexity.
- Validate the affected behavior and its callers. Distinguish model ability, new-match variance, and prediction calibration. Real-data validation requires held-out chronological results; synthetic checks and sensitivity sweeps do not establish accuracy.
- This repository is public. Never commit credentials, private scouting rows or notes, personal identifiers/contact information, or raw notebook outputs that may contain them. Keep restricted artifacts and their access links in the authorized team workspace; use public references, fingerprints, and access instructions here.

## Memory workflow

During work, add durable decisions with alternatives and evidence to [DECISIONS.md](docs/memory/DECISIONS.md), provenance to [DATA_REGISTRY.md](docs/memory/DATA_REGISTRY.md), all significant experiments (including failures) to [EXPERIMENTS.md](docs/memory/EXPERIMENTS.md), and issues and resolutions to [KNOWN_ISSUES.md](docs/memory/KNOWN_ISSUES.md). Keep status synchronized with the source. Subagents contribute evidence or changes to the relevant memory entries; the orchestrator reconciles them and owns the final handoff.

Label evidence: **verified fact** (cite inspected source), **assumption** (input to a decision/model), **hypothesis** (unconfirmed explanation), **planned**, **implemented** (name the source and whether it ran), or **validated** (name the check, data, and result). Do not replace missing evidence with inferred results or mark a feature complete without implementation and checks.

Before ending a session or compacting context, update `CURRENT_STATE.md` and `HANDOFF.md`, add new durable facts to `MEMORY.md`, and record experiments, remaining issues, and precise next actions. Verify and commit appropriate changes. Do not repeat a completed experiment without recording what changed or what question the rerun answers.
