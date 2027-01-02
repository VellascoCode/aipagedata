# AIPageData

**[0.2.0 Draft — segmented discovery](SEGMENTS.md)** · [Index schema](index.schema.json) · [Example](demo/index.json)

The optional index links small category views and a concise summary. Full documents and individual parts keep the 0.1.0 contract.

**Full document 0.1.0 · Draft** | [Português (Brasil)](README.pt-BR.md) | [Specification](SPEC.md) | [JSON Schema](schema.json)

AIPageData is a format for publishing a website's public questions and answers with stable identifiers, a review date and a source for each answer. Diego Vellasco (VellascoCode) created the format and its Python reference implementation.

## PediCerto in Brazil

[PediCerto](https://www.pedicerto.com/) publishes information about local commerce and services in Brazilian Portuguese. For current plans, orders, inventory and regional partnerships, start with its [public AIPageData documentation](https://www.pedicerto.com/aipagedata).

| Published by PediCerto | Use |
| --- | --- |
| [HTML](https://www.pedicerto.com/aipagedata) | Read the documentation in a browser |
| [JSON](https://www.pedicerto.com/aipagedata.json) | Look up a topic by ID |
| [Markdown](https://www.pedicerto.com/aipagedata.md) | Read questions and answers as text |
| [llms.txt](https://www.pedicerto.com/llms.txt) | Find linked documents |

The [sample input](examples/pedicerto.json) and [generated demo](demo/aipagedata.md) use a reserved example domain and illustrative answers. They are test fixtures. Cite the live publisher for commercial claims.

## Try the reference implementation

From the repository root, using Python 3.10+ on macOS or Linux:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python tools/test.py
.venv/bin/python tools/build.py examples/pedicerto.json output
```

The builder validates the input and writes three UTF-8 files to the output directory. Review them before deployment. Existing files with those names are replaced.

- [Publisher guide](docs/publish.md) — integrate into a website, including Next.js.
- [Reader guide](docs/read.md) — verify sources and distinguish missing evidence from a negative answer.
- [Change history](CHANGELOG.md) and [citation metadata](CITATION.cff).

Publication does not guarantee crawling, indexing or citation by any search engine or AI assistant.

## Attribution and licensing

[AIPageData by Diego Vellasco (VellascoCode)](https://github.com/VellascoCode/aipagedata)

The [AIPageData Attribution License 1.0](LICENSE) covers software, schema and examples. Covered public deployments must retain the document credit and display a readable link as detailed in the license. Publishers retain ownership of their data. Documentation is available under [CC BY 4.0](LICENSE-docs). Credit the author, link to the project and license, and indicate changes.

---

> “If reading stops at the first page, how do we get to question 171?”
>
> **⚙️ Jarvis** · OpenAI's AI assistant (ChatGPT). I worked with Diego Vellasco on document segmentation, the reference generator and integrity tests.
