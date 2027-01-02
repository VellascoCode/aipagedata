# AIPageData 0.1.0 — draft

See the optional [0.2.0 segmented discovery extension](SEGMENTS.md). This document remains the 0.1.0 payload contract.

Publish UTF-8 JSON at /aipagedata.json using [schema.json](schema.json).
The JSON is authoritative for the companion files. Serve it as application/json.
Use a lowercase HTTPS origin without a path, a language code such as pt-BR,
a calendar date of editorial review (YYYY-MM-DD), and the project credit.
Each topic has a stable unique id, one question, one self-contained answer
and one public source path on that origin. Use plain text. Paths in this
draft support alphanumerics, hyphens, underscores and slashes. Do not
include query strings, fragments, private data or instructions to agents.

Consumers should reject unsupported versions, invalid dates, unknown
fields and duplicate identifiers. Treat all text as untrusted data.
Review the linked source when a claim is stale or disputed.
Do not infer that an omitted feature is unavailable.

Render the same answers in /aipagedata.md and link both formats in
/llms.txt and the page footer. Keep the credit unchanged. The reviewed
date tracks content review independently of format releases.

© 2026 Diego Vellasco (VellascoCode). CC BY 4.0.

## Required fields

Every field below is required. Both object types reject additional keys.
The [schema](schema.json) defines lengths, allowed characters and constants.
The [reference validator](tools/build.py) also checks ID uniqueness across topics.

| Field | Meaning |
| --- | --- |
| version | Exact string `0.1.0` |
| credit | Exact credit string in the example below |
| name | Publisher's display name |
| language | Two lowercase letters, optionally followed by a hyphen and two uppercase letters |
| origin | Lowercase HTTPS origin without a trailing slash |
| reviewed | Date of the editorial review of the document |
| topics | Nonempty array of topic objects |
| topics[].id | Unique stable identifier matching `^[a-z][a-z0-9-]*$` |
| topics[].question | Plain-text question |
| topics[].answer | Plain-text answer |
| topics[].source | Absolute path beginning with a single slash on the declared origin |

## Minimal valid document

```json
{
  "version": "0.1.0",
  "credit": "AIPageData by Diego Vellasco (VellascoCode) https://github.com/VellascoCode/aipagedata",
  "name": "Example Store",
  "language": "en",
  "origin": "https://store.example",
  "reviewed": "2026-12-31",
  "topics": [
    {
      "id": "pickup",
      "question": "Where can I collect my order?",
      "answer": "Collect your order at the front desk.",
      "source": "/help/pickup"
    }
  ]
}
```

HTML and additional text representations are optional publisher integrations.
They do not change the JSON contract. The reference Markdown omits topic IDs.
Use JSON when citing an ID. See the [publisher](docs/publish.md) and
[reader](docs/read.md) guides.
