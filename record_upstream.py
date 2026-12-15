"""Record one observable preview pixel using the original banana3 blending function."""
import ast
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

source = Path(sys.argv[1]).read_bytes()
pin = "b7ab5d33e3cd4e82f5f5a2b0a1a9ff2bc26fe4cf7cc96d395592b24a091821eb"
if hashlib.sha256(source).hexdigest() != pin:
    raise ValueError("Original renderer digest mismatch")
tree = ast.parse(source)
tree.body = [node for node in tree.body if isinstance(node, ast.FunctionDef)
             and node.name == "alpha_blend_over"]
scope = {"np": np}
exec(compile(tree, sys.argv[1], "exec"), scope)
if len(sys.argv) > 2:
    pixel = json.loads(sys.argv[2])
    frame = np.zeros((1, 1, 3), dtype=np.float32)
    rgba = np.array([[pixel]], dtype=np.float32) / 255.0
    scope["alpha_blend_over"](frame, rgba)
    print(json.dumps((frame * 255).astype(np.uint8)[0, 0].tolist()))
else:
    import subprocess
    cases = []
    for i, alpha in enumerate([0, 1, 2, 3, 7, 15, 31, 47, 63, 79, 95, 111,
                               127, 128, 143, 159, 175, 191, 207, 223, 239, 254, 255]):
        rgba = [255, 255 * (i % 2), 255 * (i % 3 == 0), alpha]
        run = subprocess.run([sys.executable, __file__, sys.argv[1], json.dumps(rgba)],
                             capture_output=True, text=True, check=True)
        cases.append(json.dumps(dict(input=rgba, output=json.loads(run.stdout),
                                     exit=run.returncode, source_sha256=pin)))
    Path("tests/upstream_cases.jsonl").write_text("\n".join(cases) + "\n")
