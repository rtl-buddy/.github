# klayout -zz -nc -rd in_gds=... -rd out_dir=... -rd px=1800 -r masks.py
# One anti-aliased black-on-white mask PNG per GDS layer present.
import pya
lv = pya.LayoutView()
lv.load_layout(in_gds, 0)
lv.max_hier()
lv.set_config("background-color", "#ffffff")
lv.set_config("grid-visible", "false")
lv.set_config("text-visible", "false")
lv.set_config("guiding-shape-visible", "false")
ly = lv.active_cellview().layout()
box = lv.active_cellview().cell.dbbox()
m = 0.02 * max(box.width(), box.height())
box = box.enlarged(m, m)
h = int(round(int(px) * box.height() / box.width()))
its = []
it = lv.begin_layers()
while not it.at_end():
    its.append(it.current()); it.next()
for lp in its:
    lp.visible = False; lp.fill_color = 0; lp.frame_color = 0
    lp.dither_pattern = 0; lp.width = 1; lp.transparent = False
for lp in its:
    if lp.has_children(): continue
    lp.visible = True
    name = "%d_%d" % (lp.source_layer, lp.source_datatype)
    lv.save_image_with_options("%s/%s.png" % (out_dir, name), int(px), h, 1, 3, 0.0, box, False)
    lp.visible = False
print("bbox", box, "h", h)
