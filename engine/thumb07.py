"""EP007 thumbnail (1280x720): one figure, four words. Run from the repo root: python3 engine/thumb07.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import thsq as T, life
from thsq import *
from PIL import Image, ImageDraw
from brand import title
import ep07

def thumb(out):
    T.TT = 1.4; T.LT = 9.0; T.LP = 1.0; T.GP = 1.0; T.PREV = set(); T.CUR = set()
    c = ep07.bstreet("dusk", 560, 1); c.da.rectangle([0, 0, W*S, H*S], fill=(20, 24, 50, 70))
    s = ep07.sidp(c, 470, 1040, 620, "hold", "worry"); hx, hy = s["hand"]; c.sparbuch(hx+150, hy+10, 1.25)
    c.ell(1090, 800, 1790, 1010, WHITE, INK, 10); c.ell(1190, 836, 1690, 972, (240, 240, 236), (200, 200, 196), 6)     # the plate
    c.poly([(1416, 912), (1426, 886), (1452, 880), (1470, 900), (1458, 920), (1432, 924)], CRUMBC, INK, 6)               # the crumb
    ep07.arrow(c, 1440, 640, 1440, 840, RED, 26, 70)
    im = c.im.resize((1280, 720), Image.LANCZOS); d = ImageDraw.Draw(im)
    title(d, (850, 105), "10,000 MARKS", 110, MARI, INK, 12); title(d, (850, 232), "= ONE CRUMB", 104, PAPER, INK, 11)
    im.save(out); return im

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(T.HERE), "03_episodes", "EP007", "09_package"); os.makedirs(out, exist_ok=True)
    thumb(os.path.join(out, "THSQ_EP007_thumbnail.png")); print("ok")
