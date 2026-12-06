"""Read private BIOBUZZ scouting observations for FTC Team 3470.

No observations, scout names, credentials or spreadsheet identifiers are stored
in this public module. Source workbook access is controlled by Google Drive.
"""
from __future__ import annotations

from collections import defaultdict
import os
from typing import Any, Iterable, Mapping
from urllib.parse import quote

SHEET_ENV = "BIOBUZZ_SCOUTING_SHEET_ID"
SHEET_RANGE = "Observations"  # Read used columns, including optional strategy measurements.
READONLY_SCOPE = "https://www.googleapis.com/auth/spreadsheets.readonly"

KEY_FIELDS = ("season", "event_code", "match_level", "match_number", "team_id")
INT_FIELDS = (
    "season", "match_number", "team_id", "observation_index", "reported_overall",
    "auto_leave", "auto_park", "auto_hive_tips", "teleop_hive_tips",
    "teleop_pollen", "teleop_removals", "teleop_park",
)
FEATURE_FIELDS = (
    "auto_leave", "auto_park", "auto_hive_tips", "teleop_hive_tips",
    "teleop_pollen", "teleop_removals", "teleop_park",
)

class ScoutingDataError(ValueError):
    """Data cannot safely be consumed by the strategy model."""

def _int_or_none(value: Any, field: str) -> int | None:
    if value is None or str(value).strip() == "":
        return None
    try:
        number = int(str(value).strip())
    except (ValueError, TypeError) as exc:
        raise ScoutingDataError(f"Noninteger value in {field}") from exc
    if number < 0:
        raise ScoutingDataError(f"Negative scouting value in {field}")
    return number

def _bool(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if value is None or str(value).strip() == "":
        return False
    val = str(value).strip().casefold()
    if val in {"true", "yes", "1"}:
        return True
    if val in {"false", "no", "0"}:
        return False
    raise ScoutingDataError("Invalid verified_robot_score flag")

def parse_private_values(values: list[list[Any]]) -> list[dict[str, Any]]:
    """Parse private Sheets values; preserve blank as None and explicit 0 as 0."""
    if not values:
        raise ScoutingDataError("Private sheet is empty")
    headers = [str(h).strip() for h in values[0]]
    if len(headers) != len(set(headers)):
        raise ScoutingDataError("Duplicate sheet column names")
    required = set(KEY_FIELDS) | {"reported_overall", "verified_robot_score", "overall_status"}
    if not required.issubset(headers):
        raise ScoutingDataError("Missing required columns: " + ", ".join(sorted(required - set(headers))))
    seen = set()
    result = []
    for sheet_row, cells in enumerate(values[1:], start=2):
        if not any(str(v).strip() for v in cells):
            continue
        if len(cells) > len(headers):
            raise ScoutingDataError(f"Row {sheet_row}: excess columns")
        row = {name: (cells[i] if i < len(cells) and str(cells[i]).strip() != "" else None)
               for i, name in enumerate(headers)}
        for name in INT_FIELDS:
            if name in row:
                row[name] = _int_or_none(row[name], name)
        if "verified_robot_score" in row:
            row["verified_robot_score"] = _bool(row["verified_robot_score"])
        key = tuple(row.get(name) for name in KEY_FIELDS)
        if any(x is None for x in key):
            raise ScoutingDataError(f"Row {sheet_row}: incomplete team/event/match key")
        if key in seen:
            raise ScoutingDataError(f"Row {sheet_row}: duplicate scouting key {key}")
        seen.add(key)
        if row.get("verified_robot_score") and row.get("reported_overall") is None:
            raise ScoutingDataError(f"Row {sheet_row}: verified score is missing")
        result.append(row)
    return result

def load_private_observations(spreadsheet_id: str | None = None, *, session: Any = None) -> list[dict[str, Any]]:
    """Use the authorized operator's read-only Google Sheets OAuth session."""
    sheet_id = (spreadsheet_id or os.environ.get(SHEET_ENV, "")).strip()
    if not sheet_id:
        raise ScoutingDataError(f"Set {SHEET_ENV} in the authorized runtime")
    if session is None:
        try:
            import google.auth
            from google.auth.transport.requests import AuthorizedSession
        except ImportError as exc:
            raise ImportError("Install google-auth and requests") from exc
        creds, _ = google.auth.default(scopes=[READONLY_SCOPE])
        session = AuthorizedSession(creds)
    url = ("https://sheets.googleapis.com/v4/spreadsheets/" + quote(sheet_id, safe="")
           + "/values/" + quote(SHEET_RANGE, safe=""))
    response = session.get(url, timeout=30)
    response.raise_for_status()
    return parse_private_values(response.json().get("values", []))

def _rate(matches: list[Mapping[str, Any]], field: str) -> dict[str, Any]:
    known = [r[field] for r in matches if r.get(field) is not None]
    if not known:
        return {"observed_matches": 0, "successes_or_count": None, "success_rate": None}
    total = sum(known)
    is_binary = field in {"auto_leave", "auto_park", "teleop_park"}
    return {"observed_matches": len(known), "successes_or_count": total,
            "success_rate": total / len(known) if is_binary else None}

def strategy_evidence(observations: Iterable[Mapping[str, Any]],
                      team_ids: Iterable[int] | None = None) -> dict[int, dict[str, Any]]:
    """Build descriptive strategy context, NOT calibrated score predictions."""
    allowed = set(team_ids) if team_ids is not None else None
    grouped = defaultdict(list)
    for row in observations:
        if allowed is None or row["team_id"] in allowed:
            grouped[row["team_id"]].append(row)
    result = {}
    for tid, matches in sorted(grouped.items()):
        matches.sort(key=lambda x: (x["season"], x["event_code"], x["match_number"]))
        raw = [m["reported_overall"] for m in matches if m.get("reported_overall") is not None]
        verified = [m["reported_overall"] for m in matches
                    if m.get("verified_robot_score") is True and m.get("reported_overall") is not None]
        result[tid] = {
            "team_name": matches[-1].get("team_name"),
            "match_numbers": [m["match_number"] for m in matches],
            "match_observations": len(matches),
            "handwritten_overall_unverified": raw,
            "handwritten_mean_unverified": round(sum(raw) / len(raw), 2) if raw else None,
            "verified_individual_robot_mean": round(sum(verified) / len(verified), 2) if verified else None,
            "verified_robot_match_count": len(verified),
            "features": {name: _rate(matches, name) for name in FEATURE_FIELDS},
            "quality_notes": [m["data_quality_note"] for m in matches if m.get("data_quality_note")],
            "data_warning": "Handwritten totals are not verified individual robot points or calibrated predictions.",
        }
    return result

def model_ready_robot_scores(observations: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Require explicit human verification before passing robot scores upstream.

    This is NOT a complete Module 2/5 adapter; those require verified phase
    point definitions and units from the separate notebook.
    """
    return [{name: row.get(name) for name in KEY_FIELDS + ("reported_overall",)}
            for row in observations if row.get("verified_robot_score") is True
            and row.get("reported_overall") is not None]
