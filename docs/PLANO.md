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
- **H4 (fase 3):** respostas geradas em PT também custam mais tokens de saída, que
  costumam ser 3–5x mais caros que os de entrada.

## Método

1. **Corpus paralelo**: 31 pares de prompts (6 categorias × 3 tamanhos: curto,
   médio, longo/system prompt). Cada par é o mesmo pedido escrito de forma
   idiomática nos dois idiomas, sem tradução literal.
2. **Contagem de tokens de entrada** em tokenizadores abertos (tiktoken o200k e
   cl100k, Llama 3.3, Gemma 3, Qwen 3, DeepSeek V3, Mistral Nemo), sem tokens
   especiais (BOS/EOS).
3. **Métrica**: taxa PT/EN por par e taxa agregada (soma PT / soma EN), por
   tokenizador, categoria e tamanho. Também chars/token e diferença de caracteres e
   palavras, para separar "texto maior" de "tokenizador menos eficiente" (H2).
4. **Fase 2**: modelos com tokenizador fechado (Claude, Gemini) pelos endpoints
   gratuitos de contagem (`count_tokens` / `countTokens`), descontando o overhead
   fixo da mensagem.
5. **Fase 3**: pedir a mesma tarefa em PT e EN para 2–3 modelos e medir os tokens de
   saída (`usage.output_tokens`), com N repetições por prompt por causa da
   variabilidade. Opcional: avaliar se a qualidade muda.

## Limitações conhecidas

- Corpus pequeno (31 pares), escrito por um único autor. Precisa de revisão por
  falantes nativos e, de preferência, ampliação (ex.: pares do FLORES-200 ou de
  prompts reais anonimizados).
- O estilo da tradução muda o resultado: um PT mais prolixo infla a taxa. Os pares
  foram escritos para soar naturais nos dois idiomas.
- Tokenizadores evoluem: vale registrar a versão/data de cada um (ver DIARIO.md).
- Custo real depende de preço por token, cache e proporção entrada/saída. Aqui
  medimos tokens, não reais.

## Entregáveis

- Repositório reproduzível (este).
- Artigo curto para o blog/LinkedIn da MintisLab (`docs/ARTIGO.md`).
- 2 gráficos prontos para post.
