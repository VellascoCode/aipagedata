# Publishing AIPageData

For shorter retrieval windows, add the [optional 0.2.0 index and category views](../SEGMENTS.md) alongside the full document.

Maintain one reviewed input. Keep an ID when correcting an answer and assign a new ID when its meaning changes. Link to the public page that substantiates each answer. Exclude private dashboards, credentials and customer records.

Run the [quick start](../README.md#try-the-reference-implementation) with your own input and a temporary output directory. Check the diff before copying files. Merge existing llms.txt links. In Next.js, use public/ for static files or generate responses from the same source in route handlers. Give each URL one owner.

| Path | Media type |
| --- | --- |
| /aipagedata.json | application/json |
| /aipagedata.md | text/markdown |
| /llms.txt | text/plain |

For a browser edition, render the questions, answers and sources in the initial HTML at /aipagedata. Include this canonical page in your sitemap. Add links to the existing footer without removing other navigation. The following example assumes that the browser edition exists.

```tsx
<nav aria-label="Public documentation">
  <a href="/aipagedata">AIPageData documentation</a>
  <a href="/aipagedata.json">JSON</a>
  <a href="/aipagedata.md">Markdown</a>
  <a href="/llms.txt">llms.txt</a>
  <a href="https://github.com/VellascoCode/aipagedata">
    AIPageData by Diego Vellasco (VellascoCode)
  </a>
</nav>
```

Test unauthenticated GET requests. Check the final URL, status, media type and body. A login or challenge page can also return HTTP 200. Compare a known answer across formats and open its source. Track search indexing separately.

© 2026 Diego Vellasco (VellascoCode). [CC BY 4.0](../LICENSE-docs).
