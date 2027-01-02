"""Emit an optional AIPageData 0.2.0 discovery index and small static views."""
import json
import re
import sys
from html import escape
from pathlib import Path

from build import ROOT, CHECK, validate

INDEX_CHECK = type(CHECK)(
    json.loads((ROOT / "index.schema.json").read_text(encoding="utf8")),
    format_checker=CHECK.format_checker,
)


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n"


def render(data, title, items, path, next_path=None):
    origin = data["origin"]
    credit = data["credit"]
    url = origin + path
    body = [
        '<!doctype html><html lang="' + data["language"] + '"><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width,initial-scale=1">',
        f'<title>{escape(title)} | {escape(data["name"])}</title>',
        f'<link rel="canonical" href="{url}">',
        f'<link rel="alternate" type="application/json" href="{url}.json">',
        f'<main><h1>{escape(title)}</h1><p>{escape(data["name"])} · {data["reviewed"]}</p>',
        f'<a href="{origin}/aipagedata/index.json">Index</a> <a href="{url}.json">JSON</a>',
    ]
    if next_path:
        body.append(f'<a rel="next" href="{origin}{next_path}">Next →</a>')
    for item in items:
        key = item["id"]
        source = origin + item["source"]
        body.append(
            f'<article id="{key}"><code>{key}</code><h2>{escape(item["question"])}</h2>'
            f'<p>{escape(item["answer"])}</p><a href="{source}">{source}</a></article>'
        )
    body.append(f'</main><footer><a href="{credit.split()[-1]}">{escape(credit)}</a></footer></html>')
    return "\n".join(body) + "\n", encode(dict(data, topics=items))


def generate(data, labels, summary_ids=(), limit=10000):
    validate(data)
    if not isinstance(labels, dict) or not labels:
        raise ValueError("Expected a nonempty slug-to-label object")
    buckets = {}
    for slug, label in labels.items():
        if not re.fullmatch("[a-z][a-z0-9-]*", slug) or slug in {"sobre", "resumo", "index"}:
            raise ValueError("Invalid or reserved category slug")
        if not isinstance(label, str) or not label.strip():
            raise ValueError("Missing category label")
        buckets[slug] = []
    by_id = {t["id"]: t for t in data["topics"]}
    for key, item in by_id.items():
        slug = key.split("-")[0]
        if slug not in buckets:
            raise ValueError("Unmapped topic: " + key)
        buckets[slug].append(item)
    index = {k: data[k] for k in ("credit", "origin", "language", "reviewed", "name")}
    index.update(version="0.2.0", documentVersion=data["version"], total=len(by_id), categories=[])
    files = {}

    def emit(path, pair, cap):
        if max(map(len, pair)) > cap:
            raise ValueError("View too large: " + path)
        files[path + ".html"], files[path + ".json"] = pair

    for slug, items in buckets.items():
        if not items:
            raise ValueError("Empty category: " + slug)
        root = "/aipagedata/" + slug
        pages = [[]]
        for item in items:
            candidate = pages[-1] + [item]
            size = len(pages)
            path = root if size == 1 else f"{root}/{size}"
            pair = render(data, labels[slug], candidate, path, f"{root}/{size + 1}")
            if max(map(len, pair)) > limit and pages[-1]:
                pages.append([item])
            else:
                pages[-1] = candidate
        for n, page in enumerate(pages, 1):
            path = root if n == 1 else f"{root}/{n}"
            following = f"{root}/{n+1}" if n < len(pages) else None
            emit(path, render(data, labels[slug], page, path, following), limit)
        index["categories"].append(dict(slug=slug, title=labels[slug], count=len(items), parts=len(pages)))
    if summary_ids:
        selected = [by_id[key] for key in summary_ids]
        validate(dict(data, topics=selected))
        index["summary"] = "/aipagedata/resumo"
        emit(index["summary"], render(data, data["name"], selected, index["summary"]), 8000)
    INDEX_CHECK.validate(index)
    files["/aipagedata/index.json"] = encode(index)
    if len(files["/aipagedata/index.json"]) > 5000:
        raise ValueError("Index exceeds the reference budget")
    return files


if __name__ == "__main__":
    source, mapping, destination, *ids = sys.argv[1:]
    output = generate(json.loads(Path(source).read_text(encoding="utf8")),
                      json.loads(Path(mapping).read_text(encoding="utf8")), ids)
    root = Path(destination)
    root.mkdir(parents=True, exist_ok=False)
    for url, content in output.items():
        target = root / url.lstrip("/")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content.encode("utf8"))
