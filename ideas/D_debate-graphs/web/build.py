"""Assemble the page: template + data + optional fragments -> page.html (to publish) and preview.html."""
import pathlib

d = pathlib.Path(__file__).parent
t = (d / "template.html").read_text()
f = d / "families.js"
t = t.replace("/*FAMILIES*/", f.read_text() if f.exists() else "")
for key in ("fam-section", "safety", "next", "refs"):
    f = d / (key + ".html")
    if f.exists():
        a = t.index(">", t.index('id="%s"' % key)) + 1
        t = t[:a] + f.read_text() + t[a:]
t = t.replace("/*DATA*/", (d / "data.json").read_text().replace("</", "<\\/"))
(d / "page.html").write_text(t)
(d / "preview.html").write_text(
    '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,'
    'initial-scale=1,viewport-fit=cover"><style>body{margin:0;font:14px system-ui}img{max-width:100%}'
    "[hidden]{display:none!important}</style></head><body>" + t + "</body></html>")
print(len(t))
