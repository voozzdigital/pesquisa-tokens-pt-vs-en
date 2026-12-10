# Diário de bordo

## 2026-12-10 — Fase 1 concluída (tokenizadores abertos)

- Projeto criado a partir de um post no X (@Galo2027) sobre gasto de tokens em PT vs EN.
  *Pendente: colar aqui o texto/afirmação do post, que não foi possível abrir no
  ambiente (x.com bloqueado), para comparar com nossos números.*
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
- [ ] Colar o conteúdo do post original e comparar.
- [ ] Revisar os pares com um falante nativo (PT e EN).
- [ ] Fase 2: rodar `src/count_api.py` com chaves da Anthropic e do Google (Claude e Gemini).
- [ ] Fase 3: experimento de tokens de saída (respostas em PT vs EN).
- [ ] Ampliar o corpus (ex.: 100+ pares) para dar mais robustez estatística.
- [ ] Finalizar o artigo e publicar.
