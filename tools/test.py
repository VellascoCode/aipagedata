import json
from copy import deepcopy
from build import ROOT, CHECK, validate, build
from tempfile import TemporaryDirectory
from pathlib import Path
from jsonschema import ValidationError

data = json.loads((ROOT / "examples/pedicerto.json").read_text(encoding="utf8"))
CHECK.check_schema(CHECK.schema)
with TemporaryDirectory() as folder:
    build(data, Path(folder))
    for name in ["aipagedata.md", "aipagedata.json", "llms.txt"]:
        output = (Path(folder) / name).read_bytes()
        assert output == (ROOT / "demo" / name).read_bytes()
        assert data["credit"].encode() in output
for key, value in [("credit",""),("version","2"),("reviewed","2026-02-31"),
                   ("origin","http://invalid.example"),("secret","test"),
                   ("topics",data["topics"]*2),("source","//example.org"),
                   ("source","/private?token=x"),("answer","<script>")]:
    bad = deepcopy(data)
    target = bad["topics"][0] if key in ("source","answer") else bad
    target[key] = value
    try:
        validate(bad)
    except (ValueError, ValidationError):
        continue
    raise AssertionError(key)
print("PASS: schema, three snapshots with credit, nine invalid inputs")
