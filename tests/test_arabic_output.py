import os
import subprocess
import sys
import tempfile
import unittest

from _load import ROOT

TOOLS = ["replica-brand/sweep.py", "replica-design/contrast.py", "replica-diff/imgdiff.py",
         "replica-diff/parity.py", "replica-entrepreneur/reviews.py", "replica-launch/listing.py"]
NOTE = "\u0645\u0644\u0627\u062d\u0638\u0629"


def run(tool, *args):
    """Run a tool the way a Windows console with a legacy code page does."""
    env = dict(os.environ, PYTHONIOENCODING="cp1252", PYTHONUTF8="0")
    return subprocess.run([sys.executable, os.path.join(ROOT, tool)] + list(args),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)


class ArabicOutput(unittest.TestCase):
    def test_parity_prints_arabic_notes(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "features.csv")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write("feature,area,priority,original,clone,notes\n"
                         "Add a todo,todos,must,yes,no,%s\n" % NOTE)
            out = run("replica-diff/parity.py", path)
        self.assertNotIn(b"Traceback", out.stderr)
        self.assertIn(NOTE, out.stdout.decode("utf-8"))

    def test_every_tool_survives_an_arabic_argument(self):
        for tool in TOOLS:
            out = run(tool, "--%s" % NOTE)
            self.assertNotIn(b"UnicodeEncodeError", out.stderr, tool)
            out.stderr.decode("utf-8")


if __name__ == "__main__":
    unittest.main()
