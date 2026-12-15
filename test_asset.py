import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from PIL import Image
import app

class Checks(unittest.TestCase):
    def test_readme(self):
        for block in re.findall(r"```bash\n(.*?)```",Path("README.md").read_text(),re.S):
            for line in block.splitlines():
                if line.startswith("python app.py "):
                    subprocess.run([sys.executable,*line.split()[1:]],check=True)
    def test_notice(self):
        for source in json.loads(Path("sources.json").read_text()):
            self.assertIn(source["repo"],Path("NOTICE").read_text(encoding="utf-8"))
    def test_bad_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            cmd=[sys.executable,"app.py","missing-input.png","--out",tmp]
            p=subprocess.run(cmd,capture_output=True,text=True)
            self.assertEqual(p.returncode,2)
            self.assertEqual(len(p.stderr.splitlines()),1)
            self.assertFalse(list(Path(tmp).iterdir()))
    def test_cases(self):
        from reference import check
        cases=[json.loads(line) for line in Path("tests/self_cases.jsonl").read_text().splitlines()]
        for case in cases:
            with self.subTest(case=case["seed"]):
                probe = subprocess.run(
                    [sys.executable, "-c",
                     "import json, sys; from reference import check; print(json.dumps(check(int(sys.argv[1]), True)))",
                     str(case["seed"])], capture_output=True, text=True)
                self.assertEqual(probe.returncode, case["exit"], probe.stderr)
                self.assertEqual(json.loads(probe.stdout), case["output"])
        print(f"{len(cases)}/{len(cases)} recorded reference cases")

