import unittest, tempfile
from pathlib import Path
from unittest.mock import Mock
from sentinel import handle
class TestSentinel(unittest.TestCase):
    def test_policy(self):
        with tempfile.TemporaryDirectory() as d:
            audit=Path(d)/'audit'; run=Mock()
            self.assertEqual(handle({'kind':'service_down'},True,runner=run,audit=audit)['status'],'dry_run')
            self.assertEqual(handle({'kind':'unknown'},True,runner=run,audit=audit)['status'],'review_required')
            run.assert_not_called()
            self.assertEqual(len(audit.read_text().splitlines()),2)
    def test_recovery(self):
        with tempfile.TemporaryDirectory() as d:
            run=Mock(); run.return_value.returncode=0
            self.assertEqual(handle({'kind':'service_down','service':'sentinel-demo'},True,runner=run,audit=Path(d)/'audit')['status'],'recovered')
            self.assertEqual(run.call_count,2)
