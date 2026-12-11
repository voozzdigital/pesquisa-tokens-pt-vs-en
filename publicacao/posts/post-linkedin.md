# Post para o LinkedIn

Link do artigo: https://mintislab.com.br/pesquisa/prompts-em-portugues-custam-mais-tokens
Sugestão: publicar o texto abaixo e colocar o link no primeiro comentário, ou no
próprio post (a imagem de prévia aparece sozinha). Se quiser uma imagem no post,
use `img/fig1-penalidade-por-tokenizador.png` ou `img/fig3-psicologia.png`.

---

Escrever para a IA em português custa mais caro do que em inglês?

Na MintisLab, fomos medir. Escrevemos o mesmo pedido nos dois idiomas, em 31 pares de prompts, e contamos os tokens em 9 tokenizadores públicos: OpenAI, Grok, Llama, Gemma, Qwen, DeepSeek e Mistral.

O que encontramos:

→ O mesmo pedido em português usa de 10% a 37% mais tokens, conforme o modelo.

→ O português não é mais longo: nossos textos em PT tinham só 3% mais caracteres. A diferença vem do tokenizador, que quebra palavras como "desempenho" e "equilíbrio" em vários pedaços.

→ Os tokenizadores mais novos penalizam bem menos (cerca de 10%). A escolha do modelo pesa mais que a do idioma.

E um recorte que nos interessa de perto: a psicologia.

Psicólogos usam LLMs com textos longos e técnicos em português, tanto na clínica quanto na pesquisa. Medimos anotações clínicas (fictícias) e 36 resumos reais de artigos de psicologia do SciELO. O acréscimo subiu para 15% a 53%. "Transtorno de ansiedade generalizada" ocupa 8 tokens; em inglês, 3.

Na prática, para quem usa um plano mensal, isso aparece como espaço: cabe até um terço a menos de texto por conversa. Para quem usa API, vira custo. E, na clínica, a prioridade continua sendo o sigilo dos dados do paciente.

O artigo completo, com método, limitações e uma declaração detalhada de como usamos IA na pesquisa, está no site da MintisLab. Os dados e o código são abertos, para quem quiser conferir ou reproduzir.

🔗 https://mintislab.com.br/pesquisa/prompts-em-portugues-custam-mais-tokens

#InteligenciaArtificial #Psicologia #LLM #PesquisaCientifica #CiênciaAberta
