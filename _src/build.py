import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import T

OUT = os.path.join(os.path.dirname(__file__), "..")
ICON = {0: '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5V16h8v-2.5A6 6 0 0 0 12 3z"/>',
        1: '<rect x="3" y="5" width="18" height="8" rx="2"/><path d="M7 17v2M12 17v3M17 17v2"/>',
        2: '<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
        3: '<path d="M3 7h12v10H3zM15 10l6-3v10l-6-3"/>'}
CSS = open(os.path.join(os.path.dirname(__file__), "style.css"), encoding="utf-8").read()
JS = open(os.path.join(os.path.dirname(__file__), "app.js"), encoding="utf-8").read()


def page(t, en):
    q = (lambda s: f"“{s}”") if en else (lambda s: f"«{s}»")
    devs = "".join(f'<div class="dev"><div class="h"><span>{n}</span><svg viewBox="0 0 24 24">{ICON[i]}</svg></div><div class="v">{t["scenes"][0][1][i]}</div></div>' for i, n in enumerate(t["devs"]))
    how = "".join(f'<div class="card rv"><div class="n">{n}</div><h3>{h}</h3><p>{p}</p></div>' for n, h, p in t["how"])
    sc = "".join(f'<div class="card sc rv"><div class="e">{e}</div><h3>{h}</h3><p>{p}</p></div>' for e, h, p in t["sc"])
    ai = "".join(f'<div class="sug rv"><div class="who">{t["ai"]}</div><p>{x}</p><div class="acts"><span>{a}</span><span>{b}</span></div></div>' for x, a, b in t["ai_cards"])
    dv = "".join(f"<span>{d}</span>" for d in t["dv"])
    pv = "".join(f'<div class="card rv"><h3>{h}</h3><p>{p}</p></div>' for h, p in t["pv"])
    data = json.dumps({"q": ["“", "”"] if en else ["«", "»"], "s": [{"say": s, "v": v, "on": o, "ai": a} for s, v, o, a in t["scenes"]]}, ensure_ascii=False)
    canon = "https://bixliving.com/en/" if en else "https://bixliving.com/"
    home = "/en/" if en else "/"
    return f'''<!doctype html>
<html lang="{t["lang"]}" dir="{t["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="ar" href="https://bixliving.com/">
<link rel="alternate" hreflang="en" href="https://bixliving.com/en/">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#0A0E13">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Readex+Pro:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header class="nav"><div class="wrap">
  <a class="mark" href="{home}" aria-label="Bix Living"><b>bix</b><i>.</i><span>living</span></a>
  <nav><a href="#how">{t["nav"][0]}</a><a href="#scenes">{t["nav"][1]}</a><a href="#privacy">{t["nav"][2]}</a></nav>
  <a class="lang" href="{t["other"]}">{t["other_label"]}</a>
  <a class="btn" href="#join">{t["cta"]}</a>
</div></header>
<main>
<section class="hero"><div class="wrap hgrid">
  <div>
    <span class="badge">{t["badge"]}</span>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <div class="ctas"><a class="btn" href="#join">{t["cta"]}</a><a class="btn ghost" href="#how">{t["cta2"]}</a></div>
  </div>
  <div class="scene" id="scene" aria-hidden="true">
    <div class="say"><span class="mic"><svg viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg></span><span class="say-t">{q(t["scenes"][0][0])}</span></div>
    <div class="devs">{devs}</div>
    <div class="aiq"><b>{t["ai"]}:</b><span class="ai-t">{t["scenes"][0][3]}</span></div>
  </div>
</div></section>
<section id="how"><div class="wrap"><p class="k rv">{t["how_k"]}</p><h2 class="rv">{t["how_h"]}</h2><div class="steps">{how}</div></div></section>
<section id="scenes" class="alt"><div class="wrap"><p class="k rv">{t["sc_k"]}</p><h2 class="rv">{t["sc_h"]}</h2><div class="scgrid">{sc}</div></div></section>
<section><div class="wrap"><p class="k rv">{t["ai_k"]}</p><h2 class="rv">{t["ai_h"]}</h2><div class="aig">{ai}</div></div></section>
<section class="alt"><div class="wrap"><p class="k rv">{t["dv_k"]}</p><h2 class="rv">{t["dv_h"]}</h2><div class="chips rv">{dv}</div></div></section>
<section id="privacy"><div class="wrap"><p class="k rv">{t["pv_k"]}</p><h2 class="rv">{t["pv_h"]}</h2><div class="pvg">{pv}</div></div></section>
<section id="join"><div class="wrap"><div class="wl rv"><h2>{t["wl_h"]}</h2><p>{t["wl_p"]}</p><a class="btn" href="{t["contact"]}">{t["wl_btn"]}</a></div></div></section>
</main>
<footer><div class="wrap"><span>{t["ft"]}</span><span>© 2026 Bix Living</span></div></footer>
<script>var BX={data};
{JS}</script>
</body>
</html>
'''


os.makedirs(OUT + "/en", exist_ok=True)
open(OUT + "/index.html", "w", encoding="utf-8").write(page(T["ar"], False))
open(OUT + "/en/index.html", "w", encoding="utf-8").write(page(T["en"], True))
open(OUT + "/favicon.svg", "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#0A0E13"/><text x="30" y="44" font-family="Arial,sans-serif" font-weight="700" font-size="34" fill="#F1EEE8" text-anchor="middle">b</text><circle cx="47" cy="42" r="4.5" fill="#F4B860"/></svg>')
open(OUT + "/robots.txt", "w").write("User-agent: *\nAllow: /\nSitemap: https://bixliving.com/sitemap.xml\n")
open(OUT + "/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://bixliving.com/</loc></url><url><loc>https://bixliving.com/en/</loc></url></urlset>\n')
open(OUT + "/404.html", "w", encoding="utf-8").write('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/"><title>Bix Living</title>')
open(OUT + "/CNAME", "w").write("bixliving.com\n")
print("built")
