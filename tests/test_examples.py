import importlib.util
import ipaddress
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "freshness_check", ROOT / "examples" / "freshness_check.py"
)
freshness = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(freshness)


class FreshnessTests(unittest.TestCase):
    def test_timestamp_formats(self):
        self.assertEqual(
            freshness.parse_timestamp("2026-12-14T12:00:00.000+0000"),
            freshness.parse_timestamp("2026-12-14T12:00:00Z"),
        )

    def test_classification_boundary(self):
        self.assertEqual(freshness.classify(300, 300), "fresh")
        self.assertEqual(freshness.classify(301, 300), "stale")

    def test_last_complete_alert(self):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "alerts.json"
            path.write_text('{"timestamp":"2026-12-14T12:00:00Z"}\n{"partial"')
            alert, _ = freshness.last_alert(str(path))
            self.assertEqual(alert["timestamp"], "2026-12-14T12:00:00Z")


class FixtureTests(unittest.TestCase):
    def test_windows_jsonl_is_synthetic(self):
        path = ROOT / "examples" / "fixtures" / "windows-events.jsonl"
        events = [json.loads(line) for line in path.read_text().splitlines()]
        self.assertTrue(events)
        self.assertTrue(all(event["synthetic"] for event in events))

    def test_fixture_addresses_are_documentation_ranges(self):
        allowed = [
            ipaddress.ip_network("192.0.2.0/24"),
            ipaddress.ip_network("198.51.100.0/24"),
            ipaddress.ip_network("203.0.113.0/24"),
        ]
        for path in (ROOT / "examples" / "fixtures").glob("*.log"):
            for value in re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", path.read_text()):
                address = ipaddress.ip_address(value)
                self.assertTrue(any(address in network for network in allowed), value)


if __name__ == "__main__":
    unittest.main()
