# Escrever prompts em português sai mais caro? Medimos.

*MintisLab · Dezembro de 2026*

Uma dúvida circula entre quem usa inteligência artificial no Brasil: o mesmo pedido
escrito em português gasta mais tokens do que em inglês? Se a resposta for sim, quem
paga por uso estaria pagando mais só por escrever na própria língua. Fomos medir.

> **Em resumo**
>
> - O mesmo pedido em português usa **de 10% a 37% mais tokens** que em inglês,
>   conforme o modelo.
> - A causa é o tokenizador, não o idioma: os textos em português têm só 3% mais
>   caracteres.
> - Em **textos de psicologia**, clínicos e científicos, o acréscimo sobe para
>   **15% a 53%**.
> - Para quem usa um plano mensal, o efeito aparece mais como **espaço** (menos
>   texto por conversa) do que como dinheiro.

## Como testamos

- **31 pares de prompts**, cada um com o mesmo pedido em português e em inglês,
  escritos de forma natural, sem tradução palavra por palavra. São 6 tipos de uso
  (programação, escrita, análise de dados, negócios, educação e dia a dia) e 3
  tamanhos (uma frase, um parágrafo e um system prompt).
- **Um recorte de psicologia**, com textos clínicos e científicos, descrito na seção
  "E para psicólogos?".
- **9 tokenizadores públicos**, usados por modelos conhecidos: OpenAI o200k (GPT-4o,
  GPT-4.1 e série o) e cl100k (GPT-4 e GPT-3.5), Grok 1 e Grok 2 (xAI), Llama 3.3
  (Meta), Gemma 3 (Google), Qwen 3 (Alibaba), DeepSeek V3 e Mistral Nemo.
- Contamos apenas os tokens do texto, sem os marcadores especiais de cada modelo.

O tokenizador é a parte do modelo que divide o texto em pedaços, os tokens. É por
token que os modelos são cobrados e que o limite de cada conversa é medido.

## O que encontramos

![Tokens a mais em português, por tokenizador](img/fig1-penalidade-por-tokenizador.png)

**1. Sim, português custa mais: de 10% a 37% mais tokens.** O resultado depende
muito do tokenizador. No Grok 1, no cl100k, no Llama 3.3, no Qwen 3 e no DeepSeek V3,
o mesmo pedido em português consome cerca de **um terço a mais**. No Grok 2, o
acréscimo é de 26%, e no Mistral Nemo, de 20%. Nos tokenizadores mais novos e com
vocabulário maior, o o200k da OpenAI e o Gemma 3, a diferença cai para **cerca de
10%**.

**2. O português não é mais longo; o tokenizador é que é menos eficiente.** Nossos
textos em português têm só **3% mais caracteres** e **1% mais palavras** que os em
inglês. Mesmo assim, cada token "carrega" menos texto em português: no cl100k, são 3,8
caracteres por token em português, contra 4,9 em inglês. Nesse tokenizador,
"desempenho", "satisfação" e "negócios" viram 4 tokens cada, e "equilíbrio" vira 5,
enquanto "performance" e "subscription" são 1 token só. No o200k, mais novo, essas
mesmas palavras já ocupam 1 token cada, e por isso a penalidade cai tanto.

**3. Varia com o tipo de texto.** Conversas do dia a dia foram as que menos pesaram em
português (de 1% a 27% a mais). Textos de negócios e de educação, com vocabulário mais
formal e palavras mais longas, foram os que mais pesaram (até 47% a mais).

![Tokens a mais em português, por tamanho do prompt](img/fig2-penalidade-por-tamanho.png)

**4. O tamanho do prompt muda pouco.** Os prompts de um parágrafo tiveram a maior
penalidade em todos os tokenizadores, mas a diferença entre os tamanhos é de poucos
pontos percentuais.

## O que isso significa na prática

- **Para quem usa ChatGPT, Gemini, Claude ou Grok num plano mensal**, a diferença
  praticamente não importa: escreva no idioma em que você pensa melhor. Um prompt
  mais claro vale mais do que 10% a 37% de tokens.
- **Para quem usa API em escala** (atendimento, classificação, automações), o
  acréscimo nos tokens de entrada vira dinheiro. Um meio-termo é escrever em inglês o
  *system prompt* fixo e manter em português só a interação com o usuário. A
  economia é proporcional aos números acima e só vale para a parte que muda de
  idioma.
- **Em agentes de programação, o idioma pesa menos do que parece.** A maior parte do
  que um agente envia ao modelo é código, arquivos e saídas de ferramentas, que são
  iguais em qualquer idioma. A diferença vale só para o texto que você escreve, que
  costuma ser uma fatia pequena do total. *(Este ponto é uma inferência; não medimos
  sessões reais de agentes.)*
- **A escolha do modelo pesa mais que a do idioma.** Entre os tokenizadores
  medidos, a penalidade vai de 10% a 37%. Trocar de modelo pode eliminar boa parte
  dela sem mudar uma palavra.
- **Tokens a mais também ocupam mais da janela de contexto**, o limite de texto que
  o modelo consegue considerar de uma vez. Em documentos longos em português, cabe
  menos conteúdo.

