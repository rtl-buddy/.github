# Composite per-layer masks into one ink-on-transparent greyscale PNG.
import sys, glob, os
from PIL import Image, ImageChops
src, out, ink = sys.argv[1], sys.argv[2], sys.argv[3]
# layer/datatype -> ink opacity (Nangate45 FreePDK45 numbering)
W = {"9_0": .10, "11_0": .16, "13_0": .30, "15_0": .34, "17_0": .42, "19_0": .50,
     "21_0": .58, "23_0": .64, "25_0": .70, "27_0": .76, "29_0": .82,
     "12_0": .25, "14_0": .30, "16_0": .35, "18_0": .4, "20_0": .4, "22_0": .4}
W.update({k: float(v) for k, v in (a.split("=") for a in sys.argv[4:])})
clear = None
for name, a in W.items():
    p = os.path.join(src, name + ".png")
    if not os.path.exists(p) or a <= 0: continue
    cov = ImageChops.invert(Image.open(p).convert("L"))          # 255 = shape
    keep = cov.point(lambda v, a=a: 255 - int(v * a))             # 1 - a*cov
    clear = keep if clear is None else ImageChops.multiply(clear, keep)
alpha = ImageChops.invert(clear)
r, g, b = (int(ink[i:i + 2], 16) for i in (1, 3, 5))
img = Image.merge("RGBA", [Image.new("L", alpha.size, c) for c in (r, g, b)] + [alpha])
img = img.resize((720, 720), Image.LANCZOS)
r_, g_, b_, a_ = img.split(); a_ = a_.point(lambda v: min(255, round(v / 255 * 23) * 255 // 23))
img = Image.merge("RGBA", [Image.new("L", a_.size, c) for c in (r, g, b)] + [a_])
img.save(out, optimize=True)
print(out, img.size, os.path.getsize(out))
