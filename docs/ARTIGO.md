# Escrever prompts em português sai mais caro? Medimos.

*MintisLab, pesquisa rápida. Rascunho v0.2.*

Uma dúvida circula entre quem usa IA no Brasil: o mesmo pedido em português gasta
mais tokens do que em inglês? Se sim, quem paga por uso (API, agentes) estaria
pagando mais só por escrever na própria língua. Fomos medir, com o mesmo pedido
escrito nos dois idiomas.

## Como testamos

- **31 pares de prompts**, cada um com o mesmo pedido em PT-BR e em inglês,
  escritos de forma natural, sem tradução palavra por palavra. São 6 tipos de uso
  (programação, escrita, análise de dados, negócios, educação e dia a dia) e 3
  tamanhos (uma frase, um parágrafo e um system prompt).
- **9 tokenizadores públicos**, usados por modelos conhecidos: OpenAI o200k (GPT-4o,
  GPT-4.1 e série o) e cl100k (GPT-4 e GPT-3.5), Grok 1 e Grok 2 (xAI), Llama 3.3
  (Meta), Gemma 3 (Google), Qwen 3 (Alibaba), DeepSeek V3 e Mistral Nemo.
- Contamos apenas os tokens do texto, sem os marcadores especiais de cada modelo.
- Código e dados abertos no repositório do projeto.

## O que encontramos

![Overhead por tokenizador](../results/fig_overhead_by_tokenizer.png)

**1. Sim, português custa mais: de +10% a +37% de tokens.** Depende muito do
tokenizador. No Grok 1, no cl100k, no Llama 3.3, no Qwen 3 e no DeepSeek V3, o mesmo
pedido em PT consome cerca de **um terço a mais**. No Grok 2 o acréscimo é de **+26%**,
e no Mistral Nemo, de +20%. Nos tokenizadores mais novos e com vocabulário maior,
o200k da OpenAI e Gemma 3, a diferença cai para **cerca de 10%**.

**2. O português não é mais longo; o tokenizador é que é menos eficiente.** Nossos
textos em PT têm só **3% mais caracteres** e **1% mais palavras** que os em inglês.
Mesmo assim, cada token "carrega" menos texto em português: no cl100k são 3,8
caracteres por token em PT, contra 4,9 em EN. No cl100k, "desempenho", "satisfação"
e "negócios" viram 4 tokens cada, e "equilíbrio" vira 5, enquanto "performance" e
"subscription" são 1 token só. No o200k, mais novo, essas mesmas palavras já são 1
token, e por isso a penalidade cai tanto.

**3. Varia com o tipo de texto.** Conversas do dia a dia foram as mais baratas em PT
(de +1% a +27%). Textos de negócios e educação, com vocabulário mais formal e
palavras mais longas, foram os mais caros (até +47%).

![Overhead por tamanho](../results/fig_overhead_by_size.png)

**4. O tamanho do prompt muda pouco.** Prompts de um parágrafo tiveram a maior
penalidade em todos os tokenizadores, mas a diferença entre os tamanhos é de poucos
pontos percentuais.

## O que isso significa na prática

- **Para quem usa ChatGPT, Gemini, Claude ou Grok no plano mensal**, a diferença
  praticamente não importa: escreva no idioma em que você pensa melhor. Um prompt
  mais claro vale mais do que 10% a 30% de tokens.
- **Para quem usa API em escala** (atendimento, classificação, automações), o
  acréscimo nos tokens de entrada vira dinheiro. Um meio-termo é escrever o
  *system prompt* fixo em inglês e manter em português só a interação com o usuário.
  A economia é proporcional aos números acima, e só vale para a parte que você troca
  de idioma.
- **Em agentes de programação, o idioma pesa menos do que parece.** A maior parte do
  que um agente envia ao modelo é código, arquivos e saídas de ferramentas, que são
  iguais em qualquer idioma. A diferença de 10% a 37% vale só para o texto que você
  escreve, que costuma ser uma fatia pequena do total. *(Este ponto é uma inferência;
  não medimos sessões reais de agentes.)*
- **A escolha do modelo pesa mais que a do idioma.** Entre os tokenizadores que
  medimos, a penalidade varia de 10% a 37%. Trocar de modelo pode eliminar boa parte
  dela sem mudar uma palavra.
- Tokens a mais também ocupam mais da **janela de contexto**: em documentos longos
  em PT, cabe menos conteúdo.

## Limitações

- O corpus é pequeno (31 pares) e foi escrito por um único autor.
- Medimos só os tokens de **entrada**, não os da resposta.
- Ficaram de fora os modelos cujo tokenizador não é público (Claude, Gemini e as
  versões atuais do Grok e do GPT), que só podem ser medidos com chave de API. Para o
  Grok, usamos os tokenizadores que a xAI publicou (Grok 1 e Grok 2). Não há
  garantia de que sejam os mesmos dos modelos atuais.
- Medimos tokens, não reais: o custo final depende do preço de cada modelo, do uso de
  cache e da proporção entre entrada e saída.

## Declaração de uso de IA

Esta pesquisa foi feita com uso intenso de inteligência artificial. Para ser
transparente, descrevemos abaixo o que a IA fez e o que ficou com a pessoa
responsável.

**Ferramenta usada:** Claude (Anthropic), por meio do Claude Code, um assistente de
programação que executa código num ambiente na nuvem.

**O que a IA fez:**

- Desenhou a metodologia (hipóteses, métricas, categorias e tamanhos dos prompts).
- Escreveu os 31 pares de prompts nos dois idiomas, em português e em inglês.
- Escolheu os tokenizadores testados e escreveu todo o código de contagem, análise e
  gráficos.
- Executou as medições e gerou as tabelas e os gráficos.
- Redigiu este artigo, o plano de pesquisa e o diário de bordo.

**Como os números foram obtidos:** nenhum número deste artigo foi estimado ou
"respondido" pela IA. Todas as contagens vêm da execução direta dos tokenizadores
públicos de cada modelo sobre o texto dos prompts, um processo determinístico: o
mesmo texto gera sempre a mesma contagem. O código e os dados brutos estão no
repositório para qualquer pessoa conferir e reproduzir.

**Correções feitas durante o processo:** na primeira versão do texto, a IA citou
como exemplos palavras ("você", "não", "informações") que, ao serem conferidas no
tokenizador, não se quebravam em vários tokens. Os exemplos foram trocados por
palavras verificadas antes da publicação.

**Papel de Oliver Reinis (MintisLab):**

- Teve a ideia da pesquisa, a partir de um post no X sobre o tema.
- Definiu o escopo: uma pesquisa simples, só com tokenizadores públicos, sem uso de
  APIs pagas, para publicação no site da MintisLab.
- Acompanhou e direcionou o trabalho ao longo do processo e criou o repositório do
  projeto.
- Revisou os 31 pares de prompts, como falante nativo de português, para garantir
  que os dois idiomas dizem a mesma coisa de forma natural.
- Revisou o artigo e é responsável pelo conteúdo publicado.

---
*Metodologia completa: [PLANO.md](PLANO.md). Dados brutos: [token_counts.csv](../results/token_counts.csv).*
