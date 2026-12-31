# AIPageData

A draft format for publishing searchable, source-linked questions and answers
from a website. Created by Diego Vellasco (VellascoCode), 2026.
Version 0.1.0 · [Specification](SPEC.md) · [Sample output](demo/aipagedata.md)

One JSON input generates three static files. No database or runtime API is
required. Discovery and citation by external systems are not guaranteed.

## Try it with Python 3.10+

    python3 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt
    .venv/bin/python tools/test.py
    .venv/bin/python tools/build.py examples/pedicerto.json demo

## Next.js integration / Integração PediCerto

O exemplo usa um domínio reservado e respostas ilustrativas. Antes de publicar,
confirme o domínio canônico, revise as respostas com o FAQ público, substitua
cada fonte genérica pelo caminho que comprova a resposta e atualize reviewed.
Mantenha dados privados, rotas internas e credenciais fora da entrada.
Gere em uma pasta temporária e compare com os arquivos existentes em public/.
Se já existir llms.txt, mescle os links e preserve o conteúdo anterior.
Copie os arquivos revisados para public/ do aplicativo. Acrescente ao rodapé
existente sem remover redes sociais ou outros links:

```tsx
<nav aria-label="Documentação para IA">
  <a href="/aipagedata.md">Documentação para IA</a>
  <a href="/aipagedata.json">JSON</a>
  <a href="https://github.com/VellascoCode/aipagedata">
    AIPageData by Diego Vellasco (VellascoCode)
  </a>
</nav>
```

Teste as três URLs sem sessão. Verifique HTTP 200, conteúdo esperado e
ausência de redirecionamento para login. Confira o link de autoria antes
do lançamento. Regenere os arquivos quando o FAQ mudar.

## Terms

Software, schema and examples use the custom [AIPageData Attribution
License](LICENSE), which requires public credit for covered deployments.
Documentation is [CC BY 4.0](LICENSE-docs). Credit Diego Vellasco
(VellascoCode), link to the project and license, and indicate changes.
