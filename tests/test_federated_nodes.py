"""Validate that the PSBBV Core README keeps the federated node map complete."""
import hashlib
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")

CONTRACT = (ROOT / "docs" / "NODE-CONTRACT.md").read_text(encoding="utf-8")
SCHEMA = json.loads((ROOT / "schemas" / "psbbv-node-manifest.schema.json").read_text(encoding="utf-8"))
EXPECTED = {
    "PSBBV": "https://github.com/SilverCrow2323/PSBBV",
    "PSBBV-Games": "https://github.com/SilverCrow2323/PSBBV-Games",
    "PSBBV-Applications": "https://github.com/SilverCrow2323/PSBBV-Applications",
    "PSBBV-Media": "https://github.com/SilverCrow2323/PSBBV-Media",
    "PSBBV-Network": "https://github.com/SilverCrow2323/PSBBV-Network",
    "PSBBV-Downloads": "https://github.com/SilverCrow2323/PSBBV-Downloads",
    "PSBBV-System": "https://github.com/SilverCrow2323/PSBBV-System",
}


class FederatedNodeMapTests(unittest.TestCase):
    def test_every_node_repository_is_linked(self):
        for name, url in EXPECTED.items():
            with self.subTest(repository=name):
                self.assertIn(url, README)

    def test_node_repository_names_are_not_duplicated_in_the_map(self):
        for name in EXPECTED:
            count = README.count(f"https://github.com/SilverCrow2323/{name})")
            self.assertEqual(count, 1, name)

    def test_authoritative_contract_separates_manifest_api_and_node_versions(self):
        self.assertIn("manifestVersion", CONTRACT)
        self.assertIn("apiVersion", CONTRACT)
        self.assertIn("implementation release", CONTRACT)
        self.assertEqual(SCHEMA["properties"]["manifestVersion"]["const"], 1)
        self.assertIn(chr(92) + ".", SCHEMA["properties"]["apiVersion"]["pattern"])

    def test_core_disclaimer_is_present(self):
        self.assertRegex(README.lower(), re.compile(r"not affiliated.*sony|not.*endorsed.*sony", re.S))
        self.assertIn("does not mean its feature is already wired", README)


    def test_node_contract_arrays_are_unique_and_bounded(self):
        for field in ("platforms", "capabilities", "permissions"):
            with self.subTest(field=field):
                rule = SCHEMA["properties"][field]
                self.assertTrue(rule.get("uniqueItems"), field)
        for field in ("capabilities", "permissions"):
            with self.subTest(field=field):
                self.assertIn("maxItems", SCHEMA["properties"][field], field)
        self.assertFalse(SCHEMA.get("additionalProperties", True))



    def test_domain_specific_capability_and_permission_rules_cover_every_node(self):
        slash = chr(92)
        expected_permissions = {
            "games": {"storage.private", "storage.shared.read"},
            "applications": {"network.client", "storage.private"},
            "media": {"media.read", "network.client", "storage.private"},
            "network": {"network.client", "storage.private"},
            "downloads": {"network.client", "storage.private", "storage.shared.read"},
            "system": {"storage.private", "storage.shared.read"},
        }
        actual = {}
        for rule in SCHEMA.get("allOf", []):
            category = rule["if"]["properties"]["category"]["const"]
            capability_pattern = rule["then"]["properties"]["capabilities"]["items"]["pattern"]
            permissions = set(rule["then"]["properties"]["permissions"]["items"]["enum"])
            actual[category] = (capability_pattern, permissions)
        self.assertEqual(set(actual), set(expected_permissions))
        for category, permissions in expected_permissions.items():
            pattern = "^" + category + slash + "."
            if category == "media":
                pattern = "^(media" + slash + ".|network" + slash + ".source" + slash + ".connect$)"
            self.assertEqual(actual[category], (pattern, permissions))
        self.assertEqual(set(expected_permissions), set(SCHEMA["properties"]["category"]["enum"]))


    def test_schema_snapshot_matches_federated_core(self):
        path = ROOT / "schemas" / "psbbv-node-manifest.schema.json"
        payload = path.read_bytes()
        header = f"blob {len(payload)}\\0".encode("ascii")
        self.assertEqual(hashlib.sha1(header + payload).hexdigest(), "847b0c44fb8a36c7f6d7f35db7d0e6d92de5477f")

if __name__ == "__main__":
    unittest.main()
