# Prompt em português custa mais tokens que em inglês?

Pesquisa rápida da **MintisLab**: medimos quantos tokens a mais um prompt escrito em
português (PT-BR) consome em relação ao **mesmo pedido** escrito em inglês, em
vários tokenizadores de LLMs usados hoje.

> **Resultado preliminar (fase 1, 31 pares, 7 tokenizadores):** o mesmo pedido em
> PT-BR usa **de +10% a +34% de tokens**, conforme o tokenizador. O texto em
> português é só ~3% maior em caracteres, então quase toda a diferença vem do
> tokenizador, e não do idioma "ser mais longo".
> Detalhes em [`results/summary.md`](results/summary.md) e no rascunho do artigo em [`docs/ARTIGO.md`](docs/ARTIGO.md).

![Overhead por tokenizador](results/fig_overhead_by_tokenizer.png)

## Estrutura

```
data/build_prompts.py     # fonte dos pares PT/EN (edite aqui para adicionar pares)
data/prompts.jsonl        # dataset gerado (62 prompts = 31 pares)
src/count_tokens.py       # contagem offline: tiktoken + tokenizadores do Hugging Face
src/count_api.py          # (opcional) contagem via API: Claude e Gemini (precisa de chave)
src/analyze.py            # tabelas + gráficos -> results/
results/                  # saídas versionadas (CSV, Markdown, PNG)
docs/PLANO.md             # plano de pesquisa, hipóteses, fases
docs/DIARIO.md            # diário de bordo (andamento)
docs/ARTIGO.md            # rascunho do artigo
```

## Como reproduzir

```bash
pip install -r requirements.txt
python data/build_prompts.py      # gera data/prompts.jsonl
python src/count_tokens.py        # baixa tokenizadores (tiktoken + Hugging Face) e conta
python src/analyze.py             # gera results/summary.md e os gráficos

# opcional: modelos com tokenizador fechado
ANTHROPIC_API_KEY=... GEMINI_API_KEY=... python src/count_api.py && python src/analyze.py
```

Hosts necessários: `openaipublic.blob.core.windows.net` (tiktoken), `huggingface.co`
e CDNs (`*.hf.co`), e para a fase de API, `api.anthropic.com` e `generativelanguage.googleapis.com`.

## Status

Veja [`docs/DIARIO.md`](docs/DIARIO.md). Resumo: fase 1 (tokenizadores abertos) concluída;
fase 2 (Claude/Gemini via API) e fase 3 (tokens de saída) pendentes.
