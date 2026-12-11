# Resultados — tokens PT-BR vs EN

Base: 31 pares de prompts equivalentes (mesmo pedido em PT-BR e EN).

## Por tokenizador

`extra_pt_%` = tokens a mais no total em PT; `*_taxa` = PT/EN por par.

| tokenizer                          |   tokens_en |   tokens_pt |   extra_pt_% |   mediana_taxa |   min_taxa |   max_taxa |   chars_por_token_en |   chars_por_token_pt |
|:-----------------------------------|------------:|------------:|-------------:|---------------:|-----------:|-----------:|---------------------:|---------------------:|
| Grok 1                             |        1366 |        1870 |        36.9  |           1.42 |       0.95 |       1.71 |                 4.79 |                 3.61 |
| OpenAI cl100k (GPT-4/3.5)          |        1339 |        1794 |        33.98 |           1.34 |       1.06 |       1.67 |                 4.88 |                 3.76 |
| Llama 3.3                          |        1339 |        1789 |        33.61 |           1.34 |       1.06 |       1.67 |                 4.88 |                 3.77 |
| Qwen 3                             |        1347 |        1775 |        31.77 |           1.33 |       0.94 |       1.62 |                 4.85 |                 3.8  |
| DeepSeek V3                        |        1336 |        1752 |        31.14 |           1.33 |       0.94 |       1.58 |                 4.89 |                 3.85 |
| Grok 2                             |        1334 |        1686 |        26.39 |           1.26 |       0.94 |       1.62 |                 4.9  |                 4    |
| Mistral Nemo                       |        1359 |        1626 |        19.65 |           1.17 |       0.83 |       1.57 |                 4.81 |                 4.15 |
| OpenAI o200k (GPT-4o/4.1/o-series) |        1315 |        1455 |        10.65 |           1.1  |       0.85 |       1.54 |                 4.97 |                 4.64 |
| Gemma 3                            |        1372 |        1505 |         9.69 |           1.09 |       0.79 |       1.46 |                 4.77 |                 4.49 |

## Tokens a mais em PT (%), por categoria

| tokenizer                          |   analysis |   business |   casual |   code |   education |   writing |
|:-----------------------------------|-----------:|-----------:|---------:|-------:|------------:|----------:|
| DeepSeek V3                        |         37 |         39 |       25 |     25 |          36 |        30 |
| Gemma 3                            |         14 |          9 |        1 |     10 |          13 |        13 |
| Grok 1                             |         44 |         43 |       26 |     30 |          47 |        37 |
| Grok 2                             |         32 |         29 |       16 |     24 |          34 |        26 |
| Llama 3.3                          |         39 |         39 |       26 |     28 |          44 |        30 |
| Mistral Nemo                       |         24 |         24 |       13 |     15 |          27 |        19 |
| OpenAI cl100k (GPT-4/3.5)          |         39 |         40 |       27 |     28 |          44 |        31 |
| OpenAI o200k (GPT-4o/4.1/o-series) |         10 |         12 |        5 |     11 |          16 |        12 |
| Qwen 3                             |         36 |         38 |       25 |     26 |          39 |        30 |

## Tokens a mais em PT (%), por tamanho do prompt

| tokenizer                          |   short |   medium |   long |
|:-----------------------------------|--------:|---------:|-------:|
| DeepSeek V3                        |      28 |       35 |     29 |
| Gemma 3                            |       9 |       12 |      9 |
| Grok 1                             |      34 |       43 |     34 |
| Grok 2                             |      27 |       29 |     24 |
| Llama 3.3                          |      35 |       39 |     30 |
| Mistral Nemo                       |      20 |       21 |     19 |
| OpenAI cl100k (GPT-4/3.5)          |      36 |       39 |     30 |
| OpenAI o200k (GPT-4o/4.1/o-series) |      10 |       13 |      9 |
| Qwen 3                             |      31 |       37 |     28 |

## Diferença de tamanho do texto (independe do tokenizador)

- Caracteres: PT tem +3% vs EN
- Palavras: PT tem +1% vs EN

## Psicologia: tokens a mais em PT (%)

Clínica e pedidos de pesquisa: pares escritos para o estudo (anotações fictícias).
Resumos científicos: resumos reais PT/EN de artigos de psicologia no SciELO Brasil.

| tokenizer                          |   Geral [n=31] |   Psicologia: clínica [n=6] |   Psicologia: pedidos de pesquisa [n=4] |   Psicologia: resumos científicos (SciELO) [n=36] |
|:-----------------------------------|---------------:|----------------------------:|----------------------------------------:|--------------------------------------------------:|
| Grok 1                             |             37 |                          52 |                                      46 |                                                53 |
| OpenAI cl100k (GPT-4/3.5)          |             34 |                          46 |                                      41 |                                                49 |
| Llama 3.3                          |             34 |                          46 |                                      41 |                                                48 |
| Qwen 3                             |             32 |                          44 |                                      38 |                                                44 |
| DeepSeek V3                        |             31 |                          44 |                                      35 |                                                39 |
| Grok 2                             |             26 |                          38 |                                      37 |                                                41 |
| Mistral Nemo                       |             20 |                          29 |                                      23 |                                                29 |
| OpenAI o200k (GPT-4o/4.1/o-series) |             11 |                          15 |                                      15 |                                                20 |
| Gemma 3                            |             10 |                          18 |                                      18 |                                                22 |

- Resumos SciELO: PT tem +5% de caracteres e +3% de palavras vs EN
