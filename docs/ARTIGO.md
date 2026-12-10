# Escrever prompts em português sai mais caro? Medimos.

*MintisLab — rascunho v0.1 (fase 1: tokenizadores abertos). Os números de Claude e
Gemini entram na fase 2.*

Uma ideia circula entre quem usa IA no Brasil: escrever o prompt em inglês
"economiza tokens". Fomos medir, com o mesmo pedido escrito nos dois idiomas.

## Como testamos

- **31 pares de prompts**, cada um com o mesmo pedido em PT-BR e em inglês,
  escritos de forma natural e não traduzidos palavra por palavra. São 6 tipos de uso
  (programação, escrita, análise de dados, negócios, educação e dia a dia) e 3
  tamanhos (uma frase, um parágrafo e um system prompt).
- **7 tokenizadores** de modelos usados hoje: OpenAI (o200k, usado no GPT-4o, no
  GPT-4.1 e na série o; e cl100k, usado no GPT-4 e no GPT-3.5), Llama 3.3, Gemma 3,
  Qwen 3, DeepSeek V3 e Mistral Nemo.
- Código e dados abertos: [repositório do projeto](../README.md).

## O que encontramos

![Overhead por tokenizador](../results/fig_overhead_by_tokenizer.png)

**1. Sim, português custa mais, de +10% a +34% de tokens.** Depende muito do
modelo. Nos tokenizadores mais antigos ou centrados em inglês (cl100k, Llama 3.3,
Qwen 3, DeepSeek V3), o mesmo pedido em PT consome cerca de **um terço a mais**. Nos
mais novos e com vocabulário maior (o200k da OpenAI e Gemma 3), a diferença cai para
**~10%**.

**2. O português não é mais longo; o tokenizador é que é menos eficiente.** Nossos
textos em PT têm só **3% mais caracteres** e **1% mais palavras** que os em inglês.
Mesmo assim, cada token "carrega" menos texto em português: no cl100k, 3,8 caracteres
por token em PT contra 4,9 em EN. No cl100k, "desempenho", "satisfação" e "negócios"
viram 4 tokens cada, e "equilíbrio" vira 5, enquanto "performance" e "subscription"
são 1 token só. No o200k, mais novo, essas mesmas palavras já são 1 token, e por isso
a penalidade cai tanto.

**3. Varia com o tipo de texto.** Conversas do dia a dia foram as mais baratas em PT
(de +1% a +27%). Textos de negócios e educação, com vocabulário mais formal e
palavras mais longas, foram os mais caros (até +44%).

![Overhead por tamanho](../results/fig_overhead_by_size.png)

**4. O tamanho do prompt muda pouco.** Prompts de um parágrafo tiveram a maior
penalidade em todos os tokenizadores, mas a diferença entre os tamanhos é de poucos
pontos percentuais.

## O que isso significa na prática

- **Para quem usa ChatGPT, Gemini ou Claude no plano mensal**, a diferença
  praticamente não importa: escreva no idioma em que você pensa melhor. Um prompt
  mais claro vale mais do que 10% de tokens.
- **Para quem usa API em escala** (atendimento, classificação, RAG), +10% a +34% nos
  tokens de entrada vira dinheiro. Um caminho intermediário é escrever o *system
  prompt* fixo em inglês e manter em português só a interação com o usuário.
- **A escolha do modelo pesa mais que a do idioma.** Trocar de um tokenizador da
  faixa de +34% para um da faixa de +10% elimina boa parte da penalidade sem mudar
  uma palavra.
- Tokens a mais também ocupam mais da **janela de contexto**: em documentos longos
  em PT, cabe menos conteúdo.

## Limitações

Corpus pequeno (31 pares) e de um único autor; medimos só tokens de **entrada**. O
custo de **saída** (a resposta em PT), que costuma ser bem mais caro por token, será
medido na próxima fase, assim como os modelos de tokenizador fechado (Claude e
Gemini).

---
*Metodologia completa: [PLANO.md](PLANO.md). Dados brutos: [token_counts.csv](../results/token_counts.csv).*
