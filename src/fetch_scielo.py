"""Baixa resumos bilíngues (PT e EN) de artigos de psicologia do SciELO Brasil.

Os resumos em PT e EN são escritos/aprovados pelos próprios autores, então formam
um corpus paralelo natural, sem tradução feita por nós.

Seleção (determinística e reprodutível):
  - revistas brasileiras de psicologia indexadas no SciELO (JOURNALS);
  - artigos processados a partir de FROM_DATE;
  - só artigos com resumo em PT e em EN e idioma original PT;
  - até PER_JOURNAL artigos por revista, na ordem do identificador (PID).

Fonte: API ArticleMeta do SciELO (https://articlemeta.scielo.org).
Saída: data/scielo_psicologia.jsonl (um registro por idioma, com PID, DOI e revista
para citação). Conteúdo SciELO: ver a licença de cada artigo (em geral CC BY).

Uso:  python src/fetch_scielo.py
"""
from __future__ import annotations

import json
import re
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "scielo_psicologia.jsonl"
API = "https://articlemeta.scielo.org/api/v1"

JOURNALS = {
    "1414-9893": "Psicologia: Ciência e Profissão",
    "0102-3772": "Psicologia: Teoria e Pesquisa",
    "0103-6564": "Psicologia USP",
    "0103-166X": "Estudos de Psicologia (Campinas)",
    "0102-7182": "Psicologia & Sociedade",
    "0103-863X": "Paidéia (Ribeirão Preto)",
    "1413-8271": "Psico-USF",
    "1413-7372": "Psicologia em Estudo",
}
FROM_DATE = "2022-01-01"
PER_JOURNAL = 5

LABEL = re.compile(r"^\s*(resumo|abstract)\s*[:.]?\s*", re.I)


def get(url: str, **params) -> dict:
    for attempt in range(4):
        try:
            r = requests.get(url, params=params, timeout=60)
            r.raise_for_status()
            return r.json()
        except Exception:  # noqa: BLE001
            if attempt == 3:
                raise
            time.sleep(2 * (attempt + 1))
    return {}


def first(field, default=""):
    return field[0].get("_", default) if field else default


def main() -> None:
    rows = []
    for issn, name in JOURNALS.items():
        ids = get(f"{API}/article/identifiers/", collection="scl", issn=issn,
                  limit=200, **{"from": FROM_DATE})
        codes = sorted(o["code"] for o in ids.get("objects", []))
        kept = 0
        for code in codes:
            if kept >= PER_JOURNAL:
                break
            art = get(f"{API}/article/", collection="scl", code=code).get("article", {})
            if first(art.get("v40")) != "pt":
                continue
            abstracts = {a.get("l"): LABEL.sub("", a.get("a", "")).strip()
                         for a in art.get("v83", [])}
            if not (abstracts.get("pt") and abstracts.get("en")):
                continue
            pt, en = abstracts["pt"], abstracts["en"]
            if len(pt.split()) < 80:  # descarta resumos curtos demais/truncados
                continue
            kept += 1
            meta = {"pair_id": f"scielo-{code}", "corpus": "psicologia",
                    "category": "psi_cientifico", "size": "abstract",
                    "journal": name, "pid": code, "doi": first(art.get("v237")),
                    "year": first(art.get("v65"))[:4]}
            rows.append({**meta, "lang": "pt", "text": pt})
            rows.append({**meta, "lang": "en", "text": en})
        print(f"{name}: {kept} artigos")
    OUT.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n",
                   encoding="utf-8")
    print(f"{len(rows) // 2} pares -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
