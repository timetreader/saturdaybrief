"""Rebuild index.html (the archive home page) from editions.json.
Run from the repository root:  python3 scripts/build_index.py"""
import json, html
from datetime import date
from itertools import groupby

E = lambda s: html.escape(str(s), quote=True)
eds = sorted(json.load(open("editions.json", encoding="utf-8")), key=lambda e: e["date"], reverse=True)

def nice(d):
    d = date.fromisoformat(d)
    return f"{d.day} {d.strftime('%B %Y')}"

latest = eds[0]
heads = "".join(f"<li>{E(h)}</li>" for h in latest["headlines"])
months = ""
for m, group in groupby(eds, key=lambda e: e["date"][:7]):
    rows = "".join(
        f'<li><a href="editions/{E(e["id"])}.html"><span class="no">{E(e["label"])}</span>'
        f'<span class="dt">Saturday {E(nice(e["date"]))}</span>'
        f'<span class="lead">{E(e["headlines"][0])}</span></a></li>' for e in group)
    months += f'<h3>{E(date.fromisoformat(m + "-01").strftime("%B %Y"))}</h3><ul class="list">{rows}</ul>'

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Saturday Brief</title>
<meta name="description" content="A weekly Saturday newsletter: ten themes, one page each.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700&family=Newsreader:opsz,wght@6..72,700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light;--paper:#F3EDE0;--ink:#17181C;--muted:#5A5E66;--rule:#D6CCB8}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif}}
.wrap{{max-width:880px;margin:0 auto;padding:clamp(28px,5vw,64px) max(5vw,16px)}}
header{{border-top:4px solid var(--ink);border-bottom:1px solid var(--ink);padding:14px 0 12px;margin-bottom:36px}}
h1{{font:700 clamp(40px,8vw,72px)/1 Newsreader,Georgia,serif;margin:0;letter-spacing:-.02em}}
header p{{margin:8px 0 0;color:#3F434A}}
.latest{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:28px;background:var(--ink);color:var(--paper);padding:clamp(20px,4vw,36px)}}
.latest .k{{font-size:13px;font-weight:700;color:#C9C2B3}}
.latest h2{{font:700 clamp(30px,5vw,44px)/1.05 Newsreader,Georgia,serif;margin:6px 0 4px}}
.latest ol{{margin:0;padding-left:22px}} .latest li{{margin:0 0 6px}}
.btn{{display:inline-flex;align-items:center;min-height:44px;margin-top:16px;padding:0 18px;background:var(--paper);color:var(--ink);font-weight:700;text-decoration:none;border-radius:6px}}
.btn:focus-visible,.list a:focus-visible{{outline:3px solid #1F4E8C;outline-offset:2px}}
h3{{font:700 22px/1.2 Newsreader,Georgia,serif;margin:40px 0 8px;border-bottom:1px solid var(--ink);padding-bottom:6px}}
.list{{list-style:none;margin:0;padding:0}}
.list a{{display:grid;grid-template-columns:90px 190px minmax(0,1fr);gap:12px;padding:12px 4px;border-bottom:1px solid var(--rule);color:var(--ink);text-decoration:none;min-height:44px;align-items:baseline}}
.list a:hover .lead{{text-decoration:underline}}
.no{{font-weight:700}} .dt{{color:var(--muted);font-size:14px;white-space:nowrap}}
footer{{margin-top:48px;color:var(--muted);font-size:13px}}
@media(max-width:640px){{.latest{{grid-template-columns:1fr}}.list a{{grid-template-columns:1fr;gap:2px}}}}
</style>
</head>
<body>
<div class="wrap">
<header><h1>The Saturday Brief</h1><p>A weekly Saturday newsletter: ten themes, one page each. What happened, what's coming up, and what it means for you.</p></header>
<section class="latest" aria-label="Latest issue">
  <div><span class="k">Latest issue · {E(latest["label"])}</span><h2>Saturday {E(nice(latest["date"]))}</h2>
  <a class="btn" href="editions/{E(latest["id"])}.html">Read this issue</a></div>
  <div><span class="k">The week in five</span><ol>{heads}</ol></div>
</section>
<section aria-label="Archive">{months}</section>
<footer>{len(eds)} issue{'s' if len(eds)!=1 else ''} so far. Each issue prints on A4: use your browser's print option.</footer>
</div>
</body>
</html>
"""
open("index.html", "w", encoding="utf-8").write(page)
print(f"index.html rebuilt with {len(eds)} edition(s)")
