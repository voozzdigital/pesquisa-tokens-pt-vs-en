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

### Próximos passos
- [x] Registrar o post de inspiração.
- [ ] Incluir o Grok (verificar se o tokenizador da xAI é público no Hugging Face; senão, usar a API).
- [ ] Testar o cenário do post: instruções em EN + resposta em PT vs tudo em PT (fase 3).
- [ ] Simular o custo mensal de um dev usando agentes 8h/dia (tokens/dia × preço × overhead medido).
- [ ] Revisar os pares com um falante nativo (PT e EN).
- [ ] Fase 2: rodar `src/count_api.py` com chaves da Anthropic e do Google (Claude e Gemini).
- [ ] Fase 3: experimento de tokens de saída (respostas em PT vs EN).
- [ ] Ampliar o corpus (ex.: 100+ pares) para dar mais robustez estatística.
- [ ] Finalizar o artigo e publicar.