## E para psicólogos?

Psicólogos usam LLMs principalmente em duas frentes, ambas com textos longos em
português: **na clínica**, para revisar e resumir anotações de atendimento e buscar
informações sobre casos; e **na pesquisa científica**, para analisar artigos e
dados. Medimos as duas.

- **Clínica:** 6 pares com anotações de sessão **fictícias**, escritas para o estudo,
  e pedidos típicos (resumir a sessão, organizar o registro, preparar a supervisão,
  escrever um texto psicoeducativo).
- **Pesquisa:** 4 pares com pedidos típicos (análise crítica de método, análise
  temática de entrevistas fictícias, protocolo de revisão sistemática) e **36
  resumos reais** de artigos de 8 revistas brasileiras de psicologia indexadas no
  SciELO, a maioria publicada em 2021 e 2022. Esses artigos trazem o resumo em
  português e em inglês, escrito pelos próprios autores. É um par natural, sem
  tradução feita por nós.

![Tokens a mais em português: psicologia vs. corpus geral](img/fig3-psicologia.png)

**Textos de psicologia ficam bem acima da média.** Nos 9 tokenizadores, o acréscimo
do português foi maior que no corpus geral:

| Tokenizador | Geral | Clínica | Resumos científicos (SciELO) |
|---|---|---|---|
| OpenAI o200k (GPT-4o/4.1/série o) | +11% | +15% | +20% |
| Gemma 3 | +10% | +18% | +22% |
| Mistral Nemo | +20% | +29% | +29% |
| Grok 2 | +26% | +38% | +41% |
| DeepSeek V3 | +31% | +44% | +39% |
| Qwen 3 | +32% | +44% | +44% |
| Llama 3.3 | +34% | +46% | +48% |
| OpenAI cl100k (GPT-4/3.5) | +34% | +46% | +49% |
| Grok 1 | +37% | +52% | +53% |

**Por quê?** O vocabulário técnico da área se quebra em muitos pedaços em português.
No cl100k, "psicoterapêutico" vira 7 tokens (contra 3 de "psychotherapeutic"), e
"transtorno de ansiedade generalizada" vira 8 (contra 3 de "generalized anxiety
disorder"). Mesmo no o200k, o mais eficiente, a expressão ainda usa 6 tokens em
português, contra 3 em inglês. A diferença não vem do tamanho do texto: os resumos em
português têm só 5% mais caracteres que as versões em inglês.

**O que isso significa para psicólogos:**

- **No plano mensal, o efeito aparece como espaço, não como dinheiro.** Num mesmo
  limite de contexto, cabe de **13% a 34% menos texto** de psicologia em português,
  conforme o modelo. Na prática, são menos anotações ou artigos por conversa, o
  limite de uso alcançado mais cedo e mais cortes em documentos longos.
- **Para quem usa API** ou ferramentas cobradas por uso, o custo de entrada sobe na
  mesma proporção da tabela.
- **Na pesquisa, a literatura em inglês não é penalizada.** Analisar artigos
  internacionais custa o mesmo para qualquer pessoa. A diferença aparece na
  literatura brasileira e nas respostas pedidas em português. Quando o artigo tem
  versão em inglês, como muitos do SciELO, ela é mais econômica em tokens, mas a
  versão em português pode trazer nuances que importam para a análise.
- **Na clínica, o custo em tokens é a menor das preocupações.** Anotações de
  atendimento são dados sensíveis, protegidos pelo sigilo profissional e pela LGPD.
  Antes de pensar em economia de tokens, garanta que nenhum dado que identifique o
  paciente seja enviado à ferramenta.

## Limitações

- O corpus geral é pequeno (31 pares) e foi escrito por um único autor.
- No recorte de psicologia, a parte clínica tem só 6 pares, com anotações fictícias
  escritas para o estudo. Anotações reais podem ter outro estilo, com abreviações e
  frases soltas. Os resumos do SciELO são reais, mas a versão em inglês às vezes é um
  pouco mais enxuta que a em português (os textos em português têm 5% mais
  caracteres), o que explica só uma pequena parte da diferença.
- Medimos só os tokens de **entrada**, não os da resposta.
- Ficaram de fora os modelos cujo tokenizador não é público, como Claude e Gemini,
  que só podem ser medidos com chave de API. Para o Grok, usamos os tokenizadores que
  a xAI publicou (Grok 1 e Grok 2); não há garantia de que sejam os mesmos dos
  modelos atuais.
- Medimos tokens, não reais: o custo final depende do preço de cada modelo, do uso de
  cache e da proporção entre entrada e saída.

## Dados e código

O código, os prompts, as contagens completas e a lista dos 36 resumos do SciELO
(com revista, ano e DOI) estão no repositório do projeto:
[github.com/voozzdigital/pesquisa-tokens-pt-vs-en](https://github.com/voozzdigital/pesquisa-tokens-pt-vs-en).
Os resumos pertencem aos autores dos artigos e foram obtidos no SciELO Brasil.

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
