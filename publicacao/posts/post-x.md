# Post para o X

Link do artigo: https://mintislab.com.br/pesquisa/prompts-em-portugues-custam-mais-tokens
A imagem de prévia (og.png) aparece sozinha quando o link é colado.

## Opção 1 — post único

Escrever prompt em português gasta mais tokens que em inglês?

Medimos em 9 tokenizadores: de +10% a +37%. Em textos de psicologia, até +53%.

A culpa não é do idioma (o texto em PT é só 3% maior). É do tokenizador.

Artigo, dados e código abertos:
https://mintislab.com.br/pesquisa/prompts-em-portugues-custam-mais-tokens

## Opção 2 — fio (4 posts)

**1/4**
Brasileiro paga mais caro por IA só por escrever em português?

Medimos o mesmo pedido em PT e em EN em 9 tokenizadores públicos (OpenAI, Grok, Llama, Gemma, Qwen, DeepSeek, Mistral).

Resultado: português usa de 10% a 37% mais tokens. 🧵

**2/4**
O texto em português é só 3% maior em caracteres. A diferença vem do tokenizador.

No cl100k (GPT-4), "desempenho" vira 4 tokens e "equilíbrio", 5. "Performance" é 1 só.

Nos tokenizadores mais novos (o200k, Gemma 3), a penalidade cai para ~10%.

**3/4**
Em textos de psicologia, é pior: anotações clínicas e resumos científicos do SciELO ficaram entre +15% e +53%.

"Transtorno de ansiedade generalizada" = 8 tokens. "Generalized anxiety disorder" = 3.

**4/4**
No plano mensal, isso aparece como menos texto por conversa, não como dinheiro. Na API, vira custo.

E na clínica, o mais importante continua sendo o sigilo dos dados.

Artigo completo, dados e código:
https://mintislab.com.br/pesquisa/prompts-em-portugues-custam-mais-tokens
