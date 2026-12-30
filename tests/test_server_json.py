import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_TOOLS = (
    "list_datasets",
    "preview_dataset",
    "compare_email_api_costs",
    "compare_llm_api_costs",
    "compare_scraping_api_costs",
    "compare_database_api_costs",
    "get_pricing_diffs",
    "get_judge_trap_sample",
    "get_dataset_croissant",
    "list_verifier_suites",
    "get_cost_leaderboard",
    "preview_us_it_renewals",
)
EXPECTED_PACKS = (
    "pricing",
    "llm",
    "scraping",
    "database",
    "banks",
    "jobs",
    "leasing",
    "models",
    "global",
    "training",
    "awards",
    "radar",
    "eval",
    "renewals2027",
    "sec300",
    "verifiers61",
    "api_pricing_20261229",
)


class ServerManifestTest(unittest.TestCase):
    def test_server_json_structure_and_limits(self):
        doc = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))
        self.assertEqual(doc["name"], "io.github.coldstack-dev/colddata")
        self.assertEqual(doc["version"], "3.0.0")
        self.assertLessEqual(len(doc["description"]), 100)
        self.assertEqual(doc["websiteUrl"], "https://colddata.dev/")
        self.assertEqual(
            doc["remotes"],
            [{"type": "streamable-http", "url": "https://colddata.dev/mcp"}],
        )

    def test_readme_documents_all_tools_packs_and_quickstart_line(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        lines = readme.splitlines()
        for tool in EXPECTED_TOOLS:
            self.assertIn(f"`{tool}`", readme)
        for pack in EXPECTED_PACKS:
            self.assertIn(f"`{pack}`", readme)
        self.assertIn("https://colddata.dev/mcp", readme)
        self.assertIn("https://colddata.dev/tools", readme)
        release_cfg = json.loads((ROOT / "release-check.json").read_text(encoding="utf-8"))
        qs = release_cfg["quickstart"][0]
        self.assertEqual(lines[qs["line"] - 1].strip(), " ".join(qs["argv"]))
