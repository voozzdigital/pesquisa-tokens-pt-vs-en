# Diário de bordo

## 2026-12-10 — Fase 1 concluída (tokenizadores abertos)

- Projeto inspirado num post no X (@Galo2027, 10/12/2026; print em
  `docs/img/post-inspiracao.jpg`). O post não é uma pesquisa, serviu só de ponto de
  partida. Ele pergunta se o mesmo prompt em PT e EN consome os mesmos tokens no
  Claude, no Codex e no Grok, e se vale dar instruções em inglês e pedir respostas em
  português. A resposta do Grok no fio fala em "20-50% a mais", sem dados.
- Criado o corpus com 31 pares PT/EN (`data/build_prompts.py`): 6 categorias
  (code, writing, analysis, business, education, casual) × curto/médio/longo.
- Contados 7 tokenizadores. Testados e descartados por duplicidade: gpt-oss
  (contagens idênticas ao o200k) e Qwen 2.5 (idêntico ao Qwen 3 neste corpus).
- Resultado: PT custa de +10% (Gemma 3) a +34% (cl100k / Llama 3.3) mais tokens.
  O texto em PT tem só +3% de caracteres e +1% de palavras: **H1 e H2 confirmadas**.
  Tokenizadores novos e com vocabulário maior penalizam bem menos: **H3 confirmada**.
- Em todos os tokenizadores, os prompts médios (1 parágrafo) tiveram a maior
  penalidade, e os longos em geral a menor (diferença pequena: poucos pontos).

## 2026-12-10 — Escopo definido e Grok incluído

- Decisão: pesquisa simples, para o site da MintisLab, **só com tokenizadores
  públicos** (sem chave de API). Claude, Gemini e tokens de saída ficam fora por
  enquanto; `src/count_api.py` fica no repositório para uso futuro.
- Incluídos **Grok 1** (conversão comunitária Xenova do tokenizador oficial) e
  **Grok 2** (`xai-org/grok-2/tokenizer.tok.json`, formato próprio da xAI, carregado
  com tiktoken; verificado que decode(encode(x)) == x).
- Novo resultado com 9 tokenizadores: **+10% (Gemma 3) a +37% (Grok 1)**. Grok 2: +26%.
- Artigo atualizado (v0.2), incluindo a observação de que, em agentes de
  programação, a maior parte do contexto é código e saídas de ferramentas, que não
  dependem do idioma (inferência, não medida).

## 2026-12-11 — Recorte de psicologia

- Proposta de Oliver: incluir o uso de LLMs por psicólogos (clínica e pesquisa
  científica), que envolve textos longos e técnicos em PT-BR.
- Novo corpus, reportado à parte: 6 pares clínicos (anotações fictícias), 4 pares de
  pedidos de pesquisa e 36 resumos reais PT/EN do SciELO (8 revistas; Paidéia teve
  só 1 artigo elegível). Os resumos bilíngues são escritos pelos autores: par natural,
  sem tradução nossa.
- Resultado: **H5 confirmada**. Psicologia fica acima do corpus geral em todos os 9
  tokenizadores: clínica de +15% (o200k) a +52% (Grok 1); resumos SciELO de +20%
  (o200k) a +53% (Grok 1). Nos resumos, PT tem só +5% de caracteres.
- Artigo v0.3 com a seção "E para psicólogos?", incluindo o alerta sobre sigilo e LGPD
  no uso clínico. Declaração de uso de IA atualizada.

## 2026-12-11 — Revisão final e versão para publicação

- Oliver revisou os 31 pares gerais e os 10 de psicologia, sem alterações.
- Revisão final do artigo: todos os números conferidos contra `results/`; corrigida a
  faixa "10% a 30%" para "10% a 37%" na seção prática; adicionado um resumo no topo;
  seção de psicologia movida para depois das implicações gerais; tabela de psicologia
  com os 9 tokenizadores; links trocados por endereços absolutos.
- Artigo movido para `publicacao/artigo.md`, com as figuras em `publicacao/img/`.

## 2026-12-11 — Publicação

- Artigo publicado no site da MintisLab (repositório `mintislab-site`, commit na
  `main`): https://mintislab.com.br/pesquisa/prompts-em-portugues-custam-mais-tokens
  — texto completo, bloco "Como citar" (ABNT) e botão de PDF. Resumo aparece na
  seção Pesquisa da home.
- PDF e imagem de compartilhamento gerados por `publicacao/gerar_pdf_e_og.py`.
- Posts de divulgação em `publicacao/posts/` (X: post único ou fio; LinkedIn).

## 2026-12-11 — DOI

- Oliver registrou o artigo no Zenodo: DOI 10.5281/zenodo.25077421
  (https://doi.org/10.5281/zenodo.25077421).
- DOI incluído na página do site (lateral, metadados de citação e referência ABNT)
  e no PDF (cabeçalho e "Como citar"). PDF regenerado e atualizado no site.

### Próximos passos
- [x] Registrar o post de inspiração.
- [x] Incluir o Grok.
- [x] Declaração de uso de IA adicionada ao final do artigo.
- [x] Revisar os pares com um falante nativo (PT e EN).
- [x] Revisar os 10 pares de psicologia.
- [ ] (Opcional) Ampliar o corpus (ex.: 100+ pares).
- [x] Revisão final do artigo.
- [x] Tornar o repositório público (11/12/2026).
- [x] Publicar no site da MintisLab.
- [ ] Divulgar no X e no LinkedIn (`publicacao/posts/`).
- [ ] Futuro, se houver chave de API: Claude, Gemini e tokens de saída.
