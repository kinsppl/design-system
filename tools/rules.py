"""Makes rules/index.html from rules.json.   python3 tools/rules.py"""
import json, os, html
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); e = html.escape
G = json.load(open('rules.json'))['groups']; n = sum(len(g['rules']) for g in G)
jump = ''.join(f'<a class="btn secondary small tap" href="#{g["id"]}"><span class="t">{e(g["name"])}</span></a>' for g in G)
body = ''.join(f'<section id="{g["id"]}"><h2>{e(g["name"])}</h2><ul class="panel">' + ''.join(f'<li><b>{e(r["name"])}</b><span>{e(r["rule"])}</span></li>' for r in g['rules']) + '</ul></section>\n' for g in G)
css = ''.join(f'<link rel="stylesheet" href="../css/{f}.css">\n' for f in ('tokens', 'glass', 'buttons', 'sheet', 'page', 'dark'))
os.makedirs('rules', exist_ok=True)
open('rules/index.html', 'w').write(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Rules · JY Not design</title>
{css}<style>
/* This page only. Made by tools/rules.py from rules.json. */
*{{box-sizing:border-box}}body{{margin:0;background:var(--page);color:var(--navy);font:var(--p-body)}}main{{max-width:480px;margin:0 auto;padding-bottom:24px}}section{{padding:12px 16px;scroll-margin-top:64px}}
.sitenav{{margin:16px 16px 0}}.mode{{position:sticky;top:0;z-index:50;padding:12px 16px 4px;background:var(--page)}}h1,h2{{margin:0 0 12px;font:var(--p-heading);letter-spacing:-.02em}}p{{margin:0 0 12px;color:var(--quiet)}}
ul{{list-style:none;margin:0;display:grid;gap:16px}}li b{{display:block;font:var(--p-name);letter-spacing:-.02em}}
</style>
</head>
<body><main>
<nav class="tabs sitenav" aria-label="JY Not design"><a href="../">Design system</a><a href="./" aria-current=page>Rules</a></nav>
<div class="mode"><div class="tabs" role="group" aria-label="Mode"><button data-mode="light" aria-pressed="true">Light: Kinsppl</button><button data-mode="dark" aria-pressed="false">Dark: Bluejesus</button></div></div>
<section><h1>Rules</h1><p>{n} rules. Most are for both brands. Two groups are for one brand only.</p><div class="choices">{jump}</div></section>
{body}</main>
<script src="../js/mode.js"></script>
</body></html>
'''); print(n, 'rules')
