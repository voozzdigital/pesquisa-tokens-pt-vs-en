"""Conta tokens de cada prompt (PT e EN) em vários tokenizadores.

Saída: results/token_counts.csv  (uma linha por prompt x tokenizador)

Tokenizadores locais (sem custo, sem chave):
  - tiktoken: o200k_base (GPT-4o / GPT-4.1 / o-series), cl100k_base (GPT-4 / GPT-3.5)
  - Hugging Face (tokenizer.json público): ver HF_TOKENIZERS
Tokenizadores via API (opcional, precisa de chave): ver src/count_api.py

Uso:  python src/count_tokens.py
"""
from __future__ import annotations

import csv
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# corpus geral + corpus de psicologia (pares clínicos/pesquisa + resumos SciELO)
DATA_FILES = [ROOT / "data" / f for f in
              ("prompts.jsonl", "prompts_psicologia.jsonl", "scielo_psicologia.jsonl")]
OUT = ROOT / "results" / "token_counts.csv"

TIKTOKEN = {
    "OpenAI o200k (GPT-4o/4.1/o-series)": "o200k_base",
    "OpenAI cl100k (GPT-4/3.5)": "cl100k_base",
}

# nome amigável -> repositório no Hugging Face (só precisa do tokenizer.json)
# Obs.: testados e omitidos por serem idênticos a outros da lista no nosso corpus:
#   gpt-oss (openai/gpt-oss-20b) == o200k ; Qwen 2.5 == Qwen 3
HF_TOKENIZERS = {
    "Llama 3.3": "unsloth/Llama-3.3-70B-Instruct",
    "Gemma 3": "unsloth/gemma-3-27b-it",
    "Qwen 3": "Qwen/Qwen3-8B",
    "DeepSeek V3": "deepseek-ai/DeepSeek-V3",
    "Mistral Nemo": "mistralai/Mistral-Nemo-Instruct-2407",
    # conversão comunitária (Xenova) do tokenizador SentencePiece oficial do Grok-1
    "Grok 1": "Xenova/grok-1-tokenizer",
}

# Grok 2: a xAI publicou o tokenizador em formato próprio (tokenizer.tok.json:
# lista de bytes -> id, estilo tiktoken). word_split "V1" = regex do cl100k,
# como na implementação de referência do SGLang. Verificado: decode(encode(x)) == x.
GROK2_URL = "https://huggingface.co/xai-org/grok-2/resolve/main/tokenizer.tok.json"
GROK2_PAT = (r"""(?i:'s|'t|'re|'ve|'m|'ll|'d)|[^\r\n\p{L}\p{N}]?\p{L}+|\p{N}{1,3}|"""
             r""" ?[^\s\p{L}\p{N}]+[\r\n]*|\s*[\r\n]+|\s+(?!\S)|\s+""")


def load_grok2():
    import requests
    import tiktoken
    cache = ROOT / ".cache" / "grok2.tok.json"
    if not cache.exists():
        cache.parent.mkdir(exist_ok=True)
        r = requests.get(GROK2_URL, timeout=120)
        r.raise_for_status()
        cache.write_bytes(r.content)
    d = json.loads(cache.read_text())
    assert d["word_split"] == "V1"
    ranks = {bytes(t["bytes"]): t["token"] for t in d["regular_tokens"]}
    return tiktoken.Encoding(name="grok2", pat_str=GROK2_PAT, mergeable_ranks=ranks,
                             special_tokens={})


def load_tokenizers() -> dict:
    """Retorna {nome: função(texto)->n_tokens}; pula os que falharem."""
    toks = {}
    try:
        import tiktoken
        for name, enc_name in TIKTOKEN.items():
            try:
                enc = tiktoken.get_encoding(enc_name)
                toks[name] = lambda t, e=enc: len(e.encode(t))
            except Exception as exc:  # noqa: BLE001
                print(f"[skip] {name}: {exc}", file=sys.stderr)
    except ImportError:
        print("[skip] tiktoken não instalado", file=sys.stderr)

    try:
        enc = load_grok2()
        toks["Grok 2"] = lambda t, e=enc: len(e.encode(t))
    except Exception as exc:  # noqa: BLE001
        print(f"[skip] Grok 2: {str(exc)[:100]}", file=sys.stderr)

    try:
        from tokenizers import Tokenizer
        for name, repo in HF_TOKENIZERS.items():
            try:
                tk = Tokenizer.from_pretrained(repo, token=os.environ.get("HF_TOKEN"))
                # add_special_tokens=False: contamos só o texto, sem BOS/EOS
                toks[name] = lambda t, k=tk: len(k.encode(t, add_special_tokens=False).ids)
            except Exception as exc:  # noqa: BLE001
                print(f"[skip] {name} ({repo}): {str(exc)[:100]}", file=sys.stderr)
    except ImportError:
        print("[skip] tokenizers não instalado", file=sys.stderr)
    return toks


def main() -> None:
    rows = []
    for path in DATA_FILES:
        if not path.exists():
            print(f"[skip] {path.name} não encontrado", file=sys.stderr)
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                r.setdefault("corpus", "geral")
                rows.append(r)
    toks = load_tokenizers()
    if not toks:
        sys.exit("Nenhum tokenizador disponível.")
    print(f"Tokenizadores: {', '.join(toks)}")

    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["pair_id", "corpus", "category", "size", "lang", "chars", "words",
                    "tokenizer", "tokens"])
        for r in rows:
            text = r["text"]
            for name, fn in toks.items():
                w.writerow([r["pair_id"], r["corpus"], r["category"], r["size"], r["lang"],
                            len(text), len(text.split()), name, fn(text)])
    print(f"{len(rows)} prompts x {len(toks)} tokenizadores -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
