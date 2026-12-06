"""Synthetic checks for the privacy-preserving scouting bridge."""
import unittest

from src.private_scout_bridge import (
    ScoutingDataError,
    model_ready_robot_scores,
    parse_private_values,
    strategy_evidence,
)

HEADERS = [
    "season", "event_code", "match_level", "match_number", "team_id",
    "team_name", "observation_index", "reported_overall", "overall_status",
    "auto_leave", "auto_park", "auto_hive_tips", "teleop_hive_tips",
    "teleop_pollen", "teleop_removals", "teleop_park",
    "verified_robot_score", "data_quality_note",
]

def example(q: int, score: str = "", leave: str = "", verified: str = "false"):
    return ["2026", "TEST", "qualification", str(q), "1001", "Synthetic",
            str(q), score, "transcribed_unverified", leave, "", "", "",
            "", "", "", verified, ""]

class TestPrivateScoutBridge(unittest.TestCase):
    def test_missing_is_not_zero(self):
        rows = parse_private_values([HEADERS, example(1), example(2, "0", "0")])
        self.assertIsNone(rows[0]["reported_overall"])
        self.assertEqual(rows[1]["reported_overall"], 0)
        context = strategy_evidence(rows)[1001]
        self.assertEqual(context["features"]["auto_leave"]["observed_matches"], 1)
        self.assertEqual(context["features"]["auto_leave"]["success_rate"], 0.0)
        self.assertEqual(context["handwritten_mean_unverified"], 0.0)
        self.assertIsNone(context["verified_individual_robot_mean"])
        self.assertEqual(model_ready_robot_scores(rows), [])

    def test_duplicate_keys_rejected(self):
        with self.assertRaises(ScoutingDataError):
            parse_private_values([HEADERS, example(1, "5"), example(1, "5")])

    def test_verification_gate(self):
        rows = parse_private_values([HEADERS, example(1, "12", "1", "true")])
        self.assertEqual(model_ready_robot_scores(rows)[0]["reported_overall"], 12)
        self.assertEqual(strategy_evidence(rows)[1001]["verified_individual_robot_mean"], 12.0)

if __name__ == "__main__":
    unittest.main()
