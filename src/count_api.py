"""(Opcional) Conta tokens de INPUT via APIs oficiais, para modelos cujo
tokenizador não é público (Claude, Gemini).

- Claude:  POST /v1/messages/count_tokens  (gratuito; precisa ANTHROPIC_API_KEY)
- Gemini:  models.countTokens              (gratuito; precisa GEMINI_API_KEY)

Atenção: a API conta a mensagem inteira (inclui alguns tokens fixos de
formatação do chat). Para isolar o texto, subtraímos a contagem de uma
mensagem com um único caractere ("."), medida uma vez por modelo.

Saída: acrescenta linhas em results/token_counts.csv (mesmo formato).

Uso:  ANTHROPIC_API_KEY=... python src/count_api.py
"""
from __future__ import annotations

import csv
import json
import os
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "prompts.jsonl"
OUT = ROOT / "results" / "token_counts.csv"

CLAUDE_MODELS = os.environ.get("CLAUDE_MODELS", "claude-sonnet-5-5,claude-haiku-5-5").split(",")
GEMINI_MODELS = os.environ.get("GEMINI_MODELS", "gemini-2.5-flash").split(",")


def claude_counter(model: str):
    key = os.environ["ANTHROPIC_API_KEY"]

    def raw(text: str) -> int:
        r = requests.post(
            "https://api.anthropic.com/v1/messages/count_tokens",
            headers={"x-api-key": key, "anthropic-version": "2023-06-01",
                     "content-type": "application/json"},
            json={"model": model, "messages": [{"role": "user", "content": text}]},
            timeout=30,
        )
        r.raise_for_status()
        return r.json()["input_tokens"]

    base = raw(".") - 1
    return lambda t: raw(t) - base


def gemini_counter(model: str):
    key = os.environ["GEMINI_API_KEY"]

    def raw(text: str) -> int:
        r = requests.post(
            f"https://generativelanguage.googleapis.com/v1beta/models/{model}:countTokens",
            params={"key": key},
            json={"contents": [{"parts": [{"text": text}]}]},
            timeout=30,
        )
        r.raise_for_status()
        return r.json()["totalTokens"]

    return raw


def main() -> None:
    counters = {}
    if os.environ.get("ANTHROPIC_API_KEY"):
        for m in CLAUDE_MODELS:
            counters[f"Claude ({m.strip()})"] = claude_counter(m.strip())
    if os.environ.get("GEMINI_API_KEY"):
        for m in GEMINI_MODELS:
            counters[f"Gemini ({m.strip()})"] = gemini_counter(m.strip())
    if not counters:
        raise SystemExit("Defina ANTHROPIC_API_KEY e/ou GEMINI_API_KEY.")

    rows = [json.loads(l) for l in DATA.read_text(encoding="utf-8").splitlines() if l.strip()]
    # remove contagens antigas destes tokenizadores para não duplicar
    existing = []
    if OUT.exists():
        with OUT.open(encoding="utf-8") as f:
            existing = [r for r in csv.DictReader(f) if r["tokenizer"] not in counters]
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["pair_id", "category", "size", "lang", "chars",
                                          "words", "tokenizer", "tokens"])
        w.writeheader()
        w.writerows(existing)
        for r in rows:
            for name, fn in counters.items():
                w.writerow({"pair_id": r["pair_id"], "category": r["category"], "size": r["size"],
                            "lang": r["lang"], "chars": len(r["text"]),
                            "words": len(r["text"].split()), "tokenizer": name,
                            "tokens": fn(r["text"])})
    print(f"OK: {', '.join(counters)}")


if __name__ == "__main__":
    main()
