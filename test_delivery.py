from pathlib import Path
from PIL import Image
import base64,json,re,tempfile,unittest
import app

class Delivery(unittest.TestCase):
    def test_output(self):
        paths=sorted(Path("examples").glob("*.png"))
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)
            app.export(paths,dest)
            page=(dest/"overlay.html").read_text()
            data=re.findall('base64,([^"]+)',page)
            self.assertEqual([base64.b64decode(x,validate=True) for x in data],[p.read_bytes() for p in paths])
            with Image.open(dest/"preview.webp") as im:
                self.assertGreater(im.n_frames,1)
