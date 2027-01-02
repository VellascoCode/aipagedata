"""Check round trips, pagination, escaping and fail-closed behavior."""
import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from unittest import TestCase

from build import ROOT, validate
from segment import generate, INDEX_CHECK


class Reader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "article":
            self.ids.append(dict(attrs)["id"])
        if tag == "a" and dict(attrs).get("rel") == "next":
            self.links.append(dict(attrs)["href"])


def check(data, labels, selected, limit=10000):
    files = generate(data, labels, selected, limit)
    idx = json.loads(files["/aipagedata/index.json"])
    INDEX_CHECK.validate(idx)
    recovered = {}
    for cat in idx["categories"]:
        root = "/aipagedata/" + cat["slug"]
        count = 0
        for n in range(1, cat["parts"] + 1):
            path = root if n == 1 else f"{root}/{n}"
            page = json.loads(files[path + ".json"])
            validate(page)
            parser = Reader()
            parser.feed(files[path + ".html"])
            assert parser.ids == [t["id"] for t in page["topics"]]
            assert parser.links == ([data["origin"] + root + "/" + str(n + 1)] if n < cat["parts"] else [])
            for item in page["topics"]:
                assert item["id"] not in recovered
                recovered[item["id"]] = item
                count += 1
        assert count == cat["count"]
    assert recovered == {t["id"]: t for t in data["topics"]}
    assert len(recovered) == idx["total"]
    if selected:
        summary = json.loads(files[idx["summary"] + ".json"])
        validate(summary)
        assert summary["topics"] == [recovered[key] for key in selected]
    print(len(recovered), "topics,", len(labels), "categories,", sum(c["parts"] for c in idx["categories"]), "parts,", len(selected), "summary IDs")
    return files


if __name__ == "__main__":
    def read(path):
        return json.loads(Path(path).read_text(encoding="utf8"))

    data = read(ROOT / "examples/pedicerto.json")
    labels = read(ROOT / "examples/categories.json")
    out = check(data, labels, ["catalogo"])
    assert out["/aipagedata/index.json"] == (ROOT / "demo/index.json").read_text(encoding="utf8")
    many = dict(data, topics=[dict(data["topics"][0], id=f"test-{i}", answer="A & B " * 100) for i in range(8)])
    split = check(many, {"test": "Test"}, [], 2100)
    assert "A &amp; B" in split["/aipagedata/test/2.html"]
    case = TestCase()
    case.assertRaises(ValueError, generate, data, {"other": "Other"})
    case.assertRaises(ValueError, generate, data, labels, [], 10)
    case.assertRaises(ValueError, generate, data, labels, ["catalogo", "catalogo"])
    case.assertRaises(ValueError, generate, data, {"../test": "X"})
    if len(sys.argv) > 1:
        check(read(sys.argv[1]), read(sys.argv[2]), sys.argv[3:])
    print("PASS")
