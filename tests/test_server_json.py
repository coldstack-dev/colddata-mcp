import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent.parent


class ServerManifestTest(unittest.TestCase):
    def test_server_json_structure_and_limits(self):
        doc = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))
        self.assertEqual(doc["name"], "io.github.coldstack-dev/colddata")
        self.assertEqual(doc["version"], "1.0.0")
        self.assertLessEqual(len(doc["description"]), 100)
        self.assertEqual(doc["websiteUrl"], "https://data.coldstack.dev/")
        self.assertEqual(
            doc["remotes"],
            [{"type": "streamable-http", "url": "https://data.coldstack.dev/mcp"}],
        )
