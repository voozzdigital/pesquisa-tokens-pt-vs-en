"""Gera o PDF do artigo e a imagem de compartilhamento (Open Graph) no visual da MintisLab.

Requisitos: pip install markdown ; Node com Playwright (require('playwright')) ; fontes do site
(pasta node_modules do repositório mintislab-site, ver FONTS).

Uso:
  python publicacao/gerar_pdf_e_og.py --fonts /caminho/mintislab-site/node_modules

Saídas (em publicacao/):
  prompts-em-portugues-custam-mais-tokens.pdf
  og.png  (1200x630)
"""
from __future__ import annotations

import argparse
import base64
import re
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
SLUG = "prompts-em-portugues-custam-mais-tokens"
URL = f"https://mintislab.com.br/pesquisa/{SLUG}"
TITLE = "Escrever prompts em português sai mais caro? Medimos"
AUTHOR = "Oliver Reinis"
ORCID = "0000-0002-7212-3195"
DATE_LONG = "11 de dezembro de 2026"
DATE_ABNT = "11 dez. 2026"
DOI = "10.5281/zenodo.25077421"
DOI_URL = f"https://doi.org/{DOI}"


def font_css(nm: Path) -> str:
    files = {
        ("Fraunces", "normal", "100 900"): "@fontsource-variable/fraunces/files/fraunces-latin-opsz-normal.woff2",
        ("Fraunces", "italic", "100 900"): "@fontsource-variable/fraunces/files/fraunces-latin-opsz-italic.woff2",
        ("Plex Sans", "normal", "400"): "@fontsource/ibm-plex-sans/files/ibm-plex-sans-latin-400-normal.woff2",
        ("Plex Sans", "italic", "400"): "@fontsource/ibm-plex-sans/files/ibm-plex-sans-latin-400-italic.woff2",
        ("Plex Sans", "normal", "500"): "@fontsource/ibm-plex-sans/files/ibm-plex-sans-latin-500-normal.woff2",
        ("Plex Mono", "normal", "400"): "@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2",
    }
    out = []
    for (fam, style, weight), rel in files.items():
        b64 = base64.b64encode((nm / rel).read_bytes()).decode()
        out.append(f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{weight};"
                   f"src:url(data:font/woff2;base64,{b64}) format('woff2');}}")
    return "\n".join(out)


BASE_CSS = """
:root{--paper:#f5f3ec;--ink:#15171a;--ink2:#4a4f55;--ink3:#7a7f84;--rule:#d6d2c4;--mint:#0e7a64;--mintsoft:#d7ebe3}
*{box-sizing:border-box}
body{margin:0;font-family:'Plex Sans',sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.serif{font-family:'Fraunces',Georgia,serif;font-variation-settings:'opsz' 96;font-weight:400;letter-spacing:-.015em}
.label{font-family:'Plex Mono',monospace;font-size:7.5pt;letter-spacing:.08em;text-transform:uppercase;color:var(--ink3)}
"""

PDF_CSS = """
@page{size:A4;margin:20mm 20mm 22mm;
  @bottom-left{content:"MintisLab · mintislab.com.br";font-family:'Plex Mono';font-size:7pt;color:#7a7f84}
  @bottom-right{content:counter(page) " / " counter(pages);font-family:'Plex Mono';font-size:7pt;color:#7a7f84}}
body{font-size:10pt;line-height:1.55}
.head{border-bottom:1px solid var(--ink);padding-bottom:14pt;margin-bottom:18pt}
.brand{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:22pt}
.brand .name{font-family:'Fraunces';font-size:14pt}
.brand .name b{color:var(--mint);font-weight:400}
h1{font-family:'Fraunces';font-weight:400;font-variation-settings:'opsz' 96;font-size:26pt;line-height:1.08;letter-spacing:-.015em;margin:8pt 0 12pt}
.byline{font-size:10pt;color:var(--ink2)}
.byline .orcid{font-family:'Plex Mono';font-size:8pt}
h2{font-family:'Fraunces';font-weight:400;font-variation-settings:'opsz' 48;font-size:15pt;line-height:1.15;margin:20pt 0 6pt;break-after:avoid}
p{margin:0 0 7pt;orphans:3;widows:3}
ul{margin:0 0 9pt;padding-left:14pt} li{margin-bottom:4pt} li p{margin:0}
blockquote{margin:0 0 14pt;padding:10pt 14pt;background:var(--mintsoft);border-left:2.5pt solid var(--mint);break-inside:avoid}
blockquote p{margin:0 0 4pt} blockquote ul{margin:0}
img{display:block;width:84%;margin:6pt auto 10pt;break-inside:avoid}
p:has(> img){break-inside:avoid;margin:0}
table{width:100%;border-collapse:collapse;margin:6pt 0 12pt;font-size:8.75pt;font-variant-numeric:tabular-nums;break-inside:avoid}
th,td{text-align:left;padding:3.5pt 6pt 3.5pt 0;border-bottom:.5pt solid var(--rule)}
th{font-family:'Plex Mono';font-weight:400;font-size:6.75pt;letter-spacing:.06em;text-transform:uppercase;color:var(--ink3);border-bottom:.75pt solid var(--ink)}
td:not(:first-child),th:not(:first-child){text-align:right}
p:has(+ table){break-after:avoid}
em{color:var(--ink2)}
a{color:var(--ink);text-decoration-color:var(--mint)}
.cite{margin-top:20pt;padding:10pt 12pt;border:.75pt solid var(--ink);break-inside:avoid;font-size:9pt}
.cite .label{display:block;margin-bottom:5pt}
"""

