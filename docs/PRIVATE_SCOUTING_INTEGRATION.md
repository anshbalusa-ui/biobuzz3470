# Private scouting bridge (BIOBUZZ 2026)

**Status:** Authenticated private-data adapter implemented and synthetic-tested. Complete strategy-model execution is **not** claimed: the public repo contains no runnable V1/V2 strategy model, and its separate notebook remains unavailable.

The private Google Sheet lives in the authorized team's Google Drive. The public repository contains **no raw scouting rows, scout names, sheet IDs, credentials, or live model outputs**.

## Private source

- **Observations** tab: one record for (season, event_code, match_level, match_number, team_id). Keep all five identity fields for every row.
- **Unresolved** tab: team-number mismatches and attendance/status uncertainty. Do not enter these as quantitative robot performance.
- **Readme** tab: privacy, provenance, score-scope warnings.
- All current handwritten reported_overall totals are **unverified**. Do not assume they represent a robot instead of an alliance or convert them into calibrated score/win estimates.
- Blank is *unknown*, never zero. Distinguish checked-off field observations from absent notes, and distinguish human scouting from public FIRST results.
- The official FIRST **alliance** totals in data/official/2026/USCANOEBHM1/qualifications.csv are a separate source; never copy them into robot-score fields.

## Connect from an authorized Colab session

Open a checkout of this repo in an authenticated Colab notebook, then execute:

~~~python
# If necessary: %pip -q install google-auth requests
from google.colab import auth
import getpass, os
from src.private_scout_bridge import (
    load_private_observations, strategy_evidence, model_ready_robot_scores
)

auth.authenticate_user()
os.environ["BIOBUZZ_SCOUTING_SHEET_ID"] = getpass.getpass("Private Google Sheet ID: ")
observations = load_private_observations()
context = strategy_evidence(observations, team_ids=[3470, 4998, 37265, 37263])

# Pass 'context' to the strategy consumer as descriptive scouting evidence.
# Do not pass raw unverified score averages into the calibrated scoring model.
assert model_ready_robot_scores(observations) == []
~~~

The Sheet ID is supplied at runtime; do not put it into checked-in code, notebook text, issue descriptions, or logs. Data access is controlled by the **Google Drive permissions**, not secrecy of the ID. The loader uses spreadsheets.readonly; only an operator with access to the private Sheet can fetch it.

## Model integration contract

Use strategy_evidence(observations, team_ids=[...]) to retrieve descriptive per-team scouting evidence: observed match count, uncertainty/quality notes, auto leave/park frequencies, hive/pollen counts where legible, and **clearly labeled unverified** handwritten totals.

model_ready_robot_scores enforces a human-verification gate. It returns zero rows for the initial photo-transcribed batch because the totals lack verified individual attribution. This is intentional; the model must not silently interpret handwritten totals or blank cells as verified robot scores.

To finish the strategy integration, recover and inspect the separate team's Module 6/V1 notebook, map this evidence into its **actual** input contract, verify per-phase point definitions, and run a chronological pre-match replay. Neither test fixtures nor a successful Google read count as a validated prediction model. Do not log or commit the fetched private data.

## Local tests

~~~bash
python -m unittest discover -s tests -v
~~~

Tests use **synthetic** values and check missing-vs-zero handling, duplicate match rejection, and verified-score gating. There is no test that requires access to the private Sheet.
