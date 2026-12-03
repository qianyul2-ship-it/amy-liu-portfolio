"""Crop the talk slides (figures/talk/*.svg) into web charts for story/index.html.
The slide header (step label + title) is dropped; the web page carries it as HTML text.
Run after analysis/make_talk_figures.py, from the repository root."""
import re

W = 1600
CROPS = {  # slide file -> (web file, top y of the crop)
    "slide1_understand.svg": ("chart1_which_plan.svg", 215),
    "slide2_want.svg": ("chart2_the_gap.svg", 225),
    "slide3_rare_costly.svg": ("chart3_rare_costly.svg", 200),
    "slide4_explain_it.svg": ("chart4_explain_it.svg", 295),
}
for src, (dst, y0) in CROPS.items():
    s = open(f"figures/talk/{src}").read()
    h = 900 - y0
    s = re.sub(r'width="1600" height="900" viewBox="0 0 1600 900"',
               f'viewBox="0 {y0} {W} {h}" preserveAspectRatio="xMidYMid meet"', s, count=1)
    s = s.replace(f'<rect x="0" y="0" width="1600" height="900"', '<rect x="0" y="0" width="1600" height="900"', 1)
    open(f"story/img/{dst}", "w").write(s)
    print(dst, h)
