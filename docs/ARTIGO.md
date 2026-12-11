# Escrever prompts em português sai mais caro? Medimos.

*MintisLab, pesquisa rápida. Rascunho v0.3.*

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
- **Um recorte de psicologia**, com textos clínicos e científicos (detalhes na seção
  "E para psicólogos?").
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

## E para psicólogos?

Psicólogos usam LLMs principalmente em duas frentes, ambas com textos longos em
português: **na clínica**, para revisar e resumir anotações de atendimento e buscar
informações sobre casos; e **na pesquisa científica**, para analisar artigos e dados.
Medimos as duas.

- **Clínica:** 6 pares com anotações de sessão **fictícias**, escritas para o estudo,
  e pedidos típicos (resumir, organizar o registro, preparar supervisão, texto
  psicoeducativo).
- **Pesquisa:** 4 pares com pedidos típicos (análise crítica de método, análise
  temática de entrevistas fictícias, protocolo de revisão sistemática) e **36
  resumos reais** de artigos de 8 revistas brasileiras de psicologia indexadas no
  SciELO, a maioria publicada entre 2021 e 2022. Esses artigos trazem o resumo em
  português e em inglês, escrito pelos próprios autores. É um par natural, sem
  tradução feita por nós.

![Psicologia vs geral](../results/fig_psicologia.png)

**Textos de psicologia ficam bem acima da média.** Em todos os 9 tokenizadores, o
acréscimo do português foi maior do que no corpus geral:

| Tokenizador | Geral | Clínica | Resumos científicos (SciELO) |
|---|---|---|---|
| OpenAI o200k (GPT-4o/4.1/série o) | +11% | +15% | +20% |
| Gemma 3 | +10% | +18% | +22% |
| Grok 2 | +26% | +38% | +41% |
| OpenAI cl100k (GPT-4/3.5) | +34% | +46% | +49% |
| Grok 1 | +37% | +52% | +53% |

*Tabela completa, com os 9 tokenizadores, em `results/summary.md`.*

**Por quê?** O vocabulário técnico da área se quebra em muitos pedaços em português.
No cl100k, "psicoterapêutico" vira 7 tokens (contra 3 de "psychotherapeutic"), e
"transtorno de ansiedade generalizada" vira 8 (contra 3 de "generalized anxiety
disorder"). Mesmo no o200k, o mais eficiente, a expressão ainda usa 6 tokens em PT
contra 3 em EN. A diferença não vem do tamanho do texto: os resumos em português
têm só 5% mais caracteres que as versões em inglês.

**O que isso significa para psicólogos:**

- **No plano mensal, o efeito aparece como espaço, não como dinheiro.** Num mesmo
  limite de contexto, cabe de **13% a 34% menos texto** de psicologia em português,
  conforme o modelo. Na prática, isso significa menos anotações ou artigos por
  conversa, o limite de uso alcançado mais cedo e mais cortes em documentos longos.
- **Para quem usa API** ou ferramentas cobradas por uso, o custo de entrada sobe na
  mesma proporção da tabela.
- **Na pesquisa, a literatura em inglês não é penalizada.** Analisar artigos
  internacionais custa o mesmo para qualquer pessoa. A diferença aparece na
  literatura brasileira e nas respostas pedidas em português. Quando o artigo tem
  versão em inglês, como muitos do SciELO, ela é mais econômica em tokens. Mas a
  versão em português pode trazer nuances que importam para a análise.
- **Na clínica, o custo em tokens é a menor das preocupações.** Anotações de
  atendimento são dados sensíveis, protegidos pelo sigilo profissional e pela LGPD.
  Antes de pensar em economia de tokens, vale garantir que nenhum dado que identifique
  o paciente seja enviado à ferramenta.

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

- O corpus geral é pequeno (31 pares) e foi escrito por um único autor.
- No recorte de psicologia, a parte clínica tem só 6 pares, com anotações fictícias
  escritas para o estudo. Anotações reais podem ter outro estilo (abreviações,
  frases soltas). Os resumos do SciELO são reais, mas a versão em inglês às vezes é
  um pouco mais enxuta que a em português (os textos em PT têm 5% mais caracteres),
  o que explica só uma pequena parte da diferença.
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
- No recorte de psicologia, escreveu os 10 pares clínicos e de pesquisa, incluindo as
  anotações de sessão e os trechos de entrevista, todos fictícios. Também escolheu as
  revistas e definiu os critérios de seleção dos resumos do SciELO. Os resumos em si
  foram escritos pelos autores dos artigos, não pela IA.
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
- Propôs o recorte de psicologia, a partir do uso de LLMs por psicólogos na clínica e
  na pesquisa científica.
- Definiu o escopo: uma pesquisa simples, só com tokenizadores públicos, sem uso de
  APIs pagas, para publicação no site da MintisLab.
- Acompanhou e direcionou o trabalho ao longo do processo e criou o repositório do
  projeto.
- Revisou os 31 pares de prompts e os 10 pares de psicologia, como falante nativo de
  português, para garantir que os dois idiomas dizem a mesma coisa de forma natural.
- Revisou o artigo e é responsável pelo conteúdo publicado.

---
*Metodologia completa: [PLANO.md](PLANO.md). Dados brutos: [token_counts.csv](../results/token_counts.csv).
Resumos do SciELO usados, com revista, ano e DOI: [scielo_psicologia.jsonl](../data/scielo_psicologia.jsonl).*
