"""Validate a public knowledge document and emit static companion files."""
import json
import re
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schema.json").read_text(encoding="utf8"))
CHECK = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


def validate(data):
    CHECK.validate(data)
    ids = [item["id"] for item in data["topics"]]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate topic id")
    for item in data["topics"]:
        if ".." in item["source"].split("/"):
            raise ValueError("Invalid source path")


def escape(value):
    return re.sub(r"([^\w\s])", r"\\\1", value)


def build(data, target):
    validate(data)
    origin = data["origin"]
    title = escape(data["name"])
    lines = ["# " + title, data["credit"], data["language"] + " | " + data["reviewed"]]
    for item in data["topics"]:
        lines.extend(["## " + escape(item["question"]), escape(item["answer"]),
                      "<" + origin + item["source"] + ">"])
    target.mkdir(exist_ok=True, parents=True)
    files = {
        "aipagedata.json": json.dumps(data, ensure_ascii=False, indent=2),
        "aipagedata.md": "\n\n".join(lines),
        "llms.txt": f"# {title}\n\n> Public documentation\n\n## AIPageData\n\n- [Markdown]({origin}/aipagedata.md)\n- [JSON]({origin}/aipagedata.json)\n\n" + data["credit"]
    }
    for name, content in files.items():
        (target / name).write_text(content + "\n", encoding="utf8")


if __name__ == "__main__":
    source, destination = sys.argv[1:]
    build(json.loads(Path(source).read_text(encoding="utf8")), Path(destination))
