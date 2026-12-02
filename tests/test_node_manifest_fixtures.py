"""Validate pinned capability-node manifests against the Core integration contract."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures" / "nodes"
EXPECTED = {
    "games": ("PSBBV Games", "factory.spdw.psbbv.games", {"storage.private", "storage.shared.read"}),
    "applications": ("PSBBV Applications", "factory.spdw.psbbv.applications", {"network.client", "storage.private"}),
    "media": ("PSBBV Media", "factory.spdw.psbbv.media", {"media.read", "network.client", "storage.private"}),
    "network": ("PSBBV Network", "factory.spdw.psbbv.network", {"network.client", "storage.private"}),
    "downloads": ("PSBBV Downloads", "factory.spdw.psbbv.downloads", {"network.client", "storage.private", "storage.shared.read"}),
    "system": ("PSBBV System", "factory.spdw.psbbv.system", {"storage.private", "storage.shared.read"}),
}
ALLOWED_PERMISSIONS = {
    "media.read", "media.write", "network.client",
    "storage.private", "storage.shared.read", "input.global",
}


def load_fixture(category):
    with (FIXTURES / f"{category}.json").open(encoding="utf-8") as stream:
        return json.load(stream)


class NodeManifestIntegrationTests(unittest.TestCase):
    def test_all_six_nodes_have_one_pinned_manifest(self):
        self.assertEqual(
            {path.stem for path in FIXTURES.glob("*.json")},
            set(EXPECTED),
        )

    def test_each_manifest_matches_its_repository_identity(self):
        for category, (name, node_id, permissions) in EXPECTED.items():
            with self.subTest(node=name):
                manifest = load_fixture(category)
                self.assertEqual(manifest["name"], name)
                self.assertEqual(manifest["id"], node_id)
                self.assertEqual(manifest["category"], category)
                self.assertEqual(manifest["manifestVersion"], 1)
                self.assertEqual(manifest["apiVersion"], "1.0")
                self.assertEqual(manifest["runtime"]["kind"], "builtin")
                self.assertEqual(manifest["availability"], "planned")
                self.assertEqual(set(manifest["permissions"]), permissions)

    def test_capabilities_are_namespaced_and_unique(self):
        for category in EXPECTED:
            with self.subTest(category=category):
                manifest = load_fixture(category)
                capabilities = manifest["capabilities"]
                self.assertTrue(capabilities)
                self.assertEqual(len(capabilities), len(set(capabilities)))
                if category == "media":
                    self.assertTrue(all(
                        item.startswith("media.") or item == "network.source.connect"
                        for item in capabilities
                    ))
                else:
                    self.assertTrue(all(item.startswith(category + ".") for item in capabilities))

    def test_permissions_are_allowed_and_unique(self):
        for category in EXPECTED:
            with self.subTest(category=category):
                permissions = load_fixture(category)["permissions"]
                self.assertEqual(len(permissions), len(set(permissions)))
                self.assertTrue(set(permissions) <= ALLOWED_PERMISSIONS)


    def test_nodes_remain_non_executable_until_core_adapter_qualification(self):
        forbidden_fields = {
            "command", "entrypoint", "installer", "launchCommand",
            "shell", "script", "writeRoot",
        }
        for category in EXPECTED:
            with self.subTest(category=category):
                manifest = load_fixture(category)
                self.assertEqual(manifest["runtime"]["kind"], "builtin")
                self.assertEqual(manifest["availability"], "planned")
                self.assertFalse(forbidden_fields.intersection(manifest))
                self.assertFalse(
                    {"system.exec", "storage.write", "device.format"}
                    .intersection(manifest["permissions"])
                )


if __name__ == "__main__":
    unittest.main()
