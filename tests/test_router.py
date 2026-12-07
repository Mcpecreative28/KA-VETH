import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROUTER = ROOT / "scripts" / "route_task.py"


class RouterTests(unittest.TestCase):
    def run_router(self, *args):
        result = subprocess.run(
            [sys.executable, str(ROUTER), *args, "--json"],
            check=True, capture_output=True, text=True,
        )
        return json.loads(result.stdout)

    def test_explicit_domain_override(self):
        result = self.run_router("debug a React API bug", "--domain", "cybersecurity")
        self.assertEqual(result["selected"]["domain"], "cybersecurity")
        self.assertEqual(result["basis"], "explicit human override")

    def test_software_engineering_keyword_route(self):
        result = self.run_router("debug a React API bug")
        self.assertEqual(result["selected"]["domain"], "software-engineering")
        self.assertIn("react", result["matched_terms"])

    def test_phrase_matching_avoids_substring_false_positives(self):
        result = self.run_router("simulate fluid dynamics and analyze a flaw")
        self.assertNotEqual(result["selected"]["domain"], "uiux-design")
        self.assertNotEqual(result["selected"]["domain"], "law-governance-education")

    def test_close_candidates_are_marked_ambiguous(self):
        result = self.run_router("research an AI model")
        self.assertTrue(result["ambiguous"])
        self.assertEqual(result["top_score_margin"], 0)

    def test_no_match_uses_general_fallback(self):
        result = self.run_router("xyzzy quux blorf")
        self.assertEqual(result["selected"]["domain"], "general-intelligence")
        self.assertEqual(result["basis"], "no matching terms; general fallback")

    def test_output_discloses_heuristic_limit(self):
        result = self.run_router("research a new machine learning model")
        self.assertIn("not semantic understanding", result["limitations"])

    def test_agent_platform_names_route_to_agent_intelligence(self):
        result = self.run_router("configure Antigravity, Codex, Cursor and Claude Code with Hermes and MCP")
        self.assertEqual(result["selected"]["domain"], "agent-intelligence")

    def test_authorized_reverse_engineering_routes_to_cybersecurity(self):
        result = self.run_router("perform reverse engineering and binary analysis")
        self.assertEqual(result["selected"]["domain"], "cybersecurity")

    def test_prompt_crawler_routes_to_research(self):
        result = self.run_router("build a prompt crawler for a public prompt corpus")
        self.assertEqual(result["selected"]["domain"], "research-discovery")

    def test_json_is_parseable_and_has_loading_plan(self):
        result = self.run_router("create an animation storyboard")
        self.assertIsInstance(result["loading_plan"], list)


if __name__ == "__main__":
    unittest.main()
