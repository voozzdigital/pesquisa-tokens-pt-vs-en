"""Analisa results/token_counts.csv e gera tabelas + gráficos.

Métrica principal: "taxa PT/EN" = tokens em PT / tokens em EN para o mesmo
pedido. 1.30 significa que o prompt em português custou 30% mais tokens.

Saídas:
  results/summary.md                (tabelas em Markdown, prontas para o artigo)
  results/summary_by_tokenizer.csv
  results/fig_overhead_by_tokenizer.png
  results/fig_overhead_by_size.png
  results/fig_psicologia.png        (seção de psicologia)

Uso:  python src/analyze.py
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"

# paleta de referência (validada para daltonismo) — ver docs/METODOLOGIA.md
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"


def load() -> pd.DataFrame:
    df = pd.read_csv(RES / "token_counts.csv")
    if "corpus" not in df:
        df["corpus"] = "geral"
    wide = df.pivot_table(index=["pair_id", "corpus", "category", "size", "tokenizer"],
                          columns="lang", values=["tokens", "chars", "words"]).reset_index()
    wide.columns = ["_".join(c).strip("_") for c in wide.columns]
    wide["ratio"] = wide["tokens_pt"] / wide["tokens_en"]
    return wide


def summarize(w: pd.DataFrame) -> pd.DataFrame:
    g = w.groupby("tokenizer")
    s = pd.DataFrame({
        "tokens_en": g["tokens_en"].sum(),
        "tokens_pt": g["tokens_pt"].sum(),
        "mediana_taxa": g["ratio"].median(),
        "min_taxa": g["ratio"].min(),
        "max_taxa": g["ratio"].max(),
        "chars_por_token_en": g["chars_en"].sum() / g["tokens_en"].sum(),
        "chars_por_token_pt": g["chars_pt"].sum() / g["tokens_pt"].sum(),
    })
    s["taxa_agregada"] = s["tokens_pt"] / s["tokens_en"]
    s["extra_pt_%"] = (s["taxa_agregada"] - 1) * 100
    return s.sort_values("taxa_agregada", ascending=False)


def style(ax):
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=TEXT2, length=0)
    ax.xaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def fig_by_tokenizer(s: pd.DataFrame) -> None:
    d = s.sort_values("extra_pt_%")
    fig, ax = plt.subplots(figsize=(8, 0.5 * len(d) + 1.4), dpi=200)
    bars = ax.barh(d.index, d["extra_pt_%"], color=BLUE, height=0.6)
    for b, v in zip(bars, d["extra_pt_%"]):
        ax.text(b.get_width() + 0.6, b.get_y() + b.get_height() / 2, f"+{v:.0f}%",
                va="center", fontsize=9, color=TEXT)
    style(ax)
    ax.set_xlabel("Tokens a mais em português vs. o mesmo pedido em inglês (%)", color=TEXT2)
    ax.set_title("Quanto um prompt em PT-BR custa a mais, por tokenizador",
                 loc="left", color=TEXT, fontsize=12, fontweight="bold")
    ax.set_xlim(0, d["extra_pt_%"].max() * 1.15)
    fig.tight_layout()
    fig.savefig(RES / "fig_overhead_by_tokenizer.png")
    plt.close(fig)


def fig_by_size(w: pd.DataFrame, order: list[str]) -> None:
    sizes = [("short", "Curto (1 frase)", ORANGE), ("medium", "Médio (1 parágrafo)", AQUA),
             ("long", "Longo (system prompt)", BLUE)]
    agg = w.groupby(["tokenizer", "size"])[["tokens_pt", "tokens_en"]].sum()
    agg["extra"] = (agg["tokens_pt"] / agg["tokens_en"] - 1) * 100
    fig, ax = plt.subplots(figsize=(8, 0.55 * len(order) + 2.0), dpi=200)
    for i, tk in enumerate(order):
        vals = [agg.loc[(tk, sz), "extra"] for sz, *_ in sizes if (tk, sz) in agg.index]
        ax.plot([min(vals), max(vals)], [i, i], color=GRID, lw=2, zorder=1)
    for sz, label, color in sizes:
        xs = [agg.loc[(tk, sz), "extra"] for tk in order]
        ax.scatter(xs, range(len(order)), s=55, color=color, label=label, zorder=2,
                   edgecolors="white", linewidths=1.5)
    ax.set_yticks(range(len(order)), order)
    style(ax)
    ax.set_xlabel("Tokens a mais em português (%)", color=TEXT2)
    ax.set_title("O custo extra muda com o tamanho do prompt?",
                 loc="left", color=TEXT, fontsize=12, fontweight="bold")
    ax.set_xlim(0, None)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.4, -0.12), ncol=3,
              fontsize=8, labelcolor=TEXT2)
    fig.tight_layout()
    fig.savefig(RES / "fig_overhead_by_size.png")
    plt.close(fig)


PSI_GROUPS = [  # (rótulo, filtro de categoria, cor) — None = corpus geral inteiro
    ("Geral", None, BLUE),
    ("Psicologia: clínica", "psi_clinico", ORANGE),
    ("Psicologia: pedidos de pesquisa", "psi_pesquisa", None),
    ("Psicologia: resumos científicos (SciELO)", "psi_cientifico", AQUA),
]


def psi_table(wall: pd.DataFrame) -> pd.DataFrame:
    cols = {}
    for label, cat, _ in PSI_GROUPS:
        sub = wall[wall["corpus"] == "geral"] if cat is None else wall[wall["category"] == cat]
        if sub.empty:
            continue
        g = sub.groupby("tokenizer")[["tokens_pt", "tokens_en"]].sum()
        cols[f"{label} [n={sub['pair_id'].nunique()}]"] = (g["tokens_pt"] / g["tokens_en"] - 1) * 100
    return pd.DataFrame(cols)


def fig_psicologia(t: pd.DataFrame, order: list[str]) -> None:
    series = [(c, col) for c in t.columns for label, _, col in PSI_GROUPS
              if c.startswith(label) and col]
    fig, ax = plt.subplots(figsize=(8, 0.55 * len(order) + 2.0), dpi=200)
    for i, tk in enumerate(order):
        vals = [t.loc[tk, c] for c, _ in series]
        ax.plot([min(vals), max(vals)], [i, i], color=GRID, lw=2, zorder=1)
    for c, color in series:
        ax.scatter([t.loc[tk, c] for tk in order], range(len(order)), s=55, color=color,
                   label=c.split(" [")[0], zorder=2, edgecolors="white", linewidths=1.5)
    ax.set_yticks(range(len(order)), order)
    style(ax)
    ax.set_xlim(0, None)
    ax.set_xlabel("Tokens a mais em português (%)", color=TEXT2)
    ax.set_title("Textos de psicologia custam mais tokens em PT do que a média",
                 loc="left", color=TEXT, fontsize=12, fontweight="bold")
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.4, -0.12), ncol=3,
              fontsize=8, labelcolor=TEXT2)
    fig.tight_layout()
    fig.savefig(RES / "fig_psicologia.png")
    plt.close(fig)


def main() -> None:
    wall = load()
    w = wall[wall["corpus"] == "geral"]
    s = summarize(w)
    s.round(3).to_csv(RES / "summary_by_tokenizer.csv")

    cat = w.groupby(["tokenizer", "category"])[["tokens_pt", "tokens_en"]].sum()
    cat = (cat["tokens_pt"] / cat["tokens_en"] - 1).mul(100).unstack().round(0)
    size = w.groupby(["tokenizer", "size"])[["tokens_pt", "tokens_en"]].sum()
    size = (size["tokens_pt"] / size["tokens_en"] - 1).mul(100).unstack()[["short", "medium", "long"]].round(0)

    n_pairs = w["pair_id"].nunique()
    tbl = s[["tokens_en", "tokens_pt", "extra_pt_%", "mediana_taxa", "min_taxa", "max_taxa",
             "chars_por_token_en", "chars_por_token_pt"]].copy()
    tbl["tokens_en"] = tbl["tokens_en"].astype(int)
    tbl["tokens_pt"] = tbl["tokens_pt"].astype(int)
    md = [
        "# Resultados — tokens PT-BR vs EN", "",
        f"Base: {n_pairs} pares de prompts equivalentes (mesmo pedido em PT-BR e EN).", "",
        "## Por tokenizador", "",
        "`extra_pt_%` = tokens a mais no total em PT; `*_taxa` = PT/EN por par.", "",
        tbl.round(2).to_markdown(), "",
        "## Tokens a mais em PT (%), por categoria", "",
        cat.to_markdown(), "",
        "## Tokens a mais em PT (%), por tamanho do prompt", "",
        size.to_markdown(), "",
        "## Diferença de tamanho do texto (independe do tokenizador)", "",
    ]
    one = w[w["tokenizer"] == w["tokenizer"].iloc[0]]
    md += [f"- Caracteres: PT tem {(one['chars_pt'].sum() / one['chars_en'].sum() - 1) * 100:+.0f}% vs EN",
           f"- Palavras: PT tem {(one['words_pt'].sum() / one['words_en'].sum() - 1) * 100:+.0f}% vs EN", ""]
    psi = psi_table(wall)
    if psi.shape[1] > 1:
        order = list(s.sort_values("extra_pt_%").index)
        md += ["## Psicologia: tokens a mais em PT (%)", "",
               "Clínica e pedidos de pesquisa: pares escritos para o estudo (anotações fictícias).",
               "Resumos científicos: resumos reais PT/EN de artigos de psicologia no SciELO Brasil.", "",
               psi.loc[order[::-1]].round(0).to_markdown(), ""]
        sci = wall[(wall["category"] == "psi_cientifico") & (wall["tokenizer"] == order[0])]
        if not sci.empty:
            md += [f"- Resumos SciELO: PT tem {(sci['chars_pt'].sum() / sci['chars_en'].sum() - 1) * 100:+.0f}% "
                   f"de caracteres e {(sci['words_pt'].sum() / sci['words_en'].sum() - 1) * 100:+.0f}% de palavras vs EN", ""]
        psi.round(2).to_csv(RES / "summary_psicologia.csv")
        fig_psicologia(psi, order)
    (RES / "summary.md").write_text("\n".join(md), encoding="utf-8")

    fig_by_tokenizer(s)
    fig_by_size(w, list(s.sort_values("extra_pt_%").index))
    print((RES / "summary.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
