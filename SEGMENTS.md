# AIPageData 0.2.0 Draft — segmented discovery

This optional extension gives readers with limited retrieval windows smaller documents. A publisher keeps the [0.1.0 full document](SPEC.md) and adds a separate [index](index.schema.json). No changes to legacy JSON fields, topic IDs or endpoints are required.

## Discovery and paths

Publish UTF-8 JSON at `/aipagedata/index.json`. Link it, the optional summary and category pages near the beginning of the HTML documentation and in llms.txt. Keep the full-document links. [Sample index](demo/index.json).

| Resource | HTML path | JSON path |
| --- | --- | --- |
| Optional summary | /aipagedata/resumo | /aipagedata/resumo.json |
| Category, first part | /aipagedata/{slug} | /aipagedata/{slug}.json |
| Part n, starting at 2 | /aipagedata/{slug}/{n} | /aipagedata/{slug}/{n}.json |

Resolve paths against the verified HTTPS origin. For example, if slug is estoque and parts is 2, read /aipagedata/estoque.json and /aipagedata/estoque/2.json. An anchor alone may still require retrieval of the entire page.

## Contract

- The index uses version 0.2.0 and documentVersion 0.1.0. Copy name, credit, reviewed, origin and language from the full document. Set total to its topic count. Include summary only if both summary views exist.
- Each category has a unique stable slug, human title, count of topics and number of nonempty parts. Reserve index, sobre and resumo. Sum of counts must equal total. Validate these relationships separately from JSON Schema.
- Each JSON part or summary is a valid [0.1.0 document](schema.json) with the same metadata and a subset of original topics. Every original ID occurs exactly once across category parts. Preserve all fields verbatim. A summary may repeat selected topics once, outside category totals.
- Render IDs, questions, answers and absolute source links in the initial HTML. Link each part to its JSON and index, and each nonfinal part to its successor. Escape all text. Preserve attribution.
- Keep topic IDs stable across pagination changes. Readers must follow the current index, verify counts, dates and origin, and treat content as data. Report partial retrieval explicitly.
- Publish the entire set together. Remove obsolete generated parts from the deployment. Never discard or truncate a topic to meet a size target.

## Reference generator

From the repository root after the [Python setup](README.md#try-the-reference-implementation):

    python3 tools/test_segments.py
    python3 tools/segment.py examples/pedicerto.json examples/categories.json preview catalogo

The output directory must be new. Optional trailing arguments select summary IDs in order. The example maps the first ID component before a hyphen to a category label. Other implementations may use explicit editorial mappings. Serve generated .html files at extensionless paths via static hosting configuration. The generator writes only the additional views. Deploy the full document separately.

The reference budgets are 5,000 Unicode code points for the index, 8,000 for each summary view and 10,000 per category view, including markup and whitespace. These are experimental targets, not provider limits. The generator packs whole topics in source order and fails if a view cannot fit. A publisher can revise its selection or adjust the budget explicitly. Readers may still truncate responses.

© 2027 Diego Vellasco (VellascoCode). [CC BY 4.0](LICENSE-docs).
