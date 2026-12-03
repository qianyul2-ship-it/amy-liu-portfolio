"""Build story/index.html from story/src.html, inlining the chart SVGs from story/img/
so chart text uses the page's web font. Run from the repo root after make_web_figures.py."""
import re

src = open("story/src.html").read()

def inline(m):
    svg = open("story/" + m.group(1)).read()
    svg = re.sub(r' font-family="[^"]*"', "", svg)          # inherit the page font
    alt = m.group(2).replace('"', "&quot;")
    return svg.replace("<svg ", f'<svg role="img" aria-label="{alt}" ', 1)

out = re.sub(r'<img src="(img/[^"]+\.svg)" alt="([^"]*)">', inline, src)
open("story/index.html", "w").write(out)
print("inlined", src.count('<img src="img/'), "charts")
