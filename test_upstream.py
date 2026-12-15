import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image


class UpstreamPreview(unittest.TestCase):
    def test_config_to_preview_pixel(self):
        # No normalized fields. Sample the centered region common to every offset.
        cases = Path("tests/upstream_cases.jsonl").read_text().splitlines()
        self.assertEqual(len(cases), 23)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            layers = root / "layers"
            layers.mkdir()
            Image.new("RGBA", (64, 16), "black").save(layers / "z.png")
            config = root / "config.json"
            config.write_text(json.dumps({"layers": [{"file": "z.png"}, {"file": "눈.png"}]}))
            for line in cases:
                case = json.loads(line)
                with self.subTest(pixel=case["input"]):
                    fg = Image.new("RGBA", (64, 16))
                    fg.paste(tuple(case["input"]), (8, 2, 56, 14))
                    fg.save(layers / "눈.png")
                    dest = root / str(case["input"][3])
                    run = subprocess.run([sys.executable, "app.py", "--config", str(config),
                                          "--layers-dir", str(layers), "--out", str(dest)],
                                         capture_output=True, text=True)
                    self.assertEqual(run.returncode, case["exit"], run.stderr)
                    with Image.open(dest / "preview.webp") as preview:
                        self.assertEqual(list(preview.convert("RGB").getpixel((32, 8))), case["output"])
        print(f"{len(cases)}/{len(cases)} upstream blend cases")
