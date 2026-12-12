import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import compare
import geolib


class ComparisonTests(unittest.TestCase):
    def test_sample(self):
        hosts = compare.sample(ROOT / "config/sample-v1.txt")
        critical = geolib.read_hosts_file(ROOT / "config/critical.txt")
        self.assertTrue(critical)
        self.assertFalse(set(hosts).intersection(critical))

    def test_rule_types(self):
        rules = [("domain", "a.org"), ("full", "b.org"), ("regexp", r"^c\.org$")]
        misses, hits = compare.evaluate(rules, ["x.a.org", "x.b.org", "c.org"], ["b.org", "aa.org"])
        self.assertEqual(misses, ["x.b.org"])
        self.assertEqual(hits, ["b.org"])
