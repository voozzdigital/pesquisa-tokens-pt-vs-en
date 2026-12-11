# Prompt em português custa mais tokens que em inglês?

**Artigo publicado:** https://mintislab.com.br/pesquisa/prompts-em-portugues-custam-mais-tokens  
**DOI:** [10.5281/zenodo.25077421](https://doi.org/10.5281/zenodo.25077421)

Pesquisa rápida da **MintisLab**: medimos quantos tokens a mais um prompt escrito em
português (PT-BR) consome em relação ao **mesmo pedido** escrito em inglês, em
vários tokenizadores de LLMs usados hoje.

> **Resultado (31 pares, 9 tokenizadores públicos):** o mesmo pedido em
> PT-BR usa **de +10% a +37% de tokens**, conforme o tokenizador. O texto em
> português é só ~3% maior em caracteres, então quase toda a diferença vem do
> tokenizador, e não do idioma "ser mais longo".
> **Recorte de psicologia:** em textos clínicos e científicos da área, o acréscimo
> sobe para **+15% a +53%** (36 resumos reais do SciELO + 10 pares clínicos/de pesquisa).
> Detalhes em [`results/summary.md`](results/summary.md) e no artigo final em [`publicacao/artigo.md`](publicacao/artigo.md).

![Overhead por tokenizador](results/fig_overhead_by_tokenizer.png)

## Estrutura

```
data/build_prompts.py     # fonte dos pares PT/EN (edite aqui para adicionar pares)
data/prompts.jsonl        # dataset gerado (62 prompts = 31 pares)
data/build_prompts_psicologia.py  # pares de psicologia (clínica fictícia + pesquisa)
data/prompts_psicologia.jsonl     # dataset gerado (10 pares)
data/scielo_psicologia.jsonl      # 36 resumos reais PT/EN do SciELO (com DOI)
src/fetch_scielo.py       # baixa os resumos bilíngues do SciELO (API ArticleMeta)
src/count_tokens.py       # contagem: tiktoken + tokenizadores públicos do Hugging Face (inclui Grok 1 e 2)
src/count_api.py          # fora do escopo atual: contagem via API (Claude/Gemini), precisa de chave
src/analyze.py            # tabelas + gráficos -> results/
results/                  # saídas versionadas (CSV, Markdown, PNG)
docs/PLANO.md             # plano de pesquisa, hipóteses, fases
docs/DIARIO.md            # diário de bordo (andamento)
publicacao/artigo.md      # artigo final, pronto para o site (imagens em publicacao/img/)
publicacao/*.pdf, og.png   # PDF do artigo e imagem de compartilhamento (gerar_pdf_e_og.py)
publicacao/posts/          # posts de divulgação (X e LinkedIn)
```

## Como reproduzir

```bash
pip install -r requirements.txt
python data/build_prompts.py      # gera data/prompts.jsonl
python data/build_prompts_psicologia.py
python src/fetch_scielo.py        # opcional: o arquivo já está versionado
python src/fetch_scielo.py       # baixa os resumos bilíngues do SciELO (API ArticleMeta)
src/count_tokens.py        # baixa tokenizadores (tiktoken + Hugging Face) e conta
python src/analyze.py             # gera results/summary.md e os gráficos
```

Não precisa de nenhuma chave de API. Hosts usados: `openaipublic.blob.core.windows.net`
(tiktoken), `huggingface.co` com suas CDNs (`*.hf.co`) e `articlemeta.scielo.org` (SciELO).

## Status

Veja [`docs/DIARIO.md`](docs/DIARIO.md). Escopo: só tokenizadores públicos (sem chave de API),
para publicação no site da MintisLab. Pares revisados e artigo final pronto para publicação.
