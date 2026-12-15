import json
from pathlib import Path
from reference import check
p=Path("tests/self_cases.jsonl")
p.parent.mkdir(exist_ok=True)
p.write_text("".join(json.dumps({"seed":i,"input":i,"output":check(i,False),"exit":0})+"\n" for i in range(24)))