OG_CSS = """
html,body{width:1200px;height:630px;margin:0;background:var(--paper);overflow:hidden}
.og{position:relative;width:1200px;height:630px;padding:64px 72px;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:baseline}
.brand{font-family:'Fraunces';font-size:34px}
.og .label{font-size:17px}
.og h1{font-family:'Fraunces';font-weight:400;font-variation-settings:'opsz' 96;font-size:68px;line-height:1.04;letter-spacing:-.02em;margin:48px 0 0;max-width:15.5ch}
.og h1 em{color:var(--mint);font-style:italic}
.stats{margin-top:auto;display:flex;gap:0;border-top:2px solid var(--ink)}
.stats div{flex:1;padding:20px 24px 0 0}
.stat{font-family:'Fraunces';font-size:54px;line-height:1;display:block}
.stats div+div .stat{color:var(--mint)}
.stats .label{display:block;margin-top:10px;font-size:15px}
"""


def build_pdf_html(md_text: str, fonts: str, img_dir: Path) -> str:
    lines = md_text.splitlines()
    body_md = "\n".join(lines[3:])  # remove título e linha de data (vão no cabeçalho)
    html = markdown.markdown(body_md, extensions=["tables"])
    html = re.sub(r'src="img/([^"]+)"', lambda m: f'src="{(img_dir / m.group(1)).as_uri()}"', html)
    cite = (f'REINIS, Oliver. <b>{TITLE}</b>. <i>[S. l.]</i>: MintisLab, {DATE_ABNT}. '
            f'DOI: <a href="{DOI_URL}">{DOI_URL}</a>. '
            f'Disponível em: <a href="{URL}">{URL}</a>. Acesso em: [data de acesso].')
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{TITLE}</title>
<style>{fonts}{BASE_CSS}{PDF_CSS}</style></head><body>
<div class="head">
  <div class="brand"><span class="name">Mintis<b>Lab</b></span><span class="label">Artigo · {DATE_LONG}</span></div>
  <h1>{TITLE}</h1>
  <div class="byline">{AUTHOR} · <span class="orcid">ORCID {ORCID}</span> · MintisLab<br>
  <span class="label" style="text-transform:none;letter-spacing:0;font-size:8pt">DOI <a href="{DOI_URL}">{DOI}</a><br>{URL}</span></div>
</div>
{html}
<div class="cite"><span class="label">Como citar (ABNT NBR 6023:2018)</span>{cite}</div>
</body></html>"""


def build_og_html(fonts: str) -> str:
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<style>{fonts}{BASE_CSS}{OG_CSS}</style></head><body><div class="og">
  <div class="top"><span class="brand">Mintis<b style="color:#0e7a64;font-weight:400">Lab</b></span>
  <span class="label">Pesquisa · dezembro de 2026</span></div>
  <h1>Escrever prompts em português sai <em>mais caro?</em> Medimos.</h1>
  <div class="stats">
    <div><span class="stat">9</span><span class="label">tokenizadores públicos</span></div>
    <div><span class="stat">+10% a +37%</span><span class="label">tokens a mais em PT</span></div>
    <div><span class="stat">até +53%</span><span class="label">em textos de psicologia</span></div>
  </div>
</div></body></html>"""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fonts", required=True, type=Path, help="pasta node_modules do mintislab-site")
    args = ap.parse_args()
    fonts = font_css(args.fonts)
    md_text = (HERE / "artigo.md").read_text(encoding="utf-8")

    import subprocess
    import tempfile

    with tempfile.TemporaryDirectory() as td:
        pdf_html = Path(td) / "pdf.html"
        og_html = Path(td) / "og.html"
        pdf_html.write_text(build_pdf_html(md_text, fonts, HERE / "img"), encoding="utf-8")
        og_html.write_text(build_og_html(fonts), encoding="utf-8")
        # Renderiza com o Playwright para Node (require('playwright'))
        js = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('{pdf_html.as_uri()}', {{ waitUntil: 'networkidle' }});
  await p.pdf({{ path: '{HERE / (SLUG + ".pdf")}', format: 'A4', printBackground: true, preferCSSPageSize: true }});
  const o = await b.newPage({{ viewport: {{ width: 1200, height: 630 }} }});
  await o.goto('{og_html.as_uri()}', {{ waitUntil: 'networkidle' }});
  await o.screenshot({{ path: '{HERE / "og.png"}' }});
  await b.close();
}})();"""
        subprocess.run(["node", "-e", js], check=True)
    print("ok:", SLUG + ".pdf", "og.png")


if __name__ == "__main__":
    main()
