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
DATA = ROOT / "data" / "prompts.jsonl"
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
}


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
    rows = [json.loads(l) for l in DATA.read_text(encoding="utf-8").splitlines() if l.strip()]
    toks = load_tokenizers()
    if not toks:
        sys.exit("Nenhum tokenizador disponível.")
    print(f"Tokenizadores: {', '.join(toks)}")

    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["pair_id", "category", "size", "lang", "chars", "words", "tokenizer", "tokens"])
        for r in rows:
            text = r["text"]
            for name, fn in toks.items():
                w.writerow([r["pair_id"], r["category"], r["size"], r["lang"],
                            len(text), len(text.split()), name, fn(text)])
    print(f"{len(rows)} prompts x {len(toks)} tokenizadores -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
