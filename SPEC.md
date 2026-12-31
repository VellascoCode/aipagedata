# AIPageData 0.1.0 — draft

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
