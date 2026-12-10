# Prompt em português custa mais tokens que em inglês?

Pesquisa rápida da **MintisLab**: medimos quantos tokens a mais um prompt escrito em
português (PT-BR) consome em relação ao **mesmo pedido** escrito em inglês, em
vários tokenizadores de LLMs usados hoje.

> **Resultado (31 pares, 9 tokenizadores públicos):** o mesmo pedido em
> PT-BR usa **de +10% a +37% de tokens**, conforme o tokenizador. O texto em
> português é só ~3% maior em caracteres, então quase toda a diferença vem do
> tokenizador, e não do idioma "ser mais longo".
> Detalhes em [`results/summary.md`](results/summary.md) e no rascunho do artigo em [`docs/ARTIGO.md`](docs/ARTIGO.md).

![Overhead por tokenizador](results/fig_overhead_by_tokenizer.png)

## Estrutura

```
data/build_prompts.py     # fonte dos pares PT/EN (edite aqui para adicionar pares)
data/prompts.jsonl        # dataset gerado (62 prompts = 31 pares)
src/count_tokens.py       # contagem: tiktoken + tokenizadores públicos do Hugging Face (inclui Grok 1 e 2)
src/count_api.py          # fora do escopo atual: contagem via API (Claude/Gemini), precisa de chave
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
```

Não precisa de nenhuma chave de API. Hosts usados: `openaipublic.blob.core.windows.net`
(tiktoken) e `huggingface.co` com suas CDNs (`*.hf.co`).

## Status

Veja [`docs/DIARIO.md`](docs/DIARIO.md). Escopo: só tokenizadores públicos (sem chave de API),
para publicação no site da MintisLab. Medições concluídas; falta revisar os pares e finalizar o artigo.
