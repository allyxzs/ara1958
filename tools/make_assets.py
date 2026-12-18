#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif (PIL, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACC = (34, 211, 238)
BG, PANEL, LINE, TXT, MUT = (11,15,23), (22,32,47), (38,52,76), (232,237,245), (159,176,199)
TITLE = 'Gluten-Free Baking Lab'
SUB = 'Flour blends by the scoop: starch balance, hydration and binders, scaled to your batch.'
STATS = [('Blend (g)', 500), ('Starch %', 32), ('Whole grain %', 64), ('Protein %', 5.2)]
N = 1958

def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/"):
        p = base + name
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def motif(d, cx, cy, s, phase=0.0):
    items = (("BROWN RICE",40,0.8),("SORGHUM",24,0.48),("TAPIOCA",22,0.44),("POTATO",10,0.2))
    for i, (lab, pct, fill) in enumerate(items):
        x = cx + (-340 + i*178)*s; wpx, hpx = 150*s, 170*s; y = cy-90*s
        d.pieslice([x, y, x+wpx, y+2*hpx], 0, 180, outline=ACC, width=max(3,int(5*s)))
        fh = hpx*fill
        d.pieslice([x+8*s, y+2*(hpx-fh), x+wpx-8*s, y+2*hpx-6*s], 0, 180, fill=ACC)
        d.text((x+wpx/2, y+hpx+22*s), f"{pct}%", font=font(int(30*s), True), fill=ACC, anchor="ma")
        d.text((x+wpx/2, y+hpx+62*s), lab, font=font(int(15*s), True), fill=MUT, anchor="ma")

def frame(wpx, hpx, phase=0.0, full=True):
    img = Image.new("RGB", (wpx, hpx), BG)
    d = ImageDraw.Draw(img)
    for i in range(160):
        d.line([(wpx-i*3, 0), (wpx, i*2)], fill=tuple(int(BG[c]+(ACC[c]-BG[c])*0.10*(1-i/160)) for c in range(3)))
    d.text((48, 40), f"ara{N}", font=font(30, True), fill=ACC)
    d.text((48, 82), TITLE, font=font(42 if full else 32, True), fill=TXT)
    d.text((48, 140 if full else 128), SUB[:76], font=font(20), fill=MUT)
    for i, lab in enumerate(("EN", "PT", "ES")):
        x = wpx-250+i*66
        d.rounded_rectangle([x, 44, x+56, 84], radius=20, fill=ACC if i == 0 else PANEL, outline=LINE)
        d.text((x+14, 54), lab, font=font(19, True), fill=BG if i == 0 else MUT)
    motif(d, wpx//2, int(hpx*0.52), 1.4 if full else 1.0, phase)
    dx = 48 + int((phase*110) % max(1,(wpx-120)))
    d.ellipse([dx, hpx-34, dx+18, hpx-16], fill=ACC)
    if full:
        cw = (wpx-96-3*16)//4
        for i, (lab, val) in enumerate(STATS[:4]):
            x = 48+i*(cw+16); y = hpx-168
            d.rounded_rectangle([x, y, x+cw, y+118], radius=18, fill=PANEL, outline=LINE, width=2)
            d.text((x+20, y+18), str(val), font=font(36, True), fill=ACC)
            d.text((x+20, y+72), lab.upper()[:26], font=font(15, True), fill=MUT)
    return img

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1280, 800).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(800, 500, phase=i*0.45, full=False) for i in range(14)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=110, loop=0)
    print("assets ok")

if __name__ == "__main__":
    main()
