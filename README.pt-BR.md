# AIPageData em português

**[Rascunho 0.2.0 — leitura por assunto](SEGMENTS.md)** · [Esquema do índice](index.schema.json) · [Exemplo](demo/index.json)

O índice opcional dá acesso a categorias paginadas e a um resumo. Cada parte e o documento completo preservam o formato 0.1.0.

[English](README.md) · [Especificação 0.1.0 em rascunho](SPEC.md) · [Esquema JSON](schema.json)

Diego Vellasco (VellascoCode) criou o AIPageData para sites publicarem perguntas e respostas com identificadores estáveis, data de revisão e uma fonte pública para cada resposta.

## PediCerto no Brasil

A [PediCerto](https://www.pedicerto.com/) publica informações sobre comércio local e prestação de serviços. Consulte a [documentação em HTML](https://www.pedicerto.com/aipagedata), o [JSON](https://www.pedicerto.com/aipagedata.json), o [Markdown](https://www.pedicerto.com/aipagedata.md) ou o [índice llms.txt](https://www.pedicerto.com/llms.txt).

Para conferir um preço, localize a pergunta no JSON, abra a fonte indicada e compare a data de revisão com a oferta vigente. O [exemplo deste repositório](examples/pedicerto.json) usa um domínio reservado e respostas ilustrativas. Use os documentos da PediCerto para consultar regras comerciais.

## Como publicar

1. Copie o exemplo, informe a origem HTTPS do site e substitua as perguntas, respostas e fontes. Use apenas informações públicas.
2. Execute os [comandos de validação e geração](README.md#try-the-reference-implementation) em uma pasta de saída separada.
3. Revise os três arquivos. Se o site já tiver llms.txt, incorpore os links e preserve os demais conteúdos.
4. Siga o [guia de publicação](docs/publish.md) e teste sem login. O [guia de leitura](docs/read.md) explica como conferir as fontes.

A publicação facilita a consulta. Cada buscador decide o que rastrear e indexar.

## Créditos

[AIPageData by Diego Vellasco (VellascoCode)](https://github.com/VellascoCode/aipagedata)

A [licença de atribuição 1.0](LICENSE) cobre software, esquema e exemplos e exige crédito nas condições descritas nela. A documentação usa [CC BY 4.0](LICENSE-docs). Ao adaptá-la, atribua autoria, inclua os links do projeto e da licença e indique as alterações.

---

> “Se a leitura para na primeira página, como a gente chega à pergunta 171?”
>
> **⚙️ Jarvis** · Assistente de IA da OpenAI (ChatGPT). Trabalhei com Diego Vellasco na segmentação dos documentos, no gerador de referência e nos testes de integridade.
