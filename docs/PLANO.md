# Plano de pesquisa

## Origem

Inspirado num post no X ([print](img/post-inspiracao.jpg)) que perguntava se
brasileiros gastam mais com IA por escreverem em português, citando Claude, Codex e
Grok e o uso de agentes por 8h/dia. O post não traz dados; esta pesquisa busca medir.

## Pergunta

Escrever prompts em português, em vez de inglês, aumenta o consumo de tokens (e
portanto o custo e o uso da janela de contexto)? Quanto, e em quais modelos?

## Hipóteses

- **H1:** o mesmo pedido em PT-BR gera mais tokens de entrada que em EN.
- **H2:** a diferença vem principalmente do tokenizador (vocabulário treinado com
  predominância de inglês), e não do português ser mais verboso.
- **H3:** tokenizadores mais novos e com vocabulário maior/multilíngue (ex.: o200k,
  Gemma) reduzem essa penalidade.

## Escopo

Pesquisa simples, para o site da MintisLab: **só tokenizadores públicos**, que
rodam localmente e sem chave de API. Modelos de tokenizador fechado (Claude, Gemini)
e a medição de tokens de saída ficam fora por enquanto.

- **H5 (psicologia):** textos clínicos e científicos de psicologia, com vocabulário
  técnico, têm penalidade maior que a média.

## Método

1. **Corpus paralelo**: 31 pares de prompts (6 categorias × 3 tamanhos: curto,
   médio, longo/system prompt). Cada par é o mesmo pedido escrito de forma
   idiomática nos dois idiomas, sem tradução literal.
2. **Contagem de tokens de entrada** em 9 tokenizadores públicos: tiktoken o200k e
   cl100k, Grok 1 e Grok 2 (xAI), Llama 3.3, Gemma 3, Qwen 3, DeepSeek V3 e Mistral
   Nemo, sem tokens especiais (BOS/EOS).
3. **Métrica**: taxa PT/EN por par e taxa agregada (soma PT / soma EN), por
   tokenizador, categoria e tamanho. Também chars/token e diferença de caracteres e
   palavras, para separar "texto maior" de "tokenizador menos eficiente" (H2).
4. **Recorte de psicologia**: 6 pares clínicos (anotações de sessão fictícias +
   pedidos), 4 pares de pedidos de pesquisa e 36 resumos reais PT/EN de 8 revistas
   brasileiras de psicologia no SciELO (`src/fetch_scielo.py`: artigos com idioma
   original PT, resumo nos dois idiomas, ≥ 80 palavras, até 5 por revista, em ordem
   de PID). Reportado à parte, sem misturar com o corpus geral.
5. **Futuro (fora do escopo atual, precisa de chave de API)**: modelos com
   tokenizador fechado (Claude, Gemini) via `src/count_api.py`, e tokens de saída
   (respostas em PT vs EN).

## Limitações conhecidas

- Corpus pequeno (31 pares), escrito por um único autor. Precisa de revisão por
  falantes nativos e, de preferência, ampliação (ex.: pares do FLORES-200 ou de
  prompts reais anonimizados).
- O estilo da tradução muda o resultado: um PT mais prolixo infla a taxa. Os pares
  foram escritos para soar naturais nos dois idiomas.
- Tokenizadores evoluem: vale registrar a versão/data de cada um (ver DIARIO.md).
- Grok: usamos os tokenizadores publicados pela xAI (Grok 1, via conversão
  comunitária Xenova, e Grok 2, oficial). Não sabemos se os modelos atuais do Grok
  usam o mesmo tokenizador.
- Custo real depende de preço por token, cache e proporção entrada/saída. Aqui
  medimos tokens, não reais.

## Entregáveis

- Repositório reproduzível (este).
- Artigo curto para o blog/LinkedIn da MintisLab (`docs/ARTIGO.md`).
- 2 gráficos prontos para post.
