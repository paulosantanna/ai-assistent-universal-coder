#!/usr/bin/env python3
"""Behavior tests for defensive Git signals. Secrets are built only in a temp tree."""

import json
import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from review_git_signals import review

KEY = "AKIA" + "IOSFODNN7EXAMPLE"
BANNER = "-----BEGIN " + "PRIVATE KEY-----"


class GitSignalTests(unittest.TestCase):
    def _write(self, root: Path, relative: str, text: str) -> None:
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")

    def test_smells_are_classified_and_secrets_are_not_copied(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root, "app.py", "import yaml\n" + "yaml.load(blob)\n" + "verify = False\n" + f"token = '{KEY}'\n" + BANNER + "\n" + "@ai-generated\n")
            self._write(root, "package.json", "{}\n")
            self._write(root, ".github/workflows/pr.yml", "on: [pull_request_target]\n" + "uses: actions/checkout\n" + "ref: ${{ github.event.pull_request.head.sha }}\n" + "permissions: write-all\n")
            result = review(root)
        self.assertEqual(result["status"], "ok")
        ids = {item["id"] for item in result["findings"]}
        self.assertTrue({"unsafe_yaml_load", "tls_verify_disabled", "aws_access_key", "private_key_banner", "ai_written_code", "ai_written_with_security_signal", "missing_lockfile", "untrusted_checkout_candidate", "token_write_all"} <= ids)
        encoded = json.dumps(result)
        self.assertNotIn(KEY, encoded)
        self.assertNotIn(BANNER, encoded)

    def test_safe_loader_placeholder_and_lockfile_stay_quiet(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write(root, "app.py", "yaml.load(blob, Loader=yaml.SafeLoader)\n" + "password = 'example'\n")
            self._write(root, "package.json", "{}\n")
            self._write(root, "package-lock.json", "{}\n")
            self._write(root, ".github/workflows/ci.yml", "on: [push]\npermissions:\n  contents: read\n")
            result = review(root)
        ids = {item["id"] for item in result["findings"]}
        self.assertNotIn("unsafe_yaml_load", ids)
        self.assertNotIn("assigned_secret", ids)
        self.assertNotIn("missing_lockfile", ids)
        self.assertNotIn("unpinned_token_permissions", ids)

    def test_gitignored_cache_is_skipped_and_tracked_smell_remains(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.check_call(["git", "init"], cwd=root)
            self._write(root, ".gitignore", "Library/\n")
            self._write(root, "Library/pkg/package.json", "{}\n")
            self._write(root, "app.py", "import hashlib\nhashlib.md5(b'x')\n")
            result = review(root)
        ids = {item["id"] for item in result["findings"]}
        self.assertIn("weak_md5", ids)
        self.assertNotIn("missing_lockfile", ids)
        self.assertFalse(any("Library/" in item["path"] for item in result["findings"]))

    def test_missing_directory_is_rejected(self):
        result = review(Path("this-directory-does-not-exist-secmap"))
        self.assertEqual(result["status"], "rejected")

    def test_parent_tree_is_outside_the_authorized_root(self):
        with TemporaryDirectory() as tmp:
            parent = Path(tmp)
            child = parent / "repo"
            child.mkdir()
            (parent / "secret.txt").write_text("token = '" + KEY + "'\n", encoding="utf-8")
            (child / "ok.py").write_text("x = 1\n", encoding="utf-8")
            result = review(child)
        self.assertNotIn(KEY, json.dumps(result))
        self.assertFalse(any(item["id"] == "aws_access_key" for item in result["findings"]))

    def test_symlink_escape_is_not_followed(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            outside = root.parent / "outside-secret.txt"
            outside.write_text("token = '" + KEY + "'\n", encoding="utf-8")
            try:
                (root / "linked.txt").symlink_to(outside)
            except OSError:
                self.skipTest("symlink not permitted")
            result = review(root)
            outside.unlink(missing_ok=True)
        self.assertNotIn(KEY, json.dumps(result))
        self.assertFalse(any(item["id"] == "aws_access_key" for item in result["findings"]))


if __name__ == "__main__":
    unittest.main()
