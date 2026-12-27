import unittest, tempfile, json, csv, subprocess, sys
from pathlib import Path
from report import analyze

class Acceptance(unittest.TestCase):
    def test_counts(self):
        r=analyze(Path('sample.log'))
        self.assertEqual((r['lines'],r['malformed'],r['matched']),(7,2,5))
        self.assertEqual(r['levels'],dict(INFO=1,WARNING=1,ERROR=2,CRITICAL=1))
        self.assertEqual(r['hours'],{'2026-12-24 10':3,'2026-12-25 11':2})
        self.assertEqual(r['top_errors'][0],('Queue timeout',2))
    def test_exports(self):
        cmd=[sys.executable,'report.py','sample.log','--keyword','TIME','--level','ERROR']
        self.assertEqual(json.loads(subprocess.check_output(cmd))['matched'],2)
        rows=list(csv.reader(subprocess.check_output(cmd+['--format','csv'],text=True).splitlines()))
        self.assertIn(['top_errors','text: Queue timeout','2'],rows)
        self.assertIn(['summary','matched','2'],rows)
    def test_encoding(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.txt'
            p.write_bytes(b'2026-12-25 23:59:59 ERROR bad\xff\n')
            r=analyze(p)
            self.assertEqual((r['damaged_utf8_lines'],r['matched']),(1,1))
    def test_missing(self):
        r=subprocess.run([sys.executable,'report.py','missing.log'],capture_output=True)
        self.assertEqual(r.returncode,2)
        self.assertNotIn(b'Traceback',r.stderr)
