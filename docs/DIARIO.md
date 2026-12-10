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

### Próximos passos
- [x] Registrar o post de inspiração.
- [x] Incluir o Grok.
- [x] Declaração de uso de IA adicionada ao final do artigo.
- [ ] Revisar os pares com um falante nativo (PT e EN) — em andamento, por Oliver.
- [ ] (Opcional) Ampliar o corpus (ex.: 100+ pares).
- [ ] Revisão final do artigo e publicação no site da MintisLab.
- [ ] Futuro, se houver chave de API: Claude, Gemini e tokens de saída.
