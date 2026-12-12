import argparse
import sys
import unittest
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_host


class CheckHostTest(unittest.TestCase):
    def test_normalization(self):
        self.assertEqual(check_host.hostname("ЯНДЕКС.РФ."), "xn--d1acpjx3f.xn--p1ai")
        for value in ("https://example.org", "example.org:443", "127.0.0.1", ""):
            with self.subTest(value=value), self.assertRaises(argparse.ArgumentTypeError):
                check_host.hostname(value)

    def test_tag_specific_matches(self):
        tags = {"ADS": [("full", "example.org")],
                "ADS-STRICT": [("domain", "example.org")]}
        output = StringIO()
        with patch.object(check_host.geolib, "read_dat", return_value=tags), \
                patch.object(sys, "argv", ["check_host.py", "test.dat", "A.Example.org."]), \
                redirect_stdout(output):
            check_host.main()
        self.assertEqual(output.getvalue().splitlines(), [
            "ads\ta.example.org\tнет совпадений",
            "ads-strict\ta.example.org\tdomain:example.org",
        ])

    def test_missing_tag_fails(self):
        with patch.object(check_host.geolib, "read_dat", return_value={"ADS": [("domain", "a.org")]}), \
                patch.object(sys, "argv", ["check_host.py", "test.dat", "a.org"]), \
                redirect_stderr(StringIO()), self.assertRaises(SystemExit) as exc:
            check_host.main()
        self.assertEqual(exc.exception.code, 2)
