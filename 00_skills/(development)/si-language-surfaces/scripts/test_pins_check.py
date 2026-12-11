import json
import unittest

import pins_check


class PinsCheckTest(unittest.TestCase):
    def test_curriculum_file_passes(self):
        result = pins_check.check_pins(pins_check.load_pins())
        self.assertEqual(result["errors"], [])
        self.assertGreater(result["verified"], 0)
        self.assertGreater(result["uncertain"], 0)
        self.assertTrue(result["ok"])

    def test_verified_without_version_fails(self):
        data = {
            "checked": "2026-12-11",
            "pins": [
                {
                    "id": "x",
                    "version": None,
                    "status": "verified",
                    "source_url": "https://example.com",
                    "note": "missing",
                }
            ],
        }
        result = pins_check.check_pins(data)
        self.assertFalse(result["ok"])
        self.assertIn("x: verified pin needs a version", result["errors"])

    def test_uncertain_with_version_fails(self):
        data = {
            "checked": "2026-12-11",
            "pins": [
                {
                    "id": "y",
                    "version": "1",
                    "status": "uncertain",
                    "source_url": "https://example.com",
                    "note": "guess",
                }
            ],
        }
        result = pins_check.check_pins(data)
        self.assertFalse(result["ok"])

    def test_checked_date_is_the_mission_date(self):
        raw = json.loads(pins_check.pins_path().read_text(encoding="utf-8"))
        self.assertEqual(raw["checked"], "2026-12-11")


if __name__ == "__main__":
    unittest.main()
