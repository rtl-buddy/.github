import json, sys, html
src, out, opaque = sys.argv[1], sys.argv[2], len(sys.argv) > 3
g = json.load(open(src))
FG, BG = g["fg"], g["bg"]
hx = lambda v: "#%06x" % v
CW, CH, FS = 8.4, 20, 14
rows = []
for r in g["rows"]:
    spans, c = [], 0
    for ch, a in r:
        fg, bg = a.get("foreground", FG), a.get("background", BG)
        if a.get("reverse"): fg, bg = bg, fg
        st = f"color:{hx(fg)};"
        if bg != BG: st += f"background:{hx(bg)};"
        if a.get("bold"): st += "font-weight:700;"
        if a.get("italic"): st += "font-style:italic;"
        if ch == "": continue
        spans.append(f'<span style="{st}">{html.escape(ch)}</span>')
    rows.append("<div class=r>" + "".join(spans) + "</div>")
W, H = round(len(g["rows"][0]) * CW), len(g["rows"]) * CH
body_bg = hx(BG) if opaque else "transparent"
open(out, "w").write(f"""<!doctype html><meta charset=utf-8><style>
html,body{{margin:0;background:{body_bg}}}
.g{{width:{W}px;height:{H}px;font:{FS}px/{CH}px Menlo,monospace;white-space:pre;border-radius:8px;overflow:hidden}}
.r{{height:{CH}px;display:flex}} .r span{{display:inline-block;width:{CW}px;height:{CH}px;text-align:center}}
</style><div class=g>{''.join(rows)}</div>""")
print(W, H)
