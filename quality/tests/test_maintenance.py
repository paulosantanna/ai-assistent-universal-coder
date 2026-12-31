import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
import urllib.error

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import sha
import notify
import upstream

RUN = 'https://example.test/run/1'
CLEAN = {'upstream': {'status': 'PASS'}, 'report': {}}
BROKEN = {'upstream': {'status': 'FAIL', 'reason': 'Unsupported TLC rule change: x'}, 'report': {}}


class ControlTests(unittest.TestCase):
    def lock(self, path):
        return {'controls': {path: sha(b'known')}}

    def test_prose_guidance_drift_is_repinned(self):
        self.assertEqual(upstream.verify_controls(self.lock('CONTRIBUTING.md'), lambda p: b'new'),
                         {'CONTRIBUTING.md': sha(b'new')})

    def test_every_enforced_control_still_blocks(self):
        self.assertEqual(len(upstream.CONTROLS-upstream.ADVISORY), 3)
        for path in upstream.CONTROLS-upstream.ADVISORY:
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, 'Unsupported TLC rule change'):
                upstream.verify_controls(self.lock(path), lambda p: b'new')


class DownloadTests(unittest.TestCase):
    def test_transient_failure_is_retried(self):
        with patch.object(upstream, '_download', side_effect=[urllib.error.URLError('reset'), b'ok']), patch('time.sleep'):
            self.assertEqual(upstream.download('https://api.github.com/x'), b'ok')

    def test_missing_resource_is_not_retried(self):
        missing = urllib.error.HTTPError('u', 404, 'missing', {}, None)
        with patch.object(upstream, '_download', side_effect=missing) as call, self.assertRaises(urllib.error.HTTPError):
            upstream.download('https://api.github.com/x')
        self.assertEqual(call.call_count, 1)

    def test_retries_are_bounded(self):
        with patch.object(upstream, '_download', side_effect=TimeoutError()) as call, patch('time.sleep'), self.assertRaises(TimeoutError):
            upstream.download('https://api.github.com/x')
        self.assertEqual(call.call_count, 4)


class IssueTests(unittest.TestCase):
    def run_sync(self, results, data, existing):
        calls = []

        def fake(*args):
            calls.append(args[:2])
            return json.dumps(existing) if args[:2] == ('issue', 'list') else ''

        with patch.object(notify, 'gh', fake):
            return notify.sync(results, data, RUN), calls

    def test_failure_opens_one_issue(self):
        results = {'prepare': 'failure', 'publish': 'skipped'}
        self.assertEqual(self.run_sync(results, BROKEN, [])[0], 'created')
        self.assertEqual(self.run_sync(results, BROKEN, [{'number': 7, 'title': notify.TITLE}])[0], 'updated')

    def test_clean_run_closes_the_issue(self):
        results = {'prepare': 'success', 'publish': 'success'}
        outcome, calls = self.run_sync(results, CLEAN, [{'number': 7, 'title': notify.TITLE}])
        self.assertEqual(outcome, 'closed')
        self.assertIn(('issue', 'close'), calls)

    def test_held_skill_stays_reported_on_a_green_run(self):
        data = {'upstream': {'status': 'PASS', 'held': [{'name': 'a', 'reason': 'b'}]}, 'report': {}}
        self.assertEqual(self.run_sync({'prepare': 'success', 'publish': 'success'}, data, [])[0], 'created')

    def test_cancelled_run_changes_nothing(self):
        outcome, calls = self.run_sync({'prepare': 'cancelled', 'publish': 'skipped'}, CLEAN, [])
        self.assertEqual((outcome, calls), ('ignored', []))

    def test_upstream_text_cannot_leave_the_code_block(self):
        self.assertEqual(notify.body(['``` @someone'], RUN).count('```'), 2)


if __name__ == '__main__':
    unittest.main()
