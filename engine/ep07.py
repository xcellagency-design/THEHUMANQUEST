"""EP007: Your Life Savings in Germany, 1923   (a Berlin household, January to December 1923; money pillar)

Same contract as ep01.py to ep06.py. Motion helpers (app, E, lerp, step, arrow) come from ep02; little counted people from ep05; `say` from ep06.
The first frame is the scene itself, close and moving: the bakery window, the drizzle, a hand turning the price card. No text card before it.
A chip in the top-left corner carries the date. It shows the dollar rate or what the savings book buys in bread only on the dates the fact table gives
(row 46 lists them); between those dates no figure rests on screen.
Everything that moves is driven by T.TT / T.LT / T.LP / T.GP and rests in its final state on the contact sheet.
"You", the savings book, the flat and the queue are invented and drawn plainly. Named people are generic figures, not likenesses.
The map is a sketch and says so on screen. Every number on screen uses the narration's scale (English billion and trillion).
"""
from thsq import *
import math
import thsq as T
import life
from ep02 import E, app, lerp, step, card, arrow, chip, F, bankhall
from ep05 import book, icon, icons, count, dimc, beard
from ep06 import say, joint, breath
from ep06 import note
from ep06 import hair
ROWS = ["TURN YOUR PAY INTO FOOD", "FIND WHAT HOLDS VALUE", "SAVE YOUR SAVINGS"]; HID = "1923: BE THE ONE WHO OWES"
EV = (240, 230, 210); WALLP = (228, 210, 186); WALLS = (216, 196, 172); FLOORB = (152, 114, 84); SHOPW = (170, 122, 88); SEPIA = (232, 214, 184)
SKY7 = {"grey": ((150, 158, 170), (216, 216, 210)), "day": ((140, 190, 220), (232, 238, 232)), "dusk": ((60, 62, 110), (236, 160, 126)), "night": ((16, 22, 48), (58, 70, 112)), "dawn": ((112, 140, 190), (250, 222, 188))}
PAVE7 = {"grey": ((192, 188, 182), (162, 158, 152)), "day": ((206, 200, 190), (172, 166, 158)), "dusk": ((150, 134, 134), (112, 100, 106)), "night": ((92, 92, 112), (66, 66, 86)), "dawn": ((200, 190, 186), (160, 150, 150))}
SHADE = {"grey": .95, "day": 1.0, "dusk": .78, "night": .5, "dawn": .9}
COATS = ("slate", "brown", "green", "blue", "banker", "rose", "teal")

# ---------- small helpers ----------
def shade(col, q): return tuple(int(v*q) for v in col)
def num(v): return format(int(round(v)), ",")
def L(c, t, y=210, x=W/2, size=64, **k): c.label(x, y, t, size, **k); return c
def Q(c, shown=4, done=0, hidden=None, fail3=False, x=990, y=170, z=1.36):
    """The quest log. fail3 = quest three failed: its box gets a red cross for the rest of the episode, and `done` 4 then ticks only quests one, two and four."""
    c.questlog(ROWS, shown, min(done, 2) if fail3 else done, hidden, x, y, z)
    if fail3 and (T.LT > .34 or not life._new(("Qx",))):
        cx = x+58*z; yy = y+(180+2*92)*z; r = 15*z; c.line([(cx-r, yy-r), (cx+r, yy+r)], 9, RED, False); c.line([(cx+r, yy-r), (cx-r, yy+r)], 9, RED, False)
        if done >= 4: c.tick(cx, y+(180+3*92)*z, 18*z)
    return c
def tag(c, t, x=36, y=36, col=PAPER):
    w = c.tw(t, 50)+56; c.rect(x, y, x+w, y+84, col, INK, 6, 16); c.text(x+28, y+39, t, 50, INK, "lm"); return x+w
def hud(c, when=None, rate=None, bread=None):
    """Top left: the date chip. rate = the dollar in marks and bread = what the savings book buys, each only on a date the fact table gives."""
    x = 36
    if when: x = tag(c, when)+16
    if rate: x = tag(c, "$1 = "+rate, x, 36, MARI)+16
    if bread:
        w = c.tw("= "+bread, 50)+124; c.rect(x, 36, x+w, 120, CREAM, INK, 6, 16); c.rect(x+22, 48, x+68, 108, SPARC, INK, 4, 4); c.rect(x+30, 60, x+60, 78, CREAM, INK, 3, 2); c.text(x+90, 75, "= "+bread, 50, INK, "lm")
    return c
def rain(c, n=60, a=150):
    for i in range(n):
        x = (i*211+int(T.TT*700)) % (W+300)-150; y = (i*137+int(T.TT*1300)) % (H+200)-100; c.da.line([x*S, y*S, (x-14)*S, (y+46)*S], fill=(232, 238, 244, a), width=2*S)
def clockf(c, x, y, r, hh, mm=0.0, face=WHITE):
    """A clock face showing hh:mm (hh may be fractional while the hands sweep)."""
    c.ell(x-r, y-r, x+r, y+r, face, INK, max(4, r*.09))
    for i in range(12): a = math.radians(i*30); c.line([(x+r*.78*math.sin(a), y-r*.78*math.cos(a)), (x+r*.9*math.sin(a), y-r*.9*math.cos(a))], max(2, r*.045), INK, False)
    a = math.radians((hh % 12+mm/60)*30); c.line([(x, y), (x+r*.5*math.sin(a), y-r*.5*math.cos(a))], max(4, r*.1), INK, False)
    a = math.radians(mm*6); c.line([(x, y), (x+r*.76*math.sin(a), y-r*.76*math.cos(a))], max(3, r*.06), INK, False); c.ell(x-r*.08, y-r*.08, x+r*.08, y+r*.08, RED, None)
def squig(c, x0, x1, y, col=INK, w=6, amp=8):
    """A scribbled line standing in for a figure nobody recorded."""
    n = max(4, int((x1-x0)/14)); c.line([(x0+(x1-x0)*i/n, y+(amp if i % 2 else -amp)) for i in range(n+1)], w, col, False)
def panel(c, x0, y0, x1, y1, title=None, col=WHITE, size=52):
    c.rect(x0, y0, x1, y1, col, INK, 7, 20)
    if title: c.text((x0+x1)/2, y1-52, title, size)

# ---------- sets ----------
def bsky(c, hz, kind="grey"):
    c.im.paste(life._grad(int(hz), *SKY7[kind]), (0, 0))
    if kind == "night":
        for i in range(50): x = (i*197) % W; y = (i*89) % max(60, int(hz)-200)+10; r = 3+2*math.sin(T.TT*2+i); c.da.ellipse([(x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S], fill=(255, 248, 236, 230))
        return
    for i, (cx, cy, k) in enumerate(((300, 110, 1.0), (980, 70, .7), (1500, 150, .85))):
        xx = (cx+T.TT*(7+3*i)) % (W+400)-200
        for dx, dy, r in ((-70, 10, 44), (0, -14, 60), (70, 12, 46), (0, 22, 50)): c.da.ellipse([(xx+dx*k-r*k*1.5)*S, (cy+dy*k-r*k)*S, (xx+dx*k+r*k*1.5)*S, (cy+dy*k+r*k)*S], fill=(236, 236, 232, 190) if kind == "grey" else (255, 255, 255, 205 if kind in ("day", "dawn") else 110))
def bstreet(kind="grey", hz=640, seed=0, lit=None, skip=(), smoke=False):
    """A Berlin street: a row of tenements along the horizon, the pavement in front. lit = None lets the time of day decide the windows."""
    c = C(PAVE7[kind][0]); bsky(c, hz, kind); x = -70; j = 0; q = SHADE[kind]; ws = (380, 440, 340, 420, 400, 360); hs = (440, 490, 410, 470, 430, 500)
    while x < W:
        w = ws[(seed+j) % 6]; h = hs[(seed*2+j) % 6]
        if j not in skip: c.tenement(x, hz+4, w, h, shade(TENC[(seed+j) % 5], q), 4, (None if kind in ("grey", "day", "dawn") else {n for n in range(24) if (n*7+j*3+seed) % 3 == 0}) if lit is None else lit)
        x += w-6; j += 1
    c.rect(0, hz, W, H, PAVE7[kind][0], None); c.line([(0, hz), (W, hz)], 6, INK, False); c.rect(0, H-64, W, H, PAVE7[kind][1], None); c.line([(0, H-64), (W, H-64)], 5, INK, False)
    for i in range(8): c.line([(120+i*260, hz+8), (40+i*290, H-70)], 3, PAVE7[kind][1])
    return c
def room(kind="day", win=(1340, 150, 1700, 520), wall=WALLP, floor=FLOORB, hz=800):
    """A room in a flat: striped wallpaper, floorboards, a window onto the houses opposite."""
    c = C(wall)
    for x in range(40, W, 120): c.line([(x, 0), (x, hz)], 5, shade(wall, .95), False)
    if win:
        x0, y0, x1, y1 = win; c.rect(x0, y0, x1, y1, SKY7[kind][1], None); c.rect(x0, y0+(y1-y0)*.4, x1, y1, shade(TENC[1], SHADE[kind]), None); c.line([(x0, y0+(y1-y0)*.4), (x1, y0+(y1-y0)*.4)], 5, INK, False)
        for i in range(4):
            for r in range(2): wx = x0+(x1-x0)*(.14+i*.24); wy = y0+(y1-y0)*(.5+r*.26); c.rect(wx-14, wy, wx+14, wy+(y1-y0)*.15, (252, 226, 140) if (kind in ("night", "dusk") and (i+r) % 2 == 0) else (110, 124, 150), INK, 3)
        c.rect(x0, y0, x1, y1, None, INK, 9); c.line([((x0+x1)/2, y0), ((x0+x1)/2, y1)], 7, INK, False); c.line([(x0, (y0+y1)/2), (x1, (y0+y1)/2)], 7, INK, False); c.rect(x0-20, y1, x1+20, y1+24, WOOD, INK, 5)
    c.rect(0, hz, W, H, floor, None); c.line([(0, hz), (W, hz)], 6, INK, False)
    for i in range(1, 8): c.line([(i*260-60, hz+6), (i*280-180, H)], 3, shade(floor, .84))
    return c
def bigbakery(lv=1, sx=1.0, hh=None, mm=0.0, baker=None):
    """The bakery window seen close (the first frames): the name board, two shelves of loaves, the price card, the door on the right; a clock over the door when hh is given.
    baker = "turn" (reaching up to turn the price card) or "idle": the baker half seen behind the glass, in white, with a baker's cap."""
    c = C(SHOPW); c.rect(560, 40, 1500, 250, CREAM, INK, 8, 12); c.text(1030, 142, "BÄCKEREI", 170)
    c.rect(620, 330, 1500, 900, (228, 238, 232), INK, 9)
    if baker:
        f = c.fig(1392, 930, 400, "up" if baker == "turn" else "stand", "n", "sci", True); u = f["u"]; hx, hy = f["head"]
        c.ell(hx-.7*u, hy-.36*u, hx+.7*u, hy+.2*u, WHITE, INK, 7); c.rect(hx-.56*u, hy+.04*u, hx+.56*u, hy+.26*u, WHITE, INK, 6, 6)
    for r in (0, 1):
        sy = 650+r*240; c.line([(630, sy), (1490, sy)], 8, (150, 108, 74), False)
        for i in range(3): c.ryeloaf(790+i*270, sy-6, 1.3)
    c.rect(620, 330, 1500, 900, None, INK, 9); c.rect(604, 905, 1516, 962, SHOPW, None)
    c.rect(1580, 400, 1880, 960, (96, 70, 50), INK, 8, 6); c.rect(1630, 450, 1830, 690, (228, 238, 232), INK, 6); c.ell(1600, 740, 1626, 766, BRASS, INK, 4)
    c.rect(0, 960, W, H, PAVE7["grey"][0], None); c.line([(0, 960), (W, 960)], 6, INK, False)
    pcard(c, 1270-220*max(.03, sx), 440, lv, sx)
    if hh is not None: clockf(c, 1740, 150, 100, hh, mm)
    return c
def pcard(c, x, y, lv=1, sx=1.0, w=440, h=150):
    """The price card in the bakery window. It carries no figure (none is recorded for this window): each red arrow is one more rise."""
    ww = w*max(.03, sx); c.rect(x-ww/2, y-h/2, x+ww/2, y+h/2, CREAM, INK, 6, 8)
    if sx > .55:
        c.text(x-ww*.22, y-4, "BROT", h*.52)
        for i in range(lv): ax = x+ww*.12+i*50; arrow(c, ax, y+h*.3, ax, y-h*.3, RED, 10, 22)
def yard(kind="grey"):
    """A factory gate: the brick wall, the gateway, the works behind it."""
    c = C(PAVE7[kind][0]); bsky(c, 620, kind); c.factory(520, 624, 2.6); c.factory(1500, 624, 2.2, (186, 170, 156)); c.smoke(726, 50, 3); c.smoke(1672, 136, 3)
    c.rect(0, 420, 700, 700, BRICK, INK, 7); c.rect(1220, 420, W, 700, BRICK, INK, 7)
    for yy in range(450, 700, 40):
        for xx in list(range(-20+(yy % 80), 700, 110))+list(range(1240+(yy % 80), W, 110)): c.line([(xx, yy), (xx+60, yy)], 3, shade(BRICK, .8), False)
    for gx in (700, 1220): c.rect(gx-34, 360, gx+34, 700, shade(BRICK, .86), INK, 7); c.rect(gx-46, 336, gx+46, 366, CONC, INK, 6)
    c.rect(0, 700, W, H, PAVE7[kind][0], None); c.line([(0, 700), (W, 700)], 6, INK, False)
    for i in range(8): c.line([(120+i*260, 708), (40+i*290, H)], 3, PAVE7[kind][1])
    return c
def shopin():
    """Inside the grocer's: shelves of tins and packets behind a counter."""
    c = C((226, 214, 190))
    for r in range(3):
        sy = 250+r*170; c.rect(120, sy, 1800, sy+18, WOOD, INK, 5)
        for i in range(11):
            gx = 210+i*150; kind = (i+r) % 3
            if kind == 0: c.rect(gx-34, sy-96, gx+34, sy, (200, 120, 80), INK, 5, 8); c.rect(gx-24, sy-66, gx+24, sy-34, CREAM, INK, 3)
            elif kind == 1: c.poly([(gx-38, sy), (gx-26, sy-80), (gx+26, sy-80), (gx+38, sy)], (214, 190, 140), INK, 5)
            else: c.rect(gx-30, sy-110, gx+30, sy, (126, 150, 170), INK, 5, 6); c.rect(gx-30, sy-110, gx+30, sy-88, (90, 110, 130), INK, 4, 4)
    c.rect(0, 860, W, H, FLOORB, None); c.line([(0, 860), (W, 860)], 6, INK, False); c.rect(100, 700, 1500, 730, WOOD, INK, 6, 4); c.rect(120, 730, 1480, 960, shade(WOOD, .9), INK, 6)
    return c
def markethall():
    """A wholesale market hall before dawn: an iron and glass roof, lamps, long trestles."""
    c = C((86, 92, 112)); c.rect(0, 0, W, 330, (44, 52, 84), None)
    for i in range(7): x = i*320; c.line([(x, 330), (x+160, 60), (x+320, 330)], 9, (60, 60, 70), False); c.line([(x+160, 60), (x+160, 330)], 5, (60, 60, 70), False)
    c.line([(0, 330), (W, 330)], 9, (60, 60, 70), False)
    for x in (330, 960, 1590): c.line([(x, 330), (x, 420)], 5, INK, False); c.da.ellipse([(x-150)*S, 330*S, (x+150)*S, 640*S], fill=(255, 226, 130, 46)); c.ell(x-26, 420, x+26, 472, (252, 232, 150), INK, 5)
    c.rect(0, 800, W, H, (150, 142, 136), None); c.line([(0, 800), (W, 800)], 6, INK, False)
    return c
def trestle(c, x0, x1, y=900, h=130):
    c.line([(x0+40, y-h), (x0+10, y)], 12, TIMBER, False); c.line([(x0+40, y-h), (x0+80, y)], 12, TIMBER, False); c.line([(x1-40, y-h), (x1-10, y)], 12, TIMBER, False); c.line([(x1-40, y-h), (x1-80, y)], 12, TIMBER, False); c.rect(x0, y-h-26, x1, y-h, WOOD, INK, 6, 4)
    return y-h-26
def hamhang(c, x, y, k=1.0):
    """A whole ham hanging from a hook at (x, y): a string, the knuckle, a pink pear of meat with its rind and the pale cut face."""
    c.line([(x, y), (x, y+44*k)], max(3, 5*k), INK, False); c.rect(x-12*k, y+40*k, x+12*k, y+84*k, BONEC, INK, max(3, 4*k), 6*k)
    c.poly([(x-22*k, y+70*k), (x+22*k, y+70*k), (x+66*k, y+150*k), (x+70*k, y+214*k), (x+36*k, y+262*k), (x-36*k, y+262*k), (x-70*k, y+214*k), (x-66*k, y+150*k)], (226, 150, 140), INK, max(3, 6*k))
    c.poly([(x-22*k, y+70*k), (x+22*k, y+70*k), (x+44*k, y+110*k), (x-44*k, y+110*k)], (176, 120, 84), INK, max(3, 5*k)); c.ell(x-40*k, y+170*k, x+40*k, y+250*k, (246, 210, 196), INK, max(2, 4*k)); c.ell(x-10*k, y+200*k, x+10*k, y+220*k, BONEC, INK, max(2, 3*k))
def tbl(c, x0=560, x1=1360, y=1010, h=170, col=WOOD):
    c.line([(x0+50, y-h), (x0+50, y)], 18, TIMBER, False); c.line([(x1-50, y-h), (x1-50, y)], 18, TIMBER, False); c.rect(x0, y-h-34, x1, y-h, col, INK, 6, 4); return y-h-34

# ---------- cast ----------
def sidp(c, x, y, h=340, pose="stand", ex="n", **k): return c.fig(x, y, h, pose, ex, "modern", **k)
def man(c, x, y, h=320, pose="stand", ex="n", coat="slate", hat="fedora", flip=False, tie=None, **k): return c.person(x, y, h, pose, ex, coat, hat, tie, flip=flip, **k)
def frau(c, x, y, h=310, pose="stand", ex="n", coat="rose", flip=False, hat="cloche", hc=None, grey=False, **k):
    """A woman as drawn here: a calf-length skirt and a cloche hat (or, grey=True, grey hair in a bun). Clothes are generic."""
    f = c.person(x, y, h, pose, ex, coat, None, None, flip=flip, **k); u = f["u"]; hx, hy = f["head"]; col = TORSO2.get(coat, GREY)
    if not k.get("rot") and not k.get("sit"): c.poly([(x-.44*u, y-1.34*u), (x+.44*u, y-1.34*u), (x+.7*u, y-.34*u), (x-.7*u, y-.34*u)], col, INK, max(4, u*.07))
    if (grey or not hat) and not k.get("rot"):
        d = -1 if flip else 1; hcol = (200, 200, 204) if grey else (hc or (96, 66, 44)); c.ell(min(hx-d*.86*u, hx-d*.42*u), hy+.02*u, max(hx-d*.86*u, hx-d*.42*u), hy+.46*u, hcol, INK, max(3, u*.06)); c.d.pieslice([(hx-.64*u)*S, (hy-.22*u)*S, (hx+.64*u)*S, (hy+.62*u)*S], 180, 360, fill=hcol, outline=INK, width=int(max(4, u*.07)*S))
    elif hat and not k.get("rot"): c.hat(f, hat, hc or {"rose": (150, 70, 70), "blue": (60, 90, 130), "green": (70, 110, 80), "teal": (20, 110, 110), "brown": (120, 84, 58), "slate": (70, 76, 100), "red": (150, 50, 40)}.get(coat, (110, 80, 70)))
    return f
def kid(c, x, y, h=200, pose="stand", ex="n", coat="green", flip=False, girl=False, **k):
    f = c.person(x, y, h, pose, ex, coat, None, None, flip=flip, **k); u = f["u"]; hx, hy = f["head"]
    if girl and not k.get("rot"):
        c.poly([(x-.44*u, y-1.34*u), (x+.44*u, y-1.34*u), (x+.74*u, y-.6*u), (x-.74*u, y-.6*u)], TORSO2.get(coat, GREY), INK, max(3, u*.07))
        for sgn in (-1, 1): c.line([(hx+sgn*.6*u, hy+.3*u), (hx+sgn*.78*u, hy+1.0*u)], max(4, u*.16), (120, 80, 50), False)
    elif not k.get("rot"): c.hat(f, "cap", EARTH)
    return f
def grocer(c, x, y, h=330, pose="stand", ex="n", flip=False, **k):
    """The grocer: a brown coat under a white apron."""
    f = c.person(x, y, h, pose, ex, "brown", None, None, flip=flip, **k); u = f["u"]
    c.poly([(x-.36*u, y-2.0*u), (x+.36*u, y-2.0*u), (x+.5*u, y-.7*u), (x-.5*u, y-.7*u)], WHITE, INK, max(3, u*.06)); return f
def waiter(c, x, y, h=330, pose="stand", ex="n", flip=False, **k):
    """A waiter: dark jacket, a long white apron from the waist."""
    f = c.person(x, y, h, pose, ex, "banker", None, RED, flip=flip, **k); u = f["u"]
    c.poly([(x-.44*u, y-1.36*u), (x+.44*u, y-1.36*u), (x+.52*u, y-.3*u), (x-.52*u, y-.3*u)], WHITE, INK, max(3, u*.06)); return f
def teacher(c, x, y, h=330, pose="stand", ex="n", flip=False, hat=True, **k):
    """The teacher father: brown coat, tie, spectacles."""
    f = c.person(x, y, h, pose, ex, "brown", "fedora" if hat else None, NAVY, flip=flip, **k); c.glasses(f); return f
def queue_people(c, xs, y, h=300, sid=None, face="worry"):
    """People standing in a line, all facing right; sid = index of the place Sid holds. Returns Sid's fig."""
    s = None
    for i, x in enumerate(xs):
        if i == sid: s = sidp(c, x, y, h, "hold", face); continue
        kind = (i*5+2) % 4
        if kind == 0: frau(c, x, y, h-10, "stand", ("worry", "n", "bored")[i % 3], ("rose", "blue", "green")[i % 3])
        elif kind == 3: kid(c, x, y, h*.62, "stand", "n", ("green", "blue")[i % 2], girl=i % 2 == 0)
        else: man(c, x, y, h, "stand", ("bored", "n", "worry", "sad")[i % 4], COATS[i % 5], ("cap", "fedora", "bowler")[i % 3])
    return s

# ================= cold open =================
def queue(k):
    if k == 0:
        q = E(.7, .35); sx = abs(math.cos(math.pi*q)); c = bigbakery(1 if q < .5 else 2, sx, baker="turn")
        frau(c, 1720, 1030, 430, "stand", "worry", "blue", flip=False); s = sidp(c, 330, 1030, 470, "hold", "worry"); a_bag(c, s["hand"][0]+6, s["hand"][1]+8, 1.15)
        breath(c, s["head"][0]+110, s["head"][1]+110, 1.3); rain(c, 70); return c
    c = bstreet("grey", 640, 1); c.shopde(1340, 644, 560, 310, "BÄCKEREI"); pcard(c, 1516, 478, 2, 1, 200, 64)
    s = queue_people(c, [1680, 1530, 1380, 1230, 1080, 930, 780, 630, 480, 330, 180], 900, 290, 4); a_bag(c, s["hand"][0]+4, s["hand"][1]+6, .74)
    rain(c, 70); hud(c, "BERLIN, AUTUMN 1923"); return c
def loaf2(k):
    c = C(EV); L(c, "1 KG OF RYE BREAD, BERLIN", 120, 960, 64)
    for i, (x, m) in enumerate(((500, "JANUARY 1923"), (1400, "NOVEMBER 1923"))):
        if i == 1 and k == 0: break
        c.rect(x-300, 770, x+300, 800, WOOD, INK, 6, 4); c.ryeloaf(x, 770, 2.5); c.line([(x, 594), (x, 540)], 5, INK, False); c.rect(x-420 if i else x-300, 260, x+420 if i else x+300, 540, CREAM, INK, 7, 16); c.text(x, 320, m, 62, (110, 100, 88))
    c.text(500, 430, "250 MARKS", 120)
    if k >= 1:
        q = app("cnt", 1.5, .15); v = 250*(201e9/250)**q; t = num(v) if q < 1 else "201,000,000,000"; c.text(1400, 420, t, 96, RED); c.text(1400, 500, "MARKS", 50)
    if k >= 2: L(c, "201 BILLION MARKS", 920, 1400, 78, bg=MARI)
    c.text(500, 920, "MONTHLY AVERAGES", 52, (90, 80, 70)); return c
def fiveten(k):
    if k == 0: c = bigbakery(1, 1, 10, 0, baker="idle"); L(c, "10 O'CLOCK", 318, 1740, 54)
    else:
        q = app("sweep", 1.1, .1); f = E(.4, 1.0) if life._new(("flip5",)) else 1; sx = abs(math.cos(math.pi*f)); c = bigbakery(1 if f < .5 else 3, sx, 10+7*q, (7*q*60) % 60, baker="turn")
        if q > .97: L(c, "5 O'CLOCK", 318, 1740, 54, bg=MARI)
    s = sidp(c, 330, 1030, 470, "hold", "wow" if k else "worry"); a_bag(c, s["hand"][0]+6, s["hand"][1]+8, 1.15); rain(c, 50); hud(c, "AUTUMN 1923"); return c
def drawer(k):
    c = room("dusk", win=(1500, 130, 1820, 430)); o = app("drw", .7, .2) if k == 0 else 1; top = a_chest(c, 330, 880, 1.5, o)
    if k == 0:
        if o > .5: c.rect(top[0]-80, top[1]-22, top[0]+80, top[1]+30, SPARC, INK, 5, 4); c.rect(top[0]-30, top[1]-12, top[0]+40, top[1]+8, CREAM, INK, 3, 3)
        sidp(c, 1130, 990, 400, "point" if o > .2 else "stand", "n", flip=True); return c
    if k == 1:
        s = sidp(c, 1080, 990, 400, "hold", "smile", flip=True); q = app("bk", .5, .1); a_book(c, lerp(top[0], s["hand"][0]-40, q), lerp(top[1], s["hand"][1]-50, q), lerp(.7, 1.0, q)); L(c, "A SAVINGS BOOK", 330, 1080, 64); return c
    s = sidp(c, 1680, 990, 380, "hold", "n", flip=True); bx, by = s["hand"][0]-40, s["hand"][1]-50
    c.line([(bx-44, by-60), (1400, 230)], 4, (120, 110, 98), False); c.line([(bx-44, by+60), (1400, 770)], 4, (120, 110, 98), False); c.rect(660, 230, 1400, 770, WHITE, INK, 8, 24); c.sparbuch(1030, 495, 1.4, 1, "10,000 M"); a_book(c, bx, by, 1.0)
    L(c, "10,000 MARKS, SAVED BEFORE THE WAR", 130, 880, 58); L(c, "BACK THEN: ABOUT $2,400", 858, 1030, 60, bg=MARI); return c
def wall_of_bread(c, n_show=None, cols=24, rows=11, x0=80, y0=250, gx=76, gy=62, k=.4):
    i = 0
    for r in range(rows):
        for j in range(cols):
            if n_show is None or i < n_show: c.ryeloaf(x0+j*gx, y0+r*gy+40, k)
            i += 1
def inbread(k):
    c = C(EV)
    if k == 0:
        c.sparbuch(520, 560, 1.5, 1, "10,000 M"); arrow(c, 930, 560, 1130, 560, INK, 16, 44); c.ryeloaf(1450, 640, 2.3); c.text(1450, 380, "?", 220, RED); L(c, "COUNT IT IN BREAD", 130, 960, 76, bg=MARI); return c
    if k == 1:
        wall_of_bread(c, int(264*app("wall", 1.2, .05))); L(c, "JANUARY 1913: ABOUT 34,000 KILOS", 130, 960, 70); c.text(960, 1000, "ONE DRAWN LOAF STANDS FOR ABOUT 130 KILOS", 58, (70, 62, 54)); return c
    q = app("fall", 1.0, .15); n = int(lerp(264, 0, q))
    if n > 0: wall_of_bread(c, n); L(c, "JANUARY 1913: ABOUT 34,000 KILOS", 130, 960, 70)
    else:
        for i in range(40): c.ryeloaf(390+(i % 8)*164, 370+(i//8)*128, .78)
        L(c, "THIS JANUARY: 40 KILOS", 130, 960, 76, bg=MARI); c.text(960, 1000, "ONE LOAF = ONE KILO", 58, (70, 62, 54))
    return c
def madeup(k):
    c = C(EV)
    if k == 0:
        s = sidp(c, 620, 980, 430, "hold", "smile"); bx, by = s["hand"][0]+46, s["hand"][1]-50; a_book(c, bx, by, 1.1); c.label(560, 250, "YOU: MADE UP", 60, bg=MARI)
        c.line([(bx+60, by-30), (1010, 470)], 6, INK, False); c.label(1340, 430, "THE SAVINGS BOOK: MADE UP", 58, bg=MARI); return c
    if k == 1:
        c.rect(430, 220, 1490, 960, WHITE, INK, 8, 10); c.text(960, 300, "PRICE OF 1 KG OF RYE BREAD, BERLIN", 54); c.line([(480, 350), (1440, 350)], 5, INK, False)
        for i, (m, v) in enumerate((("JANUARY 1913", "0.29 MARKS"), ("JANUARY 1923", "250 MARKS"), ("AUGUST 1923", "69,000 MARKS"), ("NOVEMBER 1923", "201 BILLION MARKS"))):
            if T.LP*5 > i or not life._new(("row", i)): y = 430+i*124; c.text(500, y, m, 54, INK, "lm"); c.text(1420, y, v, 54, RED, "rm"); c.line([(480, y+56), (1440, y+56)], 3, (210, 200, 184), False)
        L(c, "THE MONTHLY BREAD PRICES: REAL", 130, 960, 64, bg=MARI); return c
    c.rect(610, 190, 1310, 990, (196, 206, 196), INK, 9, 10); c.rect(610, 190, 670, 990, (150, 162, 152), INK, 7, 6)
    c.text(990, 330, "ZAHLEN ZUR", 62); c.text(990, 410, "GELDENTWERTUNG", 62); c.text(990, 490, "IN DEUTSCHLAND", 62); c.text(990, 570, "1914 BIS 1923", 62); c.line([(760, 650), (1220, 650)], 5, INK, False); c.text(990, 740, "STATISTISCHES", 54); c.text(990, 810, "REICHSAMT", 54); c.text(990, 900, "1925", 60)
    L(c, "GERMANY'S STATISTICS OFFICE PRINTED THEM", 110, 960, 56); return c
def qstreet(shown, done=0, hidden=None, face="worry", kind="grey", fail3=False):
    c = bstreet(kind, 640, 2, skip=(3, 4, 5)); c.shopde(90, 644, 520, 300, "BÄCKEREI"); pose = "hold" if (done or shown < 2) else ("chin", "self", "shrug")[min(shown, 4)-2]
    s = sidp(c, 760, 960, 330, pose, face if (done or shown < 2) else ("n", "det", "wow")[min(shown, 4)-2])
    if pose == "hold": a_bag(c, s["hand"][0]+4, s["hand"][1]+6, .82)
    else: a_bag(c, 900, 760, .82)
    if kind == "grey": rain(c, 40)
    return Q(c, shown, done, hidden, fail3)
def hiddenq(k, done=0, hidden=None, fail3=False):
    """The quest log alone on paper, centred. hidden = HID once the fourth quest has been named."""
    c = C(); return Q(c, 4, done, hidden, fail3, x=545, y=200)
def lockq(k=0):
    c = C(EV); c.rect(820, 300, 1100, 540, INK, None, 0, 26); c.d.arc([860*S, 130*S, 1060*S, 390*S], 180, 360, fill=INK, width=30*S); c.ell(935, 380, 985, 430, EV, None); c.rect(950, 410, 970, 480, EV, None)
    c.text(960, 640, "THE ONE YOU DIDN'T KNOW YOU WERE PLAYING", 60); sidp(c, 960, 1040, 240, "shrug", "n"); return c
def qcard(n, t): return card("QUEST "+n, t)
def qdone(n, hidden=None, face="smile", kind="grey", fail3=False): return qstreet(4, n, hidden, face, kind, fail3)
def finq(k=0): return qstreet(4, 4, HID, "n", "day", True)

# ================= quest one: turn your pay into food =================
def paywin(k=0):
    c = a_yard(); a_hatch(c); c.marks(506, 650, 3, .62)
    s = sidp(c, 800, 950, 300, "hold", "n", flip=True); c.marks(s["hand"][0]-56, s["hand"][1]+44, 2, .8); hud(c, "1923"); return c
def payday(k):
    c = C(EV); L(c, "PAYDAY, 1923", 110, 960, 66); caps = ["WEEKLY", "DAILY", "IN THE\nLUNCH BREAK"]
    for i in range(min(k+1, 3)):
        y0 = 210+i*236; y1 = y0+216; a = app(("pd", i), .4, .05)
        if a <= 0: continue
        c.rect(96, y0, 1824, y1, WHITE, INK, 7, 20); c.text(340, (y0+y1)/2-4, caps[i], 58)
        if i < 2:
            for d in range(7):
                dx = 690+d*132; c.rect(dx-58, y0+22, dx+58, y1-22, CREAM, INK, 4, 8); c.text(dx, y0+60, "MTWTFSS"[d], 52, (90, 80, 70))
                if (i == 0 and d == 5) or (i == 1 and d < 6 and (T.LP*8 > d or not life._new(("pdd", d)))): c.marks(dx-7, y1-42, 2, .56)
        else:
            clockf(c, 780, (y0+y1)/2, 86, 12, 20); arrow(c, 920, (y0+y1)/2, 1060, (y0+y1)/2, INK, 12, 34); c.marks(1230, y1-52, 4, .8)
        man(c, 1690, y1-16, 138, "hold", ("smile", "worry", "wow")[i], "blue", "cap")
    return c
def notall(k=0):
    c = a_yard(); man(c, 960, 950, 300, "shrug", "bored", "blue", "cap"); c.rect(1262, 330, 1890, 570, WHITE, INK, 7, 20)
    for d in range(7):
        dx = 1312+d*88; c.rect(dx-38, 350, dx+38, 428, CREAM, INK, 4, 6); c.text(dx, 386, "MTWTFSS"[d], 50, (90, 80, 70))
        if d == 5: c.marks(dx-6, 540, 3, .46)
    L(c, "STILL PAID BY THE WEEK", 648, 1560, 52); hud(c, "1923"); return c
def gate(k):
    if k < 2:
        c = a_yard(); a_hatch(c)
        if k == 0:
            c.handcart(900, 800, .62, 0, flip=True); man(c, 1090, 800, 190, "stand", "n", "green", "cap")
            c.handcart(1010, 960, 1.05, 0); man(c, 1296, 960, 280, "hold", "n", "blue", "cap", flip=True); man(c, 660, 930, 280, "stand", "bored", "brown", "cap", flip=True)
            L(c, "SOME FACTORY GATES: HANDCARTS", 130, 1130, 54)
        else:
            n = 1+int(3*app("sk", 1.2, .1)); a_sack(c, 480, 654, .5); a_cart(c, 1010, 960, 1.05, min(3, n)); man(c, 1296, 960, 280, "hold", "smile", "blue", "cap", flip=True)
            w = man(c, 690, 930, 280, "hold", "strain", "brown", "cap"); a_sack(c, w["hand"][0]+56, w["hand"][1]+96, .72); L(c, "NOTES, HANDED OUT BY THE SACK", 130, 1130, 54)
        hud(c, "1923"); return c
    c = bstreet("grey", 640, 3); c.shopde(1260, 644, 600, 350, "LEBENSMITTEL", goods="grocer"); wb = c.shopde(620, 644, 600, 350, "FLEISCHEREI", goods=None)
    for i in range(3): hamhang(c, wb[0]+70+i*100, wb[1]+6, .5)
    q = app("run", 1.6, 0); x = lerp(-240, 420, q); a_cart(c, x, 960, 1.0, 3, turn=T.TT*6 if q < 1 else 0); man(c, x+300, 975, 240, "run", "det", "blue", "cap"); man(c, x-250, 995, 240, "run", "det", "brown", "cap")
    for i in range(3): c.line([(x-420-i*30, 800+i*50), (x-520-i*30, 800+i*50)], 7, (150, 146, 140), False)
    L(c, "STRAIGHT TO THE NEAREST SHOPS", 130, 1160, 56, bg=MARI); hud(c, "1923"); return c
def memory(k):
    if k == 0:
        c = room("day", win=None, wall=(214, 224, 230), floor=(176, 156, 136)); f = frau(c, 580, 1010, 380, "write", "smile", "teal", grey=True); y = tbl(c, 300, 1160, 1010, 190, (196, 176, 146))
        c.rect(780, y-12, 1020, y+2, WHITE, INK, 4); c.line([f["hand"], (f["hand"][0]+60, f["hand"][1]-80)], 6, INK, False)
        c.ell(356, y-14, 444, y+4, (70, 70, 78), INK, 4); c.line([(400, y-8), (400, y-60), (350, y-170), (410, y-250)], 9, (70, 70, 78), False); c.poly([(380, y-290), (470, y-262), (444, y-204), (360, y-236)], (70, 70, 78), INK, 5)   # a desk lamp of our own day
        q = app("th", .5, .5)
        if q > 0:
            for (dx, dy, r) in ((130, -60, 14), (200, -130, 22)): c.ell(f["head"][0]+dx-r, f["head"][1]+dy-r, f["head"][0]+dx+r, f["head"][1]+dy+r, WHITE, INK, 5)
            c.rect(840, 130, 1320, 520, WHITE, INK, 7, 60); kid(c, 980, 480, 150*q, "stand", "smile", "rose", girl=True); teacher(c, 1170, 480, 230*q, "stand", "smile")
        hud(c, "2010"); L(c, "A MEMORY, WRITTEN DOWN IN 2010", 640, 1400, 54); return c
    c = room("day", wall=SEPIA, win=(1500, 150, 1820, 480)); kid(c, 620, 980, 230, "cheer", "joy", "rose", girl=True); t = teacher(c, 1020, 990, 380, "hold", "smile", flip=True); c.briefcase(t["hand"][0]-70, t["hand"][1]+120, 1.0)
    L(c, "HER FATHER, A TEACHER: PAID EVERY DAY", 130, 860, 52, bg=MARI); hud(c, "1923"); return c
def noon(k):
    if k == 0:
        c = room("day", wall=SEPIA, win=(1420, 150, 1760, 500)); clockf(c, 300, 330, 120, 12, 0); c.rect(620, 350, 900, 800, WOOD, INK, 7, 6); c.rect(640, 370, 880, 800, (48, 40, 36), INK, 5); c.rect(640, 370, 640+240*(1-.72*app("dr", .5, .1)), 800, (120, 84, 58), INK, 6)
        q = app("in", .9, .2); t = teacher(c, lerp(760, 1120, q), 990, 380, "hold" if q > .9 else ("walk" if step() else "stand"), "smile"); c.briefcase(t["hand"][0]+70, t["hand"][1]+120, 1.0)
        L(c, "HOME AT NOON", 540, 300, 54); hud(c, "1923"); return c
    if k == 1:
        c = room("day", wall=SEPIA, win=None); teacher(c, 360, 1010, 400, "point", "smile", hat=False); frau(c, 1580, 1010, 380, "stand", "wow", "green", flip=True, hat=None)
        c.rect(-10, 800, W+10, 900, shade(WOOD, 1.1), INK, 6); c.rect(-10, 900, W+10, H+10, shade(WOOD, .86), INK, 6); a_case(c, 960, 868, 1.6, app("bc", .5, .15))
        L(c, "A BRIEFCASE FULL OF NOTES", 170, 1000, 60); hud(c, "1923"); return c
    c = bstreet("day", 640, 4); c.shopde(1250, 664, 600, 370, "LEBENSMITTEL", goods="grocer"); q = app("mrun", 1.5, 0); x = lerp(60, 820, q)
    for i in range(3): c.line([(x-150-i*24, 730+i*60), (x-270-i*24, 730+i*60)], 7, (160, 156, 150), False)
    m = frau(c, x, 960, 330, "run", "det", "green", hat=None); a_bag(c, m["hand"][0]+6, m["hand"][1]+4, .7); L(c, "HER MOTHER RAN STRAIGHT TO THE GROCER", 130, 1160, 54); hud(c, "1923"); return c
def shutter(k):
    if k < 2:
        c = bstreet("day", 640, 4, skip=(1, 2, 3)); sh = app("shut", 1.0, .1) if k == 0 else 1; c.shopde(560, 700, 1000, 560, "LEBENSMITTEL", sh, goods="grocer")
        m = frau(c, 330, 1000, 400, "stand" if k else "point", "wow" if k == 0 else "angry", "green", hat=None); a_bag(c, m["hand0" if k == 0 else "hand"][0]+10, m["hand0" if k == 0 else "hand"][1], .84)
        if k == 1: c.rect(790, 380, 1170, 500, CREAM, INK, 6, 8); c.text(980, 436, "MITTAGSPAUSE", 62); L(c, "LUNCH BREAK", 850, 1100, 64, bg=MARI)
        hud(c, "1923"); return c
    c = shopin(); g = grocer(c, 1650, 1000, 380, "hold", "smug", flip=True)
    for i in range(4):
        x = 330+i*300; old = i >= int(4*app("tags", 1.6, .1)+.01)
        c.rect(x-70, 692, x+90, 702, shade(WOOD, .7), INK, 4, 3); c.pricetag(x, 648, .82, "", CREAM); squig(c, x-28, x+50+(0 if old else 32), 644, INK, 6)
        if not old: arrow(c, x+122, 690, x+122, 600, RED, 10, 24)
    c.pricetag(g["hand"][0]-110, g["hand"][1], .8, ""); squig(c, g["hand"][0]-130, g["hand"][0]-40, g["hand"][1]-4, INK, 6)
    L(c, "HE USED IT TO CHANGE THE PRICE TAGS", 850, 800, 56); return c
def monthly(k):
    if k == 0:
        c = room("dusk", win=(160, 150, 480, 450)); f = man(c, 1480, 1010, 380, "write", "det", "slate", None, True, NAVY); y = deskf(c, 860, 1700, 1010, 190)
        c.rect(1040, y-12, 1280, y+2, WHITE, INK, 4); c.line([f["hand"], (f["hand"][0]-60, f["hand"][1]-80)], 6, INK, False); c.candle(1630, y, 1.0, T.TT); q = app("th2", .5, .4)
        if q > 0:
            for (dx, dy, r) in ((-130, -60, 14), (-190, -130, 22)): c.ell(f["head"][0]+dx-r, f["head"][1]+dy-r, f["head"][0]+dx+r, f["head"][1]+dy+r, WHITE, INK, 5)
            c.rect(740, 130, 1220, 500, WHITE, INK, 7, 60); man(c, 900, 470, 220*q, "stand", "n", "banker", "bowler", tie=NAVY); kid(c, 1080, 470, 140*q, "stand", "n", "green")
        L(c, "A SENIOR CIVIL SERVANT'S SON, REMEMBERING", 585, 700, 50); return c
    c = room("day", wall=SEPIA, win=(1560, 130, 1840, 400)); man(c, 620, 1000, 400, "stand", "n", "banker", "bowler", tie=NAVY); kid(c, 320, 990, 240, "stand", "n", "green")
    c.calpage(980, 560, 1.0, "PAYDAY", "31"); c.text(1170, 580, "OR", 60); c.calpage(1360, 560, 1.0, "PAYDAY", "1")
    L(c, "HIS FATHER: STILL PAID ONCE A MONTH", 130, 860, 54, bg=MARI); hud(c, "1923"); return c
def errands(k):
    c = C(EV); L(c, "PAYDAY", 110, 960, 66); caps = ["A MONTH'S TICKET\nFOR THE UNDERGROUND", "CHEQUES\nFOR THE RENT", "EVERYONE\nTO THE BARBER"]
    for i in range(min(k+1, 3)):
        x = 66+i*600; a = app(("er", i), .4, .05)
        if a <= 0: continue
        c.rect(x, 210, x+588, 910, WHITE, INK, 7, 20); cx = x+294; c.text(cx, 812, caps[i], 50)
        if i == 0:
            c.rect(cx-200, 360, cx+200, 620, (236, 206, 110), INK, 7, 14); c.text(cx, 424, "MONATSKARTE", 54); c.line([(cx-160, 470), (cx+160, 470)], 4, INK, False); c.text(cx, 548, "1 MONTH", 76)
        if i == 1:
            for j in range(3): yy = 330+j*104; c.rect(cx-210+j*22, yy, cx+170+j*22, yy+124, CREAM, INK, 6, 6); squig(c, cx-180+j*22, cx+10+j*22, yy+46, (120, 110, 98), 5, 6); squig(c, cx+30+j*22, cx+140+j*22, yy+90, INK, 5, 6)
        if i == 2:
            for j, (hx, hh, kd) in enumerate(((cx-190, 240, 0), (cx-66, 160, 1), (cx+56, 180, 1), (cx+190, 230, 0))):
                if kd: kid(c, hx, 720, hh, "stand", "n", ("green", "blue")[j % 2], girl=j == 2)
                elif j == 0: man(c, hx, 720, hh, "stand", "n", "banker", None)
                else: frau(c, hx, 720, hh, "stand", "smile", "rose", hat=None)
            sc = cx+10; c.line([(sc-60, 262), (sc+60, 322)], 8, INK, False); c.line([(sc-60, 322), (sc+60, 262)], 8, INK, False); c.ell(sc-88, 236, sc-48, 276, None, INK, 7); c.ell(sc-88, 308, sc-48, 348, None, INK, 7)
    return c
def early(k):
    if k == 0:
        c = room("night", win=(1340, 150, 1700, 520), wall=(150, 142, 150), floor=(104, 84, 76)); c.rect(250, 770, 520, 1000, shade(WOOD, .8), INK, 6, 6); c.rect(228, 742, 542, 774, shade(WOOD, .92), INK, 6, 4); c.ell(370, 860, 400, 890, BRASS, INK, 4)
        cx, cy = 385, 640
        for sgn in (-1, 1): c.line([(cx+sgn*46, cy+70), (cx+sgn*62, 742)], 8, (70, 64, 60), False); c.ell(cx+sgn*54-28, cy-108, cx+sgn*54+28, cy-66, BRASS, INK, 5)
        clockf(c, cx, cy, 86, 4.5, 30, (250, 240, 214))
        for i, a in enumerate((-160, -130, -50, -20)): r0 = 126; r1 = 160+12*math.sin(T.TT*20+i); ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); c.line([(cx+r0*ca, cy+r0*sa), (cx+r1*ca, cy+r1*sa)], 9, RED, False)
        frau(c, 860, 1000, 360, "walk" if step() else "stand", "det", "rose", hat=None); kid(c, 1090, 1000, 250, "walk" if step() else "stand", "sleep", "green"); kid(c, 1280, 1000, 220, "stand", "sleep", "blue", girl=True)
        L(c, "UP AT FOUR OR FIVE", 150, 800, 64); return c
    c = bstreet("dusk", 640, 5); q = app("cab", 1.6, 0); x = lerp(-300, 1000, q); c.da.polygon([((x+306)*S, 780*S), (W*S, 690*S), (W*S, 940*S)], fill=(255, 236, 160, 60)); c.taxi(x, 960, 1.5, turn=T.TT*7 if q < 1 else 0)
    a_head(c, x-6, 708, 66, 68, (50, 50, 58)); a_head(c, x-214, 712, 58, 60); a_head(c, x-146, 722, 48, 50)
    L(c, "BY TAXI TO THE WHOLESALE MARKET", 130, 960, 58, bg=MARI); return c
def market(k):
    c = markethall(); y = trestle(c, 140, 1180, 930, 150)
    if k == 0:
        for i in range(3): c.cheese(300+i*260, y, .8)
        h = app("hr", 1.2, .1); clockf(c, 1280, 190, 110, 5.5+h, (30+60*h) % 60, (250, 240, 214)); L(c, "WITHIN AN HOUR", 370, 1280, 54)
        kid(c, 1262, 1030, 250, "stand", "wow", "green"); frau(c, 1716, 1030, 350, "point", "det", "rose", flip=True, hat=None); c.marks(1060, y, int(6*(1-h)), .7); return c
    for i in range(3): c.cheese(300+i*260, y, .9)
    c.cheese(430, y-70, .9); c.cheese(690, y-70, .9, False)
    if k >= 2:
        for i in range(3): hamhang(c, 1090+i*150, 330, 1.0)
    if k >= 3:
        for i in range(2): c.sack(1420+i*124, 1030, 1.0, (206, 178, 128))
        c.potatoes(1482, 1052, .62, 6)
    kid(c, 1262, 1030, 250, "cheer" if k == 1 else "stand", "joy" if k == 1 else "wow", "green"); frau(c, 1716, 1030, 350, "point", "det", "rose", flip=True, hat=None)
    L(c, ["", "GIANT CHEESES", "WHOLE HAMS", "POTATOES BY THE HUNDREDWEIGHT"][k], 130, 700, 60, bg=MARI); return c
def nomoney(k):
    if k == 0:
        c = room("day", win=None)
        for r in range(3):
            sy = 330+r*210; c.rect(140, sy, 1240, sy+20, WOOD, INK, 6)
            for i in range(4):
                gx = 280+i*270
                if r == 0: c.cheese(gx, sy, .8, False)
                elif r == 1: c.hamleg(gx, sy, .8)
                else: c.sack(gx, sy, .86, (206, 178, 128))
        sidp(c, 1560, 1000, 380, "shrug", "n", flip=True); c.briefcase(1560-250, 1000, 1.1, 1, 0); L(c, "NO MORE MONEY FOR A MONTH", 150, 1500, 54); return c
    c = C(EV); c.text(960, 280, "PANIC", 240, NAVY)
    if T.LT > .5 or not life._new(("pn",)): c.strike(590, 296, 1330, 20)
    if k == 2: t = "IN 1923: THE CORRECT MOVE"; L(c, t, 520, 860, 80, bg=MARI); c.tick(860+(c.tw(t, 80*1.22)+52)/2+70, 524, 40)
    sidp(c, 960, 1040, 300, "self" if k == 2 else "chin", "smile" if k == 2 else "n"); return c


# ================= block B =================
# EP007 block B: narration lines 22 to 44 (how it came to this, the Ruhr, the coffee, quest two).
MAPSEA = (208, 222, 226); WAITW = (224, 214, 192); WAINS = (178, 152, 122)

# ---------- helpers ----------
def b_mapnote(c, t="SKETCH MAP, NOT TO SCALE"):
    w = c.tw(t, 52)+48; c.rect(20, 990, 20+w, 1064, EV, INK, 5, 10); c.text(44, 1026, t, 52, (70, 70, 70), "lm")
def b_map(lonc=10.5, latc=51.0, sy=118, note_=True):
    c = C(MAPSEA); P = c.germap(lonc, latc, sy)
    if note_: b_mapnote(c)
    return c, P
def b_place(c, P, name, t=None, dx=0, dy=-66, size=46, r=14, col=RED, ring=False):
    lo, la = GERPLACES[name]; x, y = P(lo, la); c.ell(x-r, y-r, x+r, y+r, col, INK, 5)
    if ring:
        for i in range(2): rr = 22+30*((T.TT*.8+i/2) % 1); c.ell(x-rr, y-rr, x+rr, y+rr, None, col, 4)
    if t: c.label(x+dx, y+dy, t, size)
    return x, y
def b_soldier(c, x, y, h=240, flip=False, pose="stand", coat="blue"):
    """A soldier, drawn plainly: a coat, a steel helmet, a rifle slung on the back. No fighting is shown anywhere."""
    d = -1 if flip else 1; u = h*1.25/3.5; c.line([(x-d*.52*u, y-.8*u), (x-d*.16*u, y-3.5*u)], max(6, u*.14), (64, 52, 44), False)
    f = c.person(x, y, h, pose, "n", coat, None, None, flip=flip); hx, hy = f["head"]
    c.d.pieslice([(hx-.66*u)*S, (hy-.36*u)*S, (hx+.66*u)*S, (hy+.52*u)*S], 180, 360, fill=(124, 138, 150), outline=INK, width=int(max(3, u*.07)*S)); c.line([(hx-.78*u, hy+.08*u), (hx+.78*u, hy+.08*u)], max(3, u*.1), INK, False)
    return f
def b_works(kind="grey", smoke=True):
    """The works behind their gate, as in ep07.yard, with or without smoke from the chimneys."""
    c = C(PAVE7[kind][0]); bsky(c, 620, kind); c.factory(520, 624, 2.6); c.factory(1500, 624, 2.2, (186, 170, 156))
    if smoke: c.smoke(726, 50, 3); c.smoke(1672, 136, 3)
    c.rect(0, 420, 700, 700, BRICK, INK, 7); c.rect(1220, 420, W, 700, BRICK, INK, 7)
    for yy in range(450, 700, 40):
        for xx in list(range(-20+(yy % 80), 700, 110))+list(range(1240+(yy % 80), W, 110)): c.line([(xx, yy), (xx+60, yy)], 3, shade(BRICK, .8), False)
    for gx in (700, 1220): c.rect(gx-34, 360, gx+34, 700, shade(BRICK, .86), INK, 7); c.rect(gx-46, 336, gx+46, 366, CONC, INK, 6)
    c.rect(0, 700, W, H, PAVE7[kind][0], None); c.line([(0, 700), (W, 700)], 6, INK, False)
    for i in range(8): c.line([(120+i*260, 708), (40+i*290, H)], 3, PAVE7[kind][1])
    return c
def b_wait(price="6,000 M", board=True):
    """A waiting room: a panelled wall, the sign, a chalk price board. No platform, no train: the source says only 'a waiting room'."""
    c = C(WAITW); c.rect(0, 560, W, 800, WAINS, None); c.line([(0, 560), (W, 560)], 6, INK, False)
    for x in range(60, W, 160): c.line([(x, 566), (x, 800)], 4, shade(WAINS, .85), False)
    c.rect(0, 800, W, H, (150, 126, 104), None); c.line([(0, 800), (W, 800)], 6, INK, False)
    for i in range(1, 8): c.line([(i*260-60, 806), (i*280-180, H)], 3, (128, 106, 88))
    c.rect(140, 60, 640, 180, CREAM, INK, 7, 10); c.text(390, 116, "WARTESAAL", 84)
    c.rect(100, 700, 420, 730, WOOD, INK, 6, 4); c.line([(130, 730), (130, 800)], 12, TIMBER, False); c.line([(390, 730), (390, 800)], 12, TIMBER, False); c.rect(100, 600, 420, 630, WOOD, INK, 6, 4); c.line([(130, 630), (130, 700)], 10, TIMBER, False); c.line([(390, 630), (390, 700)], 10, TIMBER, False)
    if board: c.priceboard(1480, 340, 620, 250, [("KAFFEE", price)], size=84)
    return c
def b_table(c, x=880, y=1000, k=1.45, cup=True, full=True):
    c.cafetable(x, y, k)
    if cup: c.cup(x+10, y-158*k, .95, T.TT, full=full, steam=full)
    return y-158*k
def b_flipnote(c, x, y, w, sx=1.0, back=False, t="1 000 000", col=NOTEC):
    """A banknote that can turn over: sx squeezes it sideways while it turns; back=True shows the unprinted side."""
    h = w*.5; ww = w*max(.03, sx); c.rect(x-ww/2, y-h/2, x+ww/2, y+h/2, col if not back else (236, 230, 208), INK, 8, 10)
    if sx > .6 and not back:
        c.rect(x-ww*.46, y-h*.42, x+ww*.46, y+h*.42, None, NOTED, 5, 8); c.text(x, y-h*.08, t, h*.36); c.text(x, y+h*.27, "MARK", h*.17)
        for sgn in (-1, 1): c.ell(x+sgn*ww*.38-h*.09, y-h*.32, x+sgn*ww*.38+h*.09, y-h*.14, None, NOTED, 5)
def b_hudbread(c, when, bread):
    """The date chip with the savings book beside it and what the book buys (the chip in ep07.hud, made wide enough for its words)."""
    x = tag(c, when)+16; t = "= "+bread; w = c.tw(t, 44)+110; c.rect(x, 36, x+w, 112, CREAM, INK, 6, 16); c.rect(x+22, 50, x+62, 98, SPARC, INK, 4, 4); c.text(x+82, 71, t, 44, INK, "lm")
def b_soap(c, x, y, k=1.0, col=(236, 222, 236)):
    """A bar of soap standing on y, with a few suds."""
    c.rect(x-70*k, y-52*k, x+70*k, y, col, INK, max(3, 6*k), 18*k); c.rect(x-46*k, y-40*k, x+46*k, y-12*k, None, shade(col, .8), max(2, 4*k), 10*k)
    for dx, dy, r in ((-56, -68, 14), (-30, -90, 10), (-70, -98, 8)): c.ell(x+dx*k-r*k, y+dy*k-r*k, x+dx*k+r*k, y+dy*k+r*k, WHITE, (120, 150, 190), max(2, 3*k))
def b_hairpin(c, x, y, k=1.0, a=0.0):
    ca, sa = math.cos(a), math.sin(a); R = lambda px, py: (x+(px*ca-py*sa)*k, y+(px*sa+py*ca)*k)
    c.line([R(-60, -10), R(50, -10), R(62, 0), R(50, 10), R(-60, 10)], max(3, 6*k), (70, 64, 60), False)
def b_pad(c, x, y, k=1.0):
    """A writing pad: ruled sheets under a bound top edge."""
    c.rect(x-150*k, y-190*k, x+150*k, y+190*k, WHITE, INK, max(3, 7*k), 6*k); c.rect(x-150*k, y-190*k, x+150*k, y-140*k, (150, 60, 50), INK, max(3, 7*k), 6*k)
    for i in range(6): c.line([(x-120*k, y-90*k+i*46*k), (x+120*k, y-90*k+i*46*k)], max(2, 4*k), (170, 190, 214), False)
def b_suitcase(c, x, y, k=1.0, col=(150, 96, 60)):
    c.rect(x-90*k, y-120*k, x+90*k, y, col, INK, max(3, 6*k), 10*k); c.line([(x-90*k, y-78*k), (x+90*k, y-78*k)], max(2, 5*k), shade(col, .7), False); c.d.arc([(x-30*k)*S, (y-150*k)*S, (x+30*k)*S, (y-100*k)*S], 180, 360, fill=INK, width=int(max(4, 9*k)*S))
    for dx in (-50, 50): c.rect(x+dx*k-9*k, y-88*k, x+dx*k+9*k, y-66*k, BRASS, INK, max(2, 3*k))
def b_parcel(c, x, y, k=1.0, col=(214, 190, 140)):
    c.rect(x-60*k, y-90*k, x+60*k, y, col, INK, max(3, 6*k), 4*k); c.line([(x, y-90*k), (x, y)], max(2, 5*k), RED, False); c.line([(x-60*k, y-45*k), (x+60*k, y-45*k)], max(2, 5*k), RED, False)

# ================= how it came to this =================
def b_steps(k):
    c = C(EV)
    if k == 0:
        c.text(1060, 300, "HOW DID IT COME TO THIS?", 104, NAVY); sidp(c, 330, 990, 400, "chin", "worry")
        for i in range(3):
            q = app(("stp", i), .3, .35+i*.3)
            if q > 0: x = 800+i*270; c.ell(x-90*q, 640-90*q, x+90*q, 640+90*q, MARI, INK, 8); c.text(x, 632, str(i+1), 120*q)
        return c
    L(c, "THREE STEPS", 110, 960, 70); caps = ["1. MOSTLY BY BORROWING", "2. THE DEMAND", "3. MORE PAPER MONEY"]
    for i in range(min(k, 3)):
        x = 96+i*586; a = app(("st", i), .4, .05); cx = x+270
        if a <= 0: continue
        panel(c, x, 220, x+540, 900, caps[i], WHITE, 46)
        if i == 0:
            c.text(cx, 290, "PAYING FOR THE WAR", 50, (110, 100, 88))
            for j in range(3): c.cert(cx-40+j*40, 480+j*80, 1.0, "WAR LOAN")
        if i == 1:
            c.text(cx, 290, "REPARATIONS", 50, (110, 100, 88)); c.rect(cx-150, 350, cx+150, 790, CREAM, INK, 7, 6)
            for j in range(7): squig(c, cx-116, cx+60+(j % 2)*50, 420+j*46, (150, 140, 128), 5, 5)
            c.ell(cx+50, 700, cx+120, 770, RED, INK, 5)
        if i == 2:
            c.text(cx, 290, "SHORT OF FUNDS", 50, (110, 100, 88)); n = 1+int(11*app("mult", 1.4, .2))
            for j in range(n): c.bill(cx-170+(j % 3)*170, 400+(j//3)*110, .92, NOTEC, "M")
    return c
def b_dollar(k):
    c = C(EV); c.bill(400, 420, 2.3, GREEN, "$"); c.text(760, 410, "=", 190)
    if k == 0:
        L(c, "BEFORE THE WAR", 130, 960, 68); c.text(1330, 410, "4.20 MARKS", 170)
        for i in range(4): q = app(("mk", i), .25, .1+i*.12); (c.coin(1010+i*150, 700, 62*q, "1", SILVER) if q > 0 else None)
        for i in range(2): q = app(("pf", i), .25, .6+i*.1); (c.coin(1620+i*104, 716, 44*q, "10", (206, 150, 90)) if q > 0 else None)
        c.text(1330, 860, "FOUR MARKS AND TWENTY PFENNIGS", 50, (110, 100, 88)); return c
    L(c, "DECEMBER 1922", 130, 960, 68); q = app("to76", 1.5, .15); v = 4.2*(7589/4.2)**q; n = int(lerp(1, 14, q))
    for i in range(3): c.marks(1040+i*250, 600, max(1, n-i*3), 1.15)
    c.text(960, 750, num(v)+" MARKS" if q < 1 else "ABOUT 7,600 MARKS", 150, RED)
    if k == 2: L(c, "THE MONTH'S AVERAGE", 915, 960, 56, bg=MARI)
    return c
def b_ruhr(k):
    if k == 0:
        c, P = b_map(9.2, 51.0, 118); b_place(c, P, "BERLIN", "BERLIN", 0, -62); b_place(c, P, "RUHR", "THE RUHR", 10, 74, 50, 18, RED, True)
        c.calpage(250, 360, 1.25, "JANUARY", "11", "1923"); return c
    if k == 1:
        c, P = b_map(6.8, 50.4, 215); rx, ry = b_place(c, P, "RUHR", None, r=20, ring=True); c.label(rx+250, ry-10, "THE RUHR", 60, bg=MARI)
        fx, fy = P(3.3, 49.2); bx, by = P(4.3, 50.6); c.text(fx, fy+70, "FRANCE", 84, (90, 100, 110)); c.text(bx, by-40, "BELGIUM", 64, (90, 100, 110))
        for i, (x0, y0) in enumerate(((fx+150, fy-10), (bx+150, by-30))):
            q = app(("arw", i), 1.0, .2+i*.3)
            if q <= 0: continue
            x1, y1 = lerp(x0, rx-50, q), lerp(y0, ry+(46 if i == 0 else 14), q); arrow(c, x0, y0, x1, y1, NAVY if i == 0 else (120, 84, 58), 16, 42)
        return c
    if k == 2:
        c = b_works("grey"); q = app("march", 1.4, 0)
        for i in range(7): b_soldier(c, lerp(-1750, 170, q)+i*252, 950+(i % 2)*44, 290, False, "walk" if (int(T.TT*5)+i) % 2 == 0 else "stand", "brown" if i % 3 == 2 else "blue")
        c.label(1225, 236, "THE CENTRE OF GERMAN\nHEAVY INDUSTRY", 52); hud(c, "11 JANUARY 1923"); return c
    c = b_stock(); c.logs(440, 1000, 1.35, 3); b_coal(c, 1340, 1000, 1.7); b_soldier(c, 880, 1000, 300, False, "stand", "blue"); b_soldier(c, 1760, 1000, 300, True, "stand", "brown")
    c.label(440, 640, "TIMBER", 56); c.label(1340, 640, "COAL", 56); L(c, "TO FORCE BIGGER DELIVERIES", 250, 1060, 60, bg=MARI); hud(c, "JANUARY 1923"); return c
def b_resist(k):
    if k == 0:
        c = b_works("grey", False); c.rect(734, 380, 1186, 700, (70, 64, 60), INK, 7)
        for x in range(780, 1186, 58): c.line([(x, 386), (x, 696)], 6, (40, 38, 40), False)
        for i, x in enumerate((420, 640, 860, 1080, 1300)): man(c, x, 960+(i % 2)*40, 320, "stand", ("det", "n", "det", "bored", "det")[i], COATS[i % 5], "cap", flip=i > 2)
        b_soldier(c, 1700, 980, 300, True, "stand", "blue"); L(c, "PASSIVE RESISTANCE", 232, 1225, 64, bg=MARI); hud(c, "1923"); return c
    if k == 1:
        c = C(EV); c.bankfront(770, 900, 740, 560, "REICHSBANK"); g = man(c, 330, 900, 250, "hold", "n", "banker", "top", tie=RED); hx, hy = g["hand"]
        c.rect(hx-6, hy-46, hx+124, hy+46, CREAM, INK, 6, 6); c.text(hx+59, hy-4, "IOU", 50); c.label(330, 480, "THE GOVERNMENT", 50)
        q = app("iou", .8, .2); arrow(c, hx+150, hy, lerp(hx+150, 700, q), hy, INK, 14, 38); o = app("out", .9, 1.0)
        if o > 0: arrow(c, 1560, 780, 1560+100*o, 780, RED, 16, 42); c.marks(1780, 870, int(1+7*o), 1.0)
        if o > .9: c.label(1700, 640, "NEW NOTES", 46, bg=MARI)
        c.text(960, 985, "THE CENTRAL BANK CASHES THE GOVERNMENT'S IOUS", 50, (110, 100, 88)); return c
    c = C((206, 204, 198)); c.rect(0, 860, W, H, (150, 146, 140), None); c.line([(0, 860), (W, 860)], 6, INK, False); c.press(670, 880, 1.5, T.TT, 4)
    for i in range(3): c.marks(1440+i*172, 1010, int(3+8*T.LP)-i*2, .95)
    L(c, "IN OTHER WORDS: NEW NOTES", 130, 1200, 62, bg=MARI); return c
B_RATE = [("DEC\n1922", 7589, 0), ("JAN\n1923", 17972, 1), ("JUN\n1923", 109996, 6), ("JUL\n1923", 353412, 7)]
def b_july(k):
    c = C(EV); c.rect(150, 190, 1230, 890, WHITE, INK, 7, 14); c.text(690, 140, "$1 IN MARKS, MONTHLY AVERAGES", 56); g = app("bars", 1.4, .1)
    c.line([(210, 240), (210, 760), (640, 760)], 6, INK, False); c.line([(780, 760), (1190, 760)], 6, INK, False)
    for dx in (0, 46): c.line([(668+dx, 794), (706+dx, 726)], 7, INK, False)
    c.text(705, 390, "FEB TO MAY:\nNOT SHOWN", 44, (110, 100, 88))
    for i, (m, v, x) in enumerate((("DEC\n1922", 7589, 330), ("JAN\n1923", 17972, 520), ("JUN\n1923", 109996, 900), ("JUL\n1923", 353412, 1090))):
        gi = max(0, min(1, g*4-i)) if life._new(("b", i)) or g < 1 else 1; hh = max(6, 440*v/353412*gi); c.rect(x-50, 760-hh, x+50, 760, RED if i == 3 else (150, 160, 178), INK, 6, 4)
        c.text(x, 826, m, 44, (90, 84, 76))
        if gi > .9: c.text(x, 760-hh-42, num(v), 50 if i < 3 else 60, INK if i < 3 else RED)
    sidp(c, 1600, 1010, 340, "point" if k else "chin", "wow" if k else "worry", flip=True)
    if k: L(c, "JULY: ABOUT 350,000", 300, 1570, 52, bg=MARI)
    return c

# ================= the coffee =================
def b_klemp(k):
    if k < 2:
        c = room("dusk", win=(1480, 130, 1800, 430)); f = man(c, 480, 1010, 380, "write", "det", "slate", None, tie=NAVY); c.glasses(f); y = deskf(c, 300, 1060, 1010, 190); book(c, 800, y-44, 1.5); c.candle(990, y, 1.0, T.TT)
        c.line([f["hand"], (f["hand"][0]+64+5*math.sin(T.TT*9), f["hand"][1]-84)], 6, INK, False)
        if k == 0: L(c, "NOTED BY VICTOR KLEMPERER, EARLY AUGUST 1923", 140, 800, 52); L(c, "AS A HISTORIAN QUOTES HIM", 262, 800, 50, bg=MARI); return c
        q = app("thk", .5, .2)
        if q > 0:
            for (dx, dy, r) in ((150, -70, 14), (240, -150, 22)): c.ell(f["head"][0]+dx-r, f["head"][1]+dy-r, f["head"][0]+dx+r, f["head"][1]+dy+r, WHITE, INK, 5)
            c.rect(800, 70, 1420, 590, WHITE, INK, 7, 60); frau(c, 1020, 420, 220*q, "walk" if step() else "stand", "n", "teal"); b_suitcase(c, 1220, 420, .95*q)
            if q > .9: c.text(1110, 508, "HIS WIFE, ON HER WAY\nHOME FROM HOLIDAY", 44)
        return c
    c = b_wait(); q = app("enter", 1.2, .1); x = lerp(-200, 700, q); frau(c, x, 1000, 370, ("walk" if step() else "stand") if q < 1 else "stand", "n", "teal"); b_suitcase(c, x-190, 1000, 1.1); return c
def b_cafe(k):
    if k == 0:
        c = b_wait(); q = app("serve", .9, .2); frau(c, 520, 1000, 370, "stand", "smile", "teal"); b_suitcase(c, 300, 1000, 1.1); c.cafetable(900, 1000, 1.45)
        g = waiter(c, lerp(1620, 1240, q), 1000, 360, "hold", "n", flip=True); cx, cy = (g["hand"][0]-40, g["hand"][1]+20) if q < 1 else (910, 1000-158*1.45); c.cup(cx, cy, .95, T.TT); return c
    if k == 1:
        c = C(WAITW); c.priceboard(960, 430, 1300, 420, [("KAFFEE", "6,000 M")], size=170); tw = c.tw("6,000 M", 170); a = app("und", .5, .3)
        for dy in (0, 26): c.line([(1584-tw, 478+dy), (1584-tw+tw*a, 478+dy)], 10, RED, False)
        c.rect(0, 860, W, H, WAINS, None); c.line([(0, 860), (W, 860)], 6, INK, False); L(c, "THE BOARD: 6,000 MARKS", 780, 960, 60); return c
    if k == 2:
        q = app("wipe", 1.0, .5); c = b_wall("6,000 M" if q < .5 else None, 1300, 400, 900, 340, 120); c.rect(1690, 900, 1900, 1000, WOOD, INK, 6, 6); c.line([(1690, 940), (1900, 940)], 4, TIMBER, False)
        g = waiter(c, 1800, 900, 440, "up", "n", flip=True); hx, hy = g["hand"]; wob = 24*math.sin(T.TT*8)
        c.poly([(hx-76+wob, hy-44), (hx+40+wob, hy-58), (hx+66+wob, hy+8), (hx+24+wob, hy+50), (hx-66+wob, hy+38)], (242, 238, 230), INK, 5); c.line([(hx-30+wob, hy-36), (hx-14+wob, hy+30)], 4, (170, 166, 160), False); c.line([(hx+14+wob, hy-40), (hx+26+wob, hy+26)], 4, (170, 166, 160), False)
        c.cafetable(800, 1000, 1.45); w = frau(c, 420, 1000, 420, "chin", "sleep", "teal"); c.cup(w["hand"][0]+44, w["hand"][1]+62, .9, T.TT); return c
    if k == 3:
        c = b_wall(); c.cafetable(520, 1040, 1.6); c.cup(530, 1040-158*1.6, 1.05, T.TT, steam=False, full=False); g = waiter(c, 1300, 1040, 520, "hold", "n", flip=True); hx, hy = g["hand"]
        c.rect(hx-110, hy-80, hx+10, hy+70, WHITE, INK, 6, 4)
        for i in range(3): squig(c, hx-92, hx-14, hy-44+i*36, INK, 5, 5)
        b_say(c, g, 720, 300, "12,000 MARKS", 92, flip=True); return c
    if k == 4:
        c = b_wall(None, 1440, 240, 640, 230, 84); w = frau(c, 520, 1040, 500, "point", "det", "teal"); b_say(c, w, 1050, 520, "THE BOARD SAID 6,000", 60); return c
    if k == 5:
        c = b_wait(None); frau(c, 500, 1000, 370, "stand", "wow", "teal"); b_suitcase(c, 280, 1000, 1.1); b_table(c, 900, 1000, 1.45, full=False); g = waiter(c, 1270, 1000, 360, "shrug", "wow", flip=True)
        b_say(c, g, 880, 420, "YOU WERE HERE DURING\nTHE OLD PRICE?", 50, flip=True); return c
    c = b_wall(); w = frau(c, 540, 1040, 440, "hold", "smile", "teal"); c.cafetable(960, 1040, 1.5); c.cup(970, 1040-158*1.5, 1.0, T.TT, steam=False, full=False); c.marks(w["hand"][0]+66, w["hand"][1]+40, 2, .75)
    g = waiter(c, 1360, 1040, 440, "point", "smile", flip=True); b_say(c, g, 950, 330, "THEN PAY 6,000", 72, flip=True); return c
def b_holds(k=0):
    c = b_wait(None, board=False); dimc(c, 150, (20, 16, 30)); c.da.ellipse([420*S, 280*S, 1420*S, 1090*S], fill=(255, 236, 190, 70)); c.da.ellipse([540*S, 380*S, 1300*S, 1070*S], fill=(255, 240, 200, 80))
    frau(c, 600, 1000, 370, "stand", "smile", "teal"); b_table(c, 920, 1000, 1.45, full=False); waiter(c, 1240, 1000, 360, "stand", "smile", flip=True); L(c, "AT ONE TABLE", 250, 1500, 64, bg=MARI); return c
def b_aug(k):
    c = C(EV)
    if k == 0:
        c.rect(660, 820, 1260, 850, WOOD, INK, 6, 4); c.ryeloaf(960, 820, 2.5); c.line([(960, 640), (960, 560)], 5, INK, False); c.rect(560, 250, 1360, 560, CREAM, INK, 7, 16); c.text(960, 320, "AUGUST 1923", 62, (110, 100, 88))
        c.text(960, 440, num(lerp(250, 69000, app("to69", 1.0, .1)))+" MARKS", 120, RED); c.text(960, 940, "A KILO OF BREAD, THE MONTH'S AVERAGE", 46, (110, 100, 88)); return c
    c.sparbuch(330, 540, 1.05, 1, "10,000 M"); arrow(c, 610, 540, 720, 540, INK, 16, 44)
    if k == 1:
        cx, a = 1300, 440; kk = a/84; by = 690; cy = by-35*kk; b = 35*kk
        c.text(cx, 250, "ONE KILO, IN SEVEN PARTS", 54, (110, 100, 88)); c.rect(cx-490, by, cx+490, by+28, WOOD, INK, 6, 4); c.ryeloaf(cx, by, kk)
        for i in range(1, 7):
            x = cx-a+2*a*i/7; hh = b*math.sqrt(max(0, 1-((x-cx)/a)**2)); c.line([(x, cy-hh-4), (x, cy+hh+4)], 18, EV, False); c.line([(x-9, cy-hh+6), (x-9, cy+hh-6)], 5, INK, False); c.line([(x+9, cy-hh+6), (x+9, cy+hh-6)], 5, INK, False)
        x1 = cx-a+2*a/7
        if T.LT > .7 or not life._new(("gh7",)): c.da.rectangle([(x1+4)*S, (cy-b-12)*S, (cx+a+12)*S, (by-2)*S], fill=(*EV, 200))
        c.line([(cx-a, by+46), (cx-a, by+80), (x1-4, by+80), (x1-4, by+46)], 8, RED, False); L(c, "A SEVENTH OF A KILO", 880, 1300, 70, bg=MARI); hud(c, "AUGUST 1923"); return c
    y = tbl(c, 860, 1480, 1000, 210); c.ell(960, y-34, 1380, y+22, WHITE, INK, 7); c.ell(1010, y-22, 1330, y+10, None, (200, 200, 200), 4)
    for i in range(3): b_oval(c, 1060+i*108, y-8, 1.0)
    sidp(c, 1700, 1010, 320, "shrug", "sad", flip=True); L(c, "A FEW SLICES", 330, 1170, 70, bg=MARI); hud(c, "AUGUST 1923", bread="0.145 KG OF BREAD"); return c
def b_run(k=0):
    c = bstreet("grey", 640, 6); c.shopde(1240, 644, 540, 300, "BÄCKEREI"); c.shopde(420, 644, 540, 300, "LEBENSMITTEL", goods="grocer"); q = (T.TT*.35) % 1; x = lerp(200, 1100, T.LP)
    s = sidp(c, x, 960, 340, "run", "strain"); c.clothbag(s["hand"][0]+10, s["hand"][1], .9)
    for i in range(3): c.line([(x-190-i*60, 760+i*50), (x-290-i*60, 760+i*50)], 8, (120, 116, 110), False)
    rain(c, 40); hud(c, "AUGUST 1923"); return c

# ================= quest two: find something that holds its value =================
def b_holdq(k=0):
    c = C(EV); s = sidp(c, 560, 990, 400, "hold", "worry"); hx, hy = s["hand"]; w = 420*(1-.3*T.LP); c.mnote(hx+30+w/2, hy+10, w, "MARK")
    arrow(c, hx+540, hy-100, hx+540, hy+100, RED, 18, 46); c.text(1500, 430, "?", 420, RED); return c
def b_pres(k):
    if k == 0:
        c = C(EV); c.mnote(960, 520, 1000, "MARK"); c.redx(960, 520, 230, 34); L(c, "NOT THE MARK", 130, 960, 84, bg=MARI); return c
    if k == 1:
        c = bankhall(); c.rect(470, 760, 650, 1000, WOOD, INK, 7, 6); c.rect(450, 730, 670, 766, WOOD, INK, 6, 4); man(c, 390, 1000, 380, "point", "det", "banker", None, tie=RED)
        for i, x in enumerate((1000, 1180, 1360, 1540, 1700)): man(c, x, 990+(i % 2)*30, 320, "stand", ("n", "worry", "bored", "wow", "n")[i], ("slate", "brown", "banker", "green", "slate")[i], ("bowler", None, "top", None, "fedora")[i], flip=True, tie=NAVY)
        L(c, "BY ONE ACCOUNT: THE CENTRAL BANK'S PRESIDENT", 250, 1040, 50); tag(c, "AUGUST 1923", 170); return c
    c = C(EV); lead, z = ("2", 13) if k == 2 else ("46", 12); c.zeronote(960, 300, 1560, z, 0, NOTEC, lead, 330)
    L(c, "20 TRILLION MARKS OF NEW MONEY A DAY" if k == 2 else "NEXT WEEK, HE SAYS: 46 TRILLION A DAY", 560, 960, 62, bg=MARI); c.press(450, 1040, .95, T.TT, 4)
    g = T.LP if life._new(("stk", k)) else 1
    for i in range(5): c.marks(1010+i*190, 1040, int((3 if k == 2 else 7)+(4 if k == 2 else 8)*g), .9)
    return c
def b_oneside(k):
    c = C(EV); q = 0 if k == 0 else app("turn", .9, .15); sx = abs(math.cos(math.pi*q)); b_flipnote(c, 960, 500, 1100, sx, q > .5)
    if k == 0: L(c, "THE FRONT", 130, 960, 64)
    elif q > .9: c.text(960, 500, "BLANK", 120, (190, 180, 150)); L(c, "THE BACK: NOT PRINTED AT ALL", 130, 960, 64, bg=MARI)
    c.text(960, 900, "SOME NOTES OF 1923 WERE PRINTED ON ONE SIDE ONLY", 50, (110, 100, 88)); return c
def b_padf(k):
    c = C(EV)
    if k == 0:
        c.rect(380, 180, 1540, 930, (74, 68, 66), INK, 8, 10); c.rect(520, 230, 1400, 730, WHITE, INK, 6); c.rect(560, 270, 1360, 690, (198, 192, 180), INK, 4)
        c.rect(640, 430, 1130, 650, (234, 228, 210), INK, 6, 6)
        for i in range(3): squig(c, 680, 880+(i % 2)*70, 480+i*52, (70, 64, 60), 5, 6)
        b_hand(c, 968, 600, (1470, 330), 1.0, (92, 88, 86), (226, 218, 206), (150, 144, 136))
        c.rect(1360, 232, 1400, 728, WHITE, None); c.rect(1403, 190, 1532, 920, (74, 68, 66), None); c.rect(380, 180, 1540, 930, None, INK, 8, 10); c.rect(520, 230, 1400, 730, None, INK, 6); c.rect(560, 270, 1360, 690, None, INK, 4)
        for (x, y, sx, sy) in ((520, 230, 1, 1), (1400, 230, -1, 1), (520, 730, 1, -1), (1400, 730, -1, -1)): c.poly([(x-10*sx, y-10*sy), (x+56*sx, y-10*sy), (x-10*sx, y+56*sy)], (36, 32, 32), INK, 4)
        c.rect(520, 770, 1400, 880, CREAM, INK, 5); c.text(960, 822, "PRESS PHOTOGRAPH, OCTOBER 1923", 50); L(c, "A PHOTOGRAPH, AND ITS CAPTION", 110, 960, 60); return c
    if k == 1:
        m = man(c, 1320, 1010, 380, "write", "det", "green", "cap", flip=True); y = deskf(c, 760, 1640, 1010, 190); hx, hy = m["hand"]
        c.poly([(hx-190, y), (hx+10, y), (hx+44, y-30), (hx-156, y-30)], (236, 230, 208), INK, 5); c.line([(hx+26, hy-72), (hx-34, y-16)], 9, INK, False)
        c.line([(hx-80, y-30), (560, 690)], 4, (120, 110, 98), False); c.rect(150, 260, 970, 690, WHITE, INK, 7, 30); b_flipnote(c, 560, 475, 640, 1, True); n = int(1+4*T.LP) if life._new(("wr",)) else 5
        for i in range(n): squig(c, 300, 620+(i % 2)*160, 372+i*50, (50, 50, 70), 6, 7)
        L(c, "THE CAPTION: WRITING ON THE BACK OF THE ONE-MILLION-MARK NOTE", 130, 960, 50); return c
    b_pad(c, 700, 540, 1.5); c.pricetag(1010, 760, 1.5, "BILLIONS", CREAM, RED); c.line([(850, 700), (900, 745)], 5, INK, False); sidp(c, 1560, 1010, 380, "shrug", "wow", flip=True)
    L(c, "A NEW PAD, THE CAPTION SAYS, WOULD COST BILLIONS", 130, 960, 52, bg=MARI); return c
def b_hem(k):
    if k == 0:
        c = C(EV); L(c, "FOREIGN MONEY HOLDS", 130, 960, 80, bg=MARI); c.rect(260, 560, 1180, 590, WOOD, INK, 6, 4); c.bill(500, 500, 2.0, (176, 196, 226), "F"); c.bill(940, 500, 2.0, GREEN, "$")
        d = 250*T.LP; c.mnote(1540, 420+d, 360, "MARK"); arrow(c, 1540, 560+d, 1540, 660+d, RED, 16, 40); return c
    if k == 1:
        c = room("day", win=(1480, 130, 1800, 430)); c.desk(520, 1000, 700, 200); c.typewriter(840, 800, 1.5); f = man(c, 1360, 1010, 390, "write", "det", "brown", None, flip=True)
        for i in range(4): c.rect(600, 792-i*10, 720, 800-i*10, WHITE, INK, 3)
        L(c, "ERNEST HEMINGWAY, REPORTER", 250, 800, 60); hud(c, "PUBLISHED SEPTEMBER 1922"); return c
    if k == 2:
        c, P = b_map(9.6, 49.6, 190); kx, ky = b_place(c, P, "KEHL", None, r=20, ring=True); c.label(kx+340, ky-104, "KEHL, A BORDER TOWN", 60, bg=MARI); fx, fy = P(4.5, 48.4); c.text(fx, fy, "FRANCE", 90, (90, 100, 110))
        q = app("cross", 1.2, .2); arrow(c, fx+190, fy+10, lerp(fx+190, kx-36, q), lerp(fy+10, ky+6, q), NAVY, 16, 42); return c
    c = C((226, 214, 190)); c.rect(0, 800, W, H, FLOORB, None); c.line([(0, 800), (W, 800)], 6, INK, False); c.rect(620, 640, 1300, 670, WOOD, INK, 6, 4); c.rect(640, 670, 1280, 900, shade(WOOD, .9), INK, 6)
    r = man(c, 380, 980, 380, "hold", "smile", "brown", None); cl = man(c, 1560, 980, 370, "hold", "n", "banker", None, tie=NAVY, flip=True); c.glasses(cl)
    c.bill(780, 590, 1.5, (176, 196, 226), "F"); c.label(740, 440, "10 FRANCS", 58); arrow(c, 920, 590, 1020, 590, INK, 14, 36); n = count(0, 670, 1.1, .2, "m670"); c.marks(1160, 640, 1+int(4*n/670), 1.15); c.label(1230, 440, num(n)+" MARKS", 62, bg=MARI)
    if k == 4: L(c, "10 FRANCS: ABOUT 90 CANADIAN CENTS", 180, 960, 58)
    return c
def b_spend(k):
    if k == 0:
        c = room("day", win=(1480, 130, 1800, 430), wall=(226, 214, 190)); c.cafetable(960, 1000, 1.5); ty = 1000-158*1.5; c.cup(880, ty, .8, T.TT); c.cup(1050, ty, .8, T.TT+1)
        c.ell(915, ty-30, 1015, ty-2, WHITE, INK, 5); c.poly([(935, ty-18), (965, ty-70), (1000, ty-18)], (236, 190, 130), INK, 5)
        man(c, 640, 1010, 380, "hold", "joy", "brown", None); frau(c, 1290, 1010, 360, "hold", "smile", "rose", flip=True); L(c, "ONE DAY OF HEAVY SPENDING, FOR TWO", 250, 800, 56, bg=MARI); return c
    c = bstreet("dusk", 640, 7); q = app("stroll", 1.4, 0); x = lerp(260, 700, q)
    m = man(c, x, 970, 370, "hold", "smile", "brown", None); mh = m["hand"]; b_parcel(c, mh[0]+56, mh[1]+84, 1.0); b_parcel(c, mh[0]+56, mh[1]-6, .75, (196, 170, 150))
    f = frau(c, x+420, 970, 350, "hold", "smile", "rose"); fh = f["hand"]; b_parcel(c, fh[0]+50, fh[1]+66, .85, (190, 200, 170)); L(c, "AT THE END OF THE DAY: 120 MARKS LEFT", 130, 1140, 52); return c
def b_things(k):
    if k == 0:
        c = bstreet("grey", 640, 8); sidp(c, 700, 970, 380, "shrug", "worry"); c.rect(1010, 330, 1590, 650, WHITE, INK, 7, 30); c.bill(1210, 490, 1.6, (176, 196, 226), "F"); c.redx(1470, 490, 62, 20); L(c, "YOU DON'T HAVE FRANCS", 220, 1300, 60); rain(c, 40); return c
    if k == 1:
        c = C(EV); c.bankfront(900, 970, 800, 520, "MUSEUM"); sidp(c, 440, 990, 270, "chin", "n"); L(c, "THE GERMAN HISTORICAL MUSEUM:", 110, 960, 56); L(c, "EVERYONE TRIED TO TURN CASH INTO THINGS", 228, 960, 58, bg=MARI); return c
    c = bstreet("grey", 640, 8); q = app("swap", 1.3, .1); sidp(c, 400, 970, 360, "run" if q < 1 else "hold", "det"); c.marks(680, 970, int(6*(1-q)), 1.0)
    arrow(c, 810, 880, 930, 880, RED, 16, 42)
    for i, x in enumerate((1080, 1300, 1530, 1740)):
        if q*4.4 > i+.4:
            if i == 0: c.shoe(x-20, 950, 1.4)
            elif i == 1: c.typewriter(x, 962, 1.0)
            elif i == 2: c.ryeloaf(x, 962, 1.25)
            else: c.sack(x, 962, 1.15)
    L(c, "AS FAST AS POSSIBLE", 250, 1300, 64, bg=MARI); rain(c, 30); return c
def b_notg(k):
    c = C(EV)
    if k == 0:
        n = count(0, 5800, 1.3, .1, "n58"); c.text(960, 280, ("MORE THAN " if n >= 5800 else "")+num(n), 190, RED)
        for i, (x, t) in enumerate(((400, "TOWNS"), (960, "MUNICIPALITIES"), (1520, "COMPANIES"))):
            if app(("ic", i), .3, .3+i*.35) <= 0: continue
            if i == 0: c.tenement(x-230, 800, 220, 330, TENC[0], 3); c.tenement(x-16, 800, 250, 280, TENC[3], 3)
            if i == 1: c.house(x-110, 800, 1.3); c.house(x+120, 800, 1.1, (214, 200, 170))
            if i == 2: c.factory(x, 800, 1.5)
            c.text(x, 880, t, 60)
        return c
    cols = [(236, 222, 190), (206, 222, 200), (232, 206, 196), (206, 214, 232), (238, 230, 170), (222, 206, 226)]
    for i in range(6):
        q = app(("ng", i), .3, .05+i*.18)
        if q > 0: c.mnote(400+(i % 3)*560, 380+(i//3)*290, 440*q, "NOTGELD", cols[i])
    L(c, "THEIR OWN EMERGENCY MONEY", 110, 960, 64, bg=MARI); c.text(960, 900, "ISSUED BY MORE THAN 5,800 TOWNS, MUNICIPALITIES AND COMPANIES", 50, (110, 100, 88)); return c
def b_goods(k):
    c = C(EV); kinds = ["rye", "coal", "sugar", "bacon"]; n = {0: 0, 1: 1, 2: 3, 3: 4}[k]
    for i in range(4):
        x, y = 500+(i % 2)*920, 410+(i//2)*370; q = app(("gd", kinds[i]), .35, .1+(.6*(i-1) if k == 2 and i else 0)) if i < n else 0
        if q < .95: c.rect(x-290, y-160, x+290, y+160, CREAM, INK, 9, 10); c.rect(x-262, y-134, x+262, y+134, None, NOTED, 6, 6); c.text(x, y-8, "?", 190, (170, 160, 130))
        if q <= 0: continue
        s = 1.5*q; word = kinds[i].upper() if q > .9 else None; c.notgeld(x, y, s, "cubes" if kinds[i] == "sugar" else kinds[i], word)
        if kinds[i] == "sugar": b_cubes(c, x-84*s if word else x, y+8*s, .92*s)
    L(c, "SOME OF IT ISN'T IN MARKS AT ALL", 110, 960, 64, bg=MARI); return c
def b_answer(k):
    c = C(EV)
    if k == 0:
        caps = ["THINGS", "FOOD", "COAL"]
        for i in range(3):
            x = 96+i*586; a = app(("an", i), .35, .1+i*.45); cx = x+270
            if a <= 0: continue
            panel(c, x, 200, x+540, 880, caps[i], WHITE, 76)
            if i == 0: c.shoe(cx-110, 720, 1.1); b_soap(c, cx+140, 730, 1.1); c.typewriter(cx, 500, 1.1)
            if i == 1: c.ryeloaf(cx, 470, 1.7); c.hamleg(cx-20, 680, 1.2)
            if i == 2: b_coal(c, cx, 700, 1.25)
        hud(c, "1923"); return c
    L(c, "ANYTHING BUT MARKS", 130, 960, 84, bg=MARI); s = sidp(c, 520, 1000, 400, "hold", "det"); hx, hy = s["hand"]; c.ryeloaf(hx+96, hy+56, 1.25)
    d = 150*T.LP; c.mnote(1330, 380+d, 300, "MARK"); c.mnote(1240, 690, 240, "MARK"); c.mnote(1420, 670, 240, "MARK")
    c.poly([(1180, 1000), (1130, 700), (1530, 700), (1480, 1000)], (156, 152, 146), INK, 8)
    for i in range(1, 6): c.line([(1130+i*66.6, 706), (1180+i*50, 994)], 5, (112, 108, 104), False)
    c.line([(1124, 700), (1536, 700)], 14, (112, 108, 104), False); hud(c, "1923"); return c
def b_own(k):
    if k == 0:
        c = room("day", win=(1480, 130, 1800, 430)); y = tbl(c, 420, 1320, 1000, 200)
        b_soap(c, 580, y, 1.5); b_soap(c, 810, y, 1.5, (226, 236, 220)); b_soap(c, 700, y-80, 1.5, (240, 230, 200)); b_pincard(c, 1120, y, 1.5)
        c.label(690, 440, "SOAP", 60); c.label(1120, 440, "HAIRPINS", 60); sidp(c, 1640, 1000, 360, "shrug", "n", flip=True); return c
    c = room("day", win=(1480, 130, 1800, 430)); c.piano(1080, 1000, 1.4); sidp(c, 560, 1000, 380, "point", "worry")
    for i in range(3): q = ((T.TT*.6+i/3) % 1); note(c, 760+i*70+q*40, 520-q*150+30*math.sin(i*2+T.TT*4), 1.3, (120, 60, 60) if i % 2 else NAVY)
    L(c, "A PIANO YOU CAN'T PLAY", 150, 860, 64, bg=MARI); return c

# ================= block C =================
# EP007 block C: quest three, "Save your savings" (narration idx 45 to 63). Every function here is prefixed c_.
# The bread counter rests only on the fact table's values: 40 kg (Jan), 7 (Jun), 2.9 (Jul), 0.145 (Aug), "6 or 7 g" (Sep).
# No bodies and no violence are drawn: the February letter is a house whose windows go dark; the looting is an empty shop.
GREYT = (110, 100, 88); MAPSEA = (200, 220, 230); DESKC = (176, 150, 120)
CK = [16, 17, 18, 19, 20, 21, 22]; CORD = CK+[i for i in range(40) if i not in CK]   # the seven loaves left in June are the middle row
DARKO = [(i*17+5) % 40 for i in range(40)]   # the order in which the windows of the house go dark

# ---------- small things ----------
def c_slot(i): return (870+(i % 8)*128, 330+(i//8)*122)
def c_bookl(c, amt="10,000 M"): c.sparbuch(430, 590, 1.25, 1, amt)
def c_board(c, x, y, w=600): c.rect(x-w/2, y, x+w/2, y+28, WOOD, INK, 6, 4)
def c_mapnote(c, t="SKETCH MAP, NOT TO SCALE"):
    w = c.tw(t, 54)+48; c.rect(20, 994, 20+w, 1070, MAPSEA, INK, 4, 10); c.text(44, 1030, t, 54, (50, 80, 96), "lm")
def c_hair(c, f, flip=False, col=(96, 66, 44)):
    """Hair in a bun, for a woman drawn without a hat."""
    u = f["u"]; hx, hy = f["head"]; d = -1 if flip else 1
    c.ell(min(hx-d*.86*u, hx-d*.42*u), hy+.02*u, max(hx-d*.86*u, hx-d*.42*u), hy+.46*u, col, INK, max(3, u*.06)); c.d.pieslice([(hx-.64*u)*S, (hy-.22*u)*S, (hx+.64*u)*S, (hy+.62*u)*S], 180, 360, fill=col, outline=INK, width=int(max(4, u*.07)*S))
def c_bet(c, x, y, h=350, pose="stand", ex="n", flip=False):
    """Betty Scholem as drawn here: a generic figure in a teal dress, hair in a bun. Not a likeness."""
    f = frau(c, x, y, h, pose, ex, "teal", flip, hat=None); c_hair(c, f, flip); return f
def c_old(c, x, y, h=320, pose="stand", ex="n", coat="slate", flip=False):
    """An old lady: grey hair in a bun."""
    f = frau(c, x, y, h, pose, ex, coat, flip, hat=None); c_hair(c, f, flip, (200, 200, 204)); return f
def c_father(c, x, y, h=340, pose="stand", ex="n", flip=False, **k):
    """The father with the life insurance: brown coat, bowler, red tie. Generic."""
    return man(c, x, y, h, pose, ex, "brown", "bowler", flip, RED, **k)
def c_poldoc(c, x, y, k=1.0, words=True):
    """The life-insurance policy: a bordered sheet with a seal. Small copies carry no words."""
    c.rect(x-150*k, y-200*k, x+150*k, y+200*k, CREAM, INK, max(3, 6*k), 6*k); c.rect(x-132*k, y-182*k, x+132*k, y+182*k, None, DGREEN, max(2, 4*k), 4*k)
    if words: c.text(x, y-116*k, "LIFE", 60*k, DGREEN); c.text(x, y-52*k, "INSURANCE", 50*k, DGREEN); c.text(x, y+86*k, "20 YEARS", 56*k)
    for i in range(2 if words else 5): yy = y+(8+i*26)*k if words else y-(110-i*44)*k; c.line([(x-100*k, yy), (x+(90-(i % 2)*40)*k, yy)], max(2, 3*k), (150, 140, 128), False)
    c.ell(x+56*k, y+118*k, x+112*k, y+174*k, RED, INK, max(2, 4*k))
def c_env(c, x, y, k=1.0):
    c.rect(x-80*k, y-52*k, x+80*k, y+52*k, WHITE, INK, max(3, 6*k), 4*k); c.line([(x-80*k, y-52*k), (x, y+6*k), (x+80*k, y-52*k)], max(2, 5*k), INK, False)
def c_basket(c, x, y, k=1.0):
    """An empty shopping basket hanging from (x, y)."""
    c.d.arc([(x-44*k)*S, (y-10*k)*S, (x+44*k)*S, (y+90*k)*S], 180, 360, fill=INK, width=int(max(3, 6*k)*S))
    c.poly([(x-56*k, y+40*k), (x+56*k, y+40*k), (x+40*k, y+110*k), (x-40*k, y+110*k)], (206, 170, 110), INK, max(3, 5*k))
    for i in (-1, 0, 1): c.line([(x+i*26*k, y+46*k), (x+i*20*k, y+104*k)], max(2, 3*k), (150, 116, 70), False)
    c.line([(x-50*k, y+66*k), (x+50*k, y+66*k)], max(2, 3*k), (150, 116, 70), False)
def c_lines(c, x0, x1, y0, y1, gap=30, col=(176, 166, 148)):
    y = y0; i = 0
    while y < y1: c.line([(x0, y), (x1-((i*37) % 3)*30, y)], 4, col, False); y += gap; i += 1

# ================= the savings book in bread =================
def c_back(k=0):
    c = room("dusk", win=(1500, 130, 1820, 430)); y = tbl(c, 640, 1500, 1010, 190); c.candle(1420, y, 1.0, T.TT)
    if k == 0:
        q = app("cbk", .9, .1); s = sidp(c, lerp(150, 400, q), 1000, 380, "hold" if q > .95 else ("walk" if step() else "hold"), "worry"); c.sparbuch(s["hand"][0]+62, s["hand"][1]-40, .5, word="")
    else:
        sidp(c, 400, 1000, 380, "point", "worry"); c.poly([(900, y-34), (1010, y-28), (1120, y-34), (1120, y-6), (1010, y), (900, y-6)], CREAM, INK, 5); c.line([(1010, y-28), (1010, y)], 4, INK, False)
        c_inset(c, 950, 170, 1460, 560, 1010, y-34); c_openbook(c, 1205, 372, 1.0); L(c, "BACK TO THE SAVINGS BOOK", 250, 450, 52)
    hud(c, "1923"); return c
def c_jan(k=0):
    c = C(EV); c_bookl(c); n = count(0, 40, 1.1, .1, "jan40")
    for i in range(n): x, y = c_slot(i); c.ryeloaf(x, y, .62)
    L(c, "JANUARY: 40 KILOS OF BREAD", 190, 1320, 60, bg=MARI); hud(c, "JANUARY 1923", bread="40 KG"); return c
def c_shrink(m):
    """What the savings book buys, month by month: m is "jun", "jul", "aug", "sep" or "crumb". The stills of narration line 47 are chosen by listing months."""
    c = C(EV); c_bookl(c)
    if m == "jun":
        q = app("jun7", 1.5, .15); n = int(round(lerp(40, 7, min(1, q/.6)))); g = max(0.0, min(1.0, (q-.65)/.35)); g = g*g*(3-2*g)
        if g > 0: c_board(c, 1290, 640, 1080)
        for j, i in enumerate(CORD[:n]):
            x, y = c_slot(i)
            if j < 7: c.ryeloaf(lerp(x, 840+j*150, g), lerp(y, 640, g), lerp(.62, .86, g))
            else: c.ryeloaf(x, y, .62)
        L(c, "JUNE: 7 KILOS", 190, 1320, 66, bg=MARI); hud(c, "JUNE 1923", bread="7 KG")
    elif m == "jul":
        q = app("jul3", 1.2, .15); g = max(0.0, min(1.0, (q-.5)/.5)); g = g*g*(3-2*g); c_board(c, 1300, 700, 1000)
        for i in range(7):
            x0, y0 = 840+i*150, 640
            if i >= 3:
                if q < (7-i)*.11: c.ryeloaf(x0, y0, .86)
            else: c.ryeloaf(lerp(x0, 1000+i*300, g), lerp(y0, 700, g), lerp(.86, 1.5, g))
        if g >= 1: c.rect(1696, 588, 1740, 699, EV, None); c.ell(1678, 606, 1708, 694, CRUMBC, INK, 5)   # the third loaf is not quite whole
        L(c, "JULY: NOT QUITE 3 KILOS", 190, 1320, 64, bg=MARI); hud(c, "JULY 1923", bread="2.9 KG")
    elif m == "aug":
        c_board(c, 1300, 700, 760); c.ryeloaf(1300, 700, 2.4); a = app("aug7", .8, .3)
        for i in range(1, 7): xx = 1098+404*i/7; c.line([(xx, 546), (xx, 694)], 4, CRUMBC, False)
        c.da.rectangle([1157*S, 520*S, 1512*S, 699*S], fill=(*EV, int(215*a)))
        if a >= 1: c.line([(1156, 540), (1156, 698)], 5, INK, False)
        L(c, "AUGUST: A SEVENTH OF A KILO", 190, 1320, 60, bg=MARI); hud(c, "AUGUST 1923", bread="0.145 KG")
    elif m == "sep":
        c_board(c, 1220, 720, 520); q = app("sep", 1.1, .15); c.breadslice(1220, 720, lerp(1.6, .22, q))
        if q >= 1: rr = 46+8*math.sin(T.TT*5); c.ell(1220-rr, 706-rr, 1220+rr, 706+rr, None, RED, 6)
        sidp(c, 1700, 1000, 330, "chin", "worry", flip=True); L(c, "SEPTEMBER: 6 OR 7 GRAMS", 190, 1320, 62, bg=MARI); hud(c, "SEPTEMBER 1923", bread="6 OR 7 G")
    else:
        c_board(c, 1220, 760, 500); c.poly([(1208, 760), (1212, 746), (1226, 744), (1234, 760)], CRUMBC, INK, 3); cx, cy, r = 1220, 490, 170
        c.line([(1196, 652), (1216, 748)], 3, GREYT, False); c.line([(1252, 656), (1226, 748)], 3, GREYT, False)
        s = sidp(c, 1740, 1000, 320, "point", "sad", flip=True); hx, hy = s["hand"]
        c.line([(cx+r*.7, cy+r*.7), (hx, hy)], 34, INK, False); c.line([(cx+r*.7, cy+r*.7), (hx, hy)], 22, WOOD, False); c.ell(cx-r, cy-r, cx+r, cy+r, (236, 244, 244), INK, 12)
        c.poly([(cx-70, cy+50), (cx-84, cy-10), (cx-30, cy-64), (cx+40, cy-58), (cx+86, cy-6), (cx+60, cy+52), (cx-6, cy+66)], CRUMBC, RYE, 12)
        for dx, dy in ((-30, -10), (20, -24), (10, 22), (-44, 26), (44, 16)): c.ell(cx+dx-7, cy+dy-7, cx+dx+7, cy+dy+7, (200, 160, 104), None)
        c.ell(hx-17, hy-17, hx+17, hy+17, PAPER, INK, 6); L(c, "A CRUMB", 200, 1640, 76, bg=MARI); hud(c, "SEPTEMBER 1923", bread="6 OR 7 G")
    return c

# ================= the notice in the paper =================
def c_notice(k):
    if k == 0:
        c = C(MAPSEA); P = c.germap(12.6, 51.15, 118); x, y = P(*GERPLACES["WASSERBURG"])
        for i in range(3): rr = 24+34*((T.TT*.8+i/3) % 1); c.ell(x-rr, y-rr, x+rr, y+rr, None, RED, 4)
        c.ell(x-14, y-14, x+14, y+14, RED, INK, 5); c.label(x-170, y-116, "WASSERBURG AM INN", 52); L(c, "ONE BAVARIAN TOWN", 600, 1540, 62, bg=MARI); c_mapnote(c); hud(c, "END OF SEPTEMBER 1923"); return c
    c = C(EV); c.rect(330, 120, 1590, 1020, CREAM, INK, 8, 6); c.text(960, 204, "THE LOCAL PAPER", 92); c.line([(380, 268), (1540, 268)], 6, INK, False); c.text(960, 312, "END OF SEPTEMBER 1923", 50, GREYT); c.line([(380, 354), (1540, 354)], 3, INK, False)
    for j in range(3): c_lines(c, 390+j*392, 390+j*392+340, 400, 990)
    a = app("ntc", .35, .25)
    if a > 0:
        w, h = 480*a, 210*a; c.rect(960-w, 650-h, 960+w, 650+h, WHITE, INK, 9, 4); c.rect(960-w+16, 650-h+16, 960+w-16, 650+h-16, None, INK, 3, 2)
        if a >= 1: c.text(960, 516, "NOTICE FROM THE TOWN'S BANKS", 54, GREYT); c.text(960, 630, "NO MORE TRANSACTIONS", 84); c.text(960, 750, "UNDER 50 MILLION MARKS", 84, RED)
    return c
def c_bank(k):
    c = c_hall(); man(c, 520, 880, 340, "stand", "n", "banker", None, tie=RED); c.rect(180, 640, 1200, 700, WOOD, INK, 6, 4); c.rect(200, 700, 1180, 930, shade(WOOD, .9), INK, 6)
    c.rect(800, 170, 1660, 440, CREAM, INK, 7, 10); c.text(1230, 222, "TRANSACTIONS UNDER", 52, GREYT); c.text(1230, 308, "50,000,000 MARKS", 92, RED); c.text(1230, 394, "NO LONGER HANDLED", 52, GREYT)
    if k == 1:
        s = sidp(c, 1500, 1010, 310, "hold", "worry", flip=True); q = app("ybk", .3, .1)
        if q > .3: c.sparbuch(s["hand"][0]-44, s["hand"][1]-34, .44*q, word="")
        L(c, "YOUR BOOK SAYS 10,000 MARKS", 556, 1310, 56, bg=MARI)
    hud(c, "END OF SEPTEMBER 1923"); return c

# ================= wiped out =================
def c_wiped(k):
    if k == 0:
        c = bstreet("grey", 640, 5)
        for i, x in enumerate((240, 580, 1340, 1680)):
            f = man(c, x, 930, 300, "self", ("sad", "worry", "bored")[i % 3], COATS[i % 5], ("fedora", "cap", "bowler")[i % 3]) if i % 2 == 0 else frau(c, x, 930, 290, "self", ("worry", "sad")[(i//2) % 2], ("rose", "blue", "green")[i % 3])
            c.sparbuch(f["hand"][0]+8, f["hand"][1]+10, .3, word="")
        s = sidp(c, 960, 990, 360, "self", "worry"); c.sparbuch(s["hand"][0]+10, s["hand"][1]+12, .36, word="")
        L(c, "YOU'RE NOT ALONE", 150, 1180, 72, bg=MARI); hud(c, "1923"); return c
    c = C(EV)
    if k == 1:
        c.bankfront(110, 950, 720, 470, "GERMAN HISTORICAL MUSEUM"); c_openbook(c, 1400, 480, 1.45, struck=.5)
        L(c, "SAVINGS WERE WIPED OUT", 820, 1400, 64, bg=MARI); return c
    c_old(c, 440, 1020, 320, "stand", "sad", "slate"); man(c, 960, 1020, 330, "stand", "worry", "brown", "fedora"); kid(c, 1480, 1020, 220, "stand", "sad", "green")
    for i, x in enumerate((440, 960, 1480)):
        c.sparbuch(x, 370, .62, word="")
        if T.LT > .3+i*.3 or not life._new(("gen", i)): c.redx(x, 370, 84, 20)
    L(c, "THE SAVINGS OF GENERATIONS", 150, 960, 68); return c

# ================= the life insurance =================
def c_policy(k):
    if k == 0:
        c = room("day", win=(160, 150, 480, 450)); f = man(c, 1420, 1000, 380, "chin", "n", "slate", None, flip=True, tie=NAVY); q = app("pth", .5, .4)
        if q > 0:
            for (dx, dy, r) in ((-150, -50, 14), (-230, -120, 22)): c.ell(f["head"][0]+dx-r, f["head"][1]+dy-r, f["head"][0]+dx+r, f["head"][1]+dy+r, WHITE, INK, 5)
            c.rect(610, 150, 1140, 620, WHITE, INK, 7, 60); c_father(c, 770, 580, 250*q, "stand", "smile"); c_poldoc(c, 1000, 400, .5*q, False)
        L(c, "ONE MAN, REMEMBERING HIS FATHER", 868, 760, 54); return c
    if k == 1:
        c = room("day", wall=SEPIA, win=None); c_office(c); man(c, 1540, 1000, 350, "point", "smile", "banker", None, flip=True, tie=RED); fa = c_father(c, 650, 1000, 370, "write", "n")
        hx, hy = fa["hand"]; c.rect(hx-40, 800, hx+190, 812, WHITE, INK, 4); c.line([(hx+10, hy+10), (hx+30, 802)], 6, INK, False); c_poldoc(c, 1180, 716, .45, False)
        L(c, "A 20-YEAR POLICY, TAKEN OUT IN 1903", 270, 640, 54, bg=MARI); hud(c, "1903"); return c
    c = C(EV); q = app("yrs", 1.7, .1); yr = int(round(lerp(1903, 1923, q))); c.text(960, 230, "YEAR "+str(yr-1903), 200, NAVY); c.line([(240, 640), (1680, 640)], 8, INK, False)
    for i in range(21):
        x = 260+i*70; c.line([(x, 620), (x, 660)], 5, INK, False)
        if i < yr-1903: c.coin(x+35, 720, 27, "M")
    c.text(260, 796, "1903", 56, GREYT); c.text(1700, 796, "20 YEARS LATER", 56, GREYT, "rm"); c_father(c, 260+70*(yr-1903), 632, 210, "walk" if (q < 1 and step()) else "stand", "n")
    L(c, "HE MADE THE PAYMENTS EVERY MONTH", 890, 860, 58); return c
def c_due(k):
    if k == 0:
        c = room("day", win=None); c_office(c); man(c, 1540, 1000, 350, "hold", "n", "banker", None, flip=True, tie=RED); fa = c_father(c, 520, 1000, 370, "hold", "smile"); c_poldoc(c, fa["hand"][0]+66, fa["hand"][1]-50, .34, False)
        c.marks(1070, 810, count(0, 5, .8, .4, "duem"), .9); L(c, "THE POLICY CAME DUE", 270, 640, 60); return c
    if k == 1:
        c = bstreet("grey", 640, 6); c.shopde(1240, 644, 560, 310, "BÄCKEREI"); q = app("fwalk", 1.5, 0); x = lerp(180, 1000, q); fa = c_father(c, x, 950, 340, "hold" if (q >= 1 or step()) else "walk", "n")
        c.marks(fa["hand"][0]+56, fa["hand"][1]+34, 5, .6); rain(c, 40); L(c, "HE CASHED IT IN", 150, 760, 62); return c
    c = C(EV); c_poldoc(c, 400, 560, 1.1); arrow(c, 640, 560, 840, 560, INK, 16, 44); c_board(c, 1180, 660, 560); c.ryeloaf(1180, 660, 2.6); c_father(c, 1700, 1010, 320, "stand", "sad", flip=True)
    L(c, "AND BOUGHT A SINGLE LOAF OF BREAD", 150, 960, 62, bg=MARI); return c

# ================= fixed incomes; the February letter =================
def c_fixed(k):
    c = C(EV)
    if k == 0:
        s = sidp(c, 520, 1000, 360, "hold", "sad"); c.sparbuch(s["hand"][0]+50, s["hand"][1]-40, .45, word=""); c.label(520, 420, "A SAVER", 56)
        o = c_old(c, 1340, 1000, 330, "hold", "worry", "slate"); c_env(c, o["hand"][0]+70, o["hand"][1]-10, .8); c.label(1340, 420, "A PENSIONER", 56)
        L(c, "IT ISN'T ONLY SAVERS", 170, 960, 70, bg=MARI); return c
    c_old(c, 250, 1000, 330, "stand", "worry", "slate"); box = c.chartbox(520, 250, 1720, 850, "A FIXED INCOME, 1923"); p = app("fx", 1.4, .2)
    c.plot(box, [(0, .22), (1, .22)], 1, TEAL, 12, False); c.plot(box, [(i/12, .22+.76*(i/12)**3) for i in range(13)], p, RED, 13, True)
    c.text(box[2]-110, box[3]-(box[3]-box[1])*.22-46, "INCOME", 52, TEAL)
    if p > .9: c.text(box[2]-250, box[1]+60, "PRICES", 56, RED)
    c.text(1120, 916, "A SKETCH, NOT MEASURED FIGURES", 44, GREYT); return c
def c_letter(k):
    if k == 0:
        c = C(DESKC); c.rect(380, 100, 1540, 1060, WHITE, INK, 8, 6); c.text(1470, 196, "BERLIN, 2 FEBRUARY 1923", 58, INK, "rm"); p = app("wr", 1.7, .1)*7; tip = None
        for i in range(7):
            f = max(0.0, min(1.0, p-i))
            if f > 0: x1 = 460+(1000-(i % 3)*90)*f; squig(c, 460, x1, 330+i*86, (60, 70, 110), 5, 7); tip = (x1, 330+i*86)
        if tip and p < 7:
            c.line([tip, (tip[0]+70, tip[1]-150)], 12, INK, False); c.line([tip, (tip[0]+70, tip[1]-150)], 6, (120, 84, 58), False); c.ell(tip[0]+20, tip[1]-100, tip[0]+76, tip[1]-44, PAPER, INK, 6)
        if p >= 7: c.text(1380, 960, "WOLFGANG", 60, (60, 70, 110), "rm")
        hud(c, "FEBRUARY 1923"); return c
    kind = "dusk" if k < 3 else "night"; q = SHADE[kind]; c = C(PAVE7[kind][0]); bsky(c, 760, kind); n = [38, int(round(lerp(38, 30, T.LP))), int(round(lerp(30, 22, T.LP)))][k-1]; lit = set(DARKO[:n])
    c.tenement(-80, 904, 500, 560, shade(TENC[3], q), 4, {1, 6, 9, 14}); c.tenement(1500, 904, 520, 600, shade(TENC[1], q), 4, {2, 5, 11, 16, 18}); c.tenement(460, 904, 1000, 690, shade(TENC[0], q), 4, lit, base=150)
    c.rect(900, 770, 1020, 904, (70, 50, 40), INK, 6, 4); c.ell(996, 834, 1010, 848, BRASS, INK, 3)
    c.rect(0, 900, W, H, PAVE7[kind][0], None); c.line([(0, 900), (W, 900)], 6, INK, False)
    if k == 1:
        for i, (x, h) in enumerate(((700, 210), (1180, 200), (1320, 215))): c_old(c, x, 1010, h, "stand", ("n", "worry", "sad")[i], ("slate", "brown", "blue")[i], i > 0)
        L(c, "A HOUSE WHERE MANY OLD LADIES LIVE ON SMALL PENSIONS", 150, 1170, 50)
    else: L(c, "ALMOST EVERY WEEK SOMEONE DIES OF EXHAUSTION", 150, 1170, 52)
    hud(c, "FEBRUARY 1923"); return c

# ================= October =================
def c_oct(k):
    c = C(EV)
    if k == 0: c.calpage(1060, 500, 1.8, "1923", "OCT"); sidp(c, 400, 1010, 340, "stand", "wow"); return c
    if k == 1:
        L(c, "WHOLESALE PRICES: DOUBLING EVERY 3.7 DAYS", 150, 960, 58, bg=MARI)
        for i in range(5):
            if T.LP*6 > i or not life._new(("dbl", i)):
                x = 280+i*340; c.marks(x, 760, 2**i, 1.35); c.text(x, 836, ("DAY 0", "DAY 3.7", "DAY 7.4", "DAY 11.1", "DAY 14.8")[i], 56, GREYT)
                if i: c.text(x-170, 660, "×2", 76, RED)
        c.text(960, 950, "WHAT THAT RATE MEANS: A SUM, NOT A DAY-BY-DAY RECORD", 48, GREYT); return c
    q = app("twr", 1.6, .1); c.rect(820, 1000, 1400, 1026, WOOD, INK, 6, 4); c.marks(1100, 1000, int(lerp(16, 92, q)), 1.0); sidp(c, 500, 1010, 340, "chin", "wow")
    L(c, "THE MEASURED PEAK", 420, 1590, 62, bg=MARI); c.text(1590, 530, "OCTOBER 1923", 54, GREYT); return c
def c_betty(k):
    if k == 0:
        c = room("day", win=(1480, 130, 1800, 430)); f = c_bet(c, 700, 1010, 380, "write", "n"); y = tbl(c, 520, 1320, 1010, 200); hx, hy = f["hand"]
        c.rect(hx-70, y-12, hx+190, y, WHITE, INK, 4); c.line([(hx+8, hy+6), (hx+56+5*math.sin(T.TT*9), hy-76)], 6, INK, False); c.ell(hx-16, hy-16, hx+16, hy+16, PAPER, INK, 6)
        L(c, "BETTY SCHOLEM, A PRINTER'S WIFE", 270, 800, 56, bg=MARI); hud(c, "BERLIN, 15 OCTOBER 1923"); return c
    if k == 1:
        c = C(EV); b = c_bet(c, 380, 1000, 340, "hold", "n"); s = man(c, 1540, 1000, 340, "hold", "smile", "slate", None, flip=True); q = app("env", 1.3, .15)
        x0, y0 = b["hand"][0]+90, b["hand"][1]-10; x1, y1 = s["hand"][0]-84, s["hand"][1]-6; P = lambda t: (lerp(x0, x1, t), lerp(y0, y1, t)-230*math.sin(math.pi*t))
        for i in range(int(18*q)): px, py = P(i/18); c.ell(px-6, py-6, px+6, py+6, GREYT, None)
        ex, ey = P(q); c_env(c, ex, ey, 1.0); c.ell(s["hand"][0]-15, s["hand"][1]-15, s["hand"][0]+15, s["hand"][1]+15, PAPER, INK, 5)
        c.label(380, 470, "BETTY SCHOLEM", 52); c.label(1540, 470, "HER SON", 52); L(c, "A LETTER FROM BERLIN, MID-OCTOBER 1923", 140, 960, 58); return c
    if k == 2:
        c = C(EV); c.calpage(330, 400, .85, "OCT", "15", "1923"); c_board(c, 620, 860, 620); c.ryeloaf(620, 860, 2.7); c.line([(760, 720), (1040, 560)], 5, INK, False); a = app("t540", .3, .1)
        if a > 0: c.rect(1380-420*a, 480-150*a, 1380+420*a, 480+150*a, CREAM, INK, 7, 16)
        if a >= 1: c.text(1380, 410, "A LOAF TODAY", 56, GREYT); c.text(1380, 520, "540 MILLION MARKS", 86, RED)
        return c
    c = room("day", win=None); y = tbl(c, 980, 1640, 1010, 190); c.ryeloaf(1310, y, 1.5); f = c_bet(c, 520, 1010, 400, "point", "worry"); c_say(c, f, 1000, 330, "TOMORROW, SURELY\nTWICE AS MUCH.", 70); hud(c, "BERLIN, 15 OCTOBER 1923"); return c
def c_lucky(k):
    if k == 0:
        c = C(EV); d = count(15, 23, 1.2, .15, "d1523"); c.calpage(540, 500, 1.4, "OCT", "15", "1923"); arrow(c, 800, 500, 1100, 500, INK, 16, 44); c.calpage(1380, 500, 1.4, "OCT", str(d), "1923"); L(c, "EIGHT DAYS LATER", 900, 960, 64, bg=MARI); return c
    if k == 1:
        c = room("day", win=None); c.calpage(1730, 400, .78, "OCT", "23", "1923"); f = c_bet(c, 420, 1010, 380, "write", "smile"); y = tbl(c, 260, 1060, 1010, 200); hx, hy = f["hand"]
        c.rect(hx-70, y-12, hx+190, y, WHITE, INK, 4); c.line([(hx+8, hy+6), (hx+56+5*math.sin(T.TT*9), hy-76)], 6, INK, False); c.ell(hx-16, hy-16, hx+16, hy+16, PAPER, INK, 6)
        c_say(c, f, 1080, 400, "IT'S LUCKY WE'RE IN THE BUSINESS\nOF PRINTING MONEY.", 60); hud(c, "BERLIN, 23 OCTOBER 1923"); return c
    c = C((208, 202, 192)); c.rect(0, 900, W, H, (150, 142, 136), None); c.line([(0, 900), (W, 900)], 6, INK, False); c.press(760, 900, 1.45, T.TT, 4); c.rect(1360, 870, 1600, 900, WOOD, INK, 6, 4); c.marks(1480, 870, 4+int(8*T.LP), .9)
    c_bet(c, 1760, 1010, 300, "stand", "smile", flip=True); L(c, "THE FAMILY FIRM: A PRINTING BUSINESS", 250, 1200, 54); hud(c, "BERLIN, 23 OCTOBER 1923"); return c
def c_climb(k):
    c = C(EV); L(c, "BREAD, IN BETTY SCHOLEM'S LETTER OF 23 OCTOBER 1923", 130, 960, 50); c_board(c, 480, 800, 560); c.ryeloaf(480, 800, 2.6); vals = ["900 MILLION", "2.5 BILLION", "5.5 BILLION"]
    if k == 0: f = c_bet(c, 1380, 1010, 360, "hold", "worry", flip=True); c.rect(f["hand"][0]-200, f["hand"][1]-150, f["hand"][0]-20, f["hand"][1]+70, WHITE, INK, 6, 4); c_lines(c, f["hand"][0]-180, f["hand"][0]-40, f["hand"][1]-120, f["hand"][1]+50, 28)
    for i in range(k):
        y = 330+i*200; a = app(("cl", i), .3, .05); last = i == k-1
        if a <= 0: continue
        c.rect(1320-400*a, y-82*a, 1320+400*a, y+82*a, CREAM, INK, 7, 14)
        if a >= 1:
            c.text(1320, y-4, vals[i]+" MARKS", 86 if last else 70, RED if last else GREYT)
            if not last: c.strike(980, y, 1660, 12)
    return c

# ================= the ambassador's sum; the tram =================
def c_amb(k):
    if k == 0:
        c = room("day", win=None, wall=(206, 212, 196)); c.rect(1460, 170, 1830, 800, WOOD, INK, 7, 6)
        for r in range(4):
            sy = 320+r*156; c.rect(1476, sy, 1814, sy+14, shade(WOOD, .8), INK, 4)
            for i in range(8): bx = 1486+i*40; bh = 96+((i*37+r*23) % 4)*10; c.rect(bx, sy-bh, bx+32, sy, ((150, 70, 60), (60, 90, 110), (90, 120, 80), (170, 140, 80))[(i+r) % 4], INK, 3)
        f = man(c, 760, 1000, 390, "write", "smug", "banker", None, tie=NAVY); c.desk(600, 1000, 720, 236); hx, hy = f["hand"]
        c.rect(hx-60, 752, hx+200, 764, WHITE, INK, 4); c.line([(hx+8, hy+6), (hx+56+5*math.sin(T.TT*9), hy-76)], 6, INK, False); c.ell(hx-17, hy-17, hx+17, hy+17, PAPER, INK, 6)
        L(c, "THE BRITISH AMBASSADOR, LORD D'ABERNON", 250, 740, 54, bg=MARI); L(c, "AS ONE HISTORY QUOTES HIM", 370, 740, 50); hud(c, "21 OCTOBER 1923"); return c
    c = C(EV)
    if k == 1:
        c.rect(300, 170, 1500, 800, WOOD, INK, 7, 8); c.rect(324, 194, 1476, 776, (56, 70, 64), INK, 5); c.text(900, 330, "AT 60 BILLION MARKS", 104, PAPER); c.text(900, 470, "TO THE POUND", 104, PAPER)
        if T.LT > .6 or not life._new(("am6",)): c.text(900, 650, "60,000,000,000", 120, (252, 236, 150))
        man(c, 1700, 1010, 340, "point", "smug", "banker", None, flip=True, tie=NAVY); return c
    if k == 2:
        q = app("secs", 1.7, .1); c.text(960, 300, ("ABOUT 60.7 BILLION" if q >= 1 else num(60.7e9*q*q)), 130, RED); c.text(960, 420, "SECONDS", 70, NAVY); c.line([(220, 620), (1700, 620)], 8, INK, False)
        for x in (220, 1700): c.line([(x, 590), (x, 650)], 8, INK, False)
        c.text(220, 700, "THE BIRTH OF CHRIST", 52, GREYT, "lm"); c.text(1700, 700, "1923", 56, GREYT, "rm"); x = lerp(220, 1700, q); c.ell(x-20, 600, x+20, 640, RED, INK, 5)
        clockf(c, 520, 880, 100, 3, (T.TT*40) % 60); c.text(1160, 856, "1,923 YEARS OF SECONDS", 54, GREYT); c.text(1160, 930, "(OUR ARITHMETIC)", 50, GREYT); return c
    c.text(960, 300, '"APPROXIMATELY EQUAL TO ONE MARK', 80); c.text(960, 410, "FOR EVERY SECOND WHICH HAS ELAPSED", 80); c.text(960, 520, 'SINCE THE BIRTH OF CHRIST"', 80)
    L(c, "LORD D'ABERNON, 21 OCTOBER 1923, AS QUOTED IN A HISTORY", 670, 960, 50); man(c, 380, 1050, 230, "self", "smug", "banker", None, tie=NAVY); c.coin(1380, 900, 84, "M"); clockf(c, 1600, 900, 90, 3, (T.TT*40) % 60); return c
def c_tramsc(k):
    c = bstreet("day" if k == 0 else "grey", 640, 7); c.line([(0, 452), (W, 452)], 4, INK, False); c.line([(1560, 560), (1560, 950)], 12, (70, 64, 60), False); c.rect(1290, 320, 1830, 570, CREAM, INK, 7, 10); c.text(1560, 380, "TRAM FARE", 52, GREYT)
    if k == 0: c.tram(620, 930, 1.25, wire=452); c.text(1560, 480, "70 MARKS", 92); s = sidp(c, 1220, 980, 300, "hold", "smile"); c.mnote(s["hand"][0]+50, s["hand"][1]-10, 90, "", sub=None); hud(c, "BERLIN, 2 JANUARY 1923")
    elif k == 1:
        q = app("trm", 1.6, 0); c.tram(lerp(-500, 620, q), 930, 1.25, wire=452); c.text(1500, 480, "70 MARKS", 84)
        if T.LT > .5 or not life._new(("f70",)): c.strike(1340, 486, 1660, 14)
        for i in range(2): ax = 1730+i*50; arrow(c, ax, 532, ax, 432-10*math.sin(T.TT*6+i), RED, 10, 22)
        sidp(c, 1220, 980, 300, "stand", "worry"); hud(c, "BERLIN, 1923")
    else: c.tram(620, 930, 1.25, wire=452); c.text(1560, 480, "1.5 BILLION MARKS", 62, RED); s = sidp(c, 1220, 980, 300, "hold", "wow"); c.clothbag(s["hand"][0]+4, s["hand"][1]+6, .8); rain(c, 40); hud(c, "BERLIN, 27 OCTOBER 1923")
    return c

# ================= farmers; hunger; the war loans =================
def c_farm(k):
    if k == 0:
        c = C(); c.bg("field", 640); c.cottage(1380, 700, 440, 220)
        for x, y, t in ((1480, 970, None), (1740, 970, None), (1610, 1010, "GRAIN")): c.sack(x, y, 1.35, (214, 190, 140), t)
        f = man(c, 1140, 1000, 380, "stand", "angry", "green", None, flip=True); c.strawhat(f); b = man(c, 480, 1000, 360, "hold", "worry", "slate", "fedora"); c.marks(b["hand"][0]+70, b["hand"][1]+40, 4, .9)
        if T.LT > .6 or not life._new(("nog",)): c.redx(b["hand"][0]+70, b["hand"][1]-10, 80, 18)
        L(c, "NO GRAIN FOR PAPER MARKS", 150, 960, 64, bg=MARI); hud(c, "1923"); return c
    if k == 1:
        c = bstreet("grey", 640, 8)
        for i in range(7):
            x = 190+i*258; ex = ("angry", "worry", "sad", "det")[i % 4]
            if i == 3:
                f = man(c, x, 860, 240, "hold", ex, COATS[(i*2) % 5], "cap"); hx, hy = f["hand"]; c.line([(hx, hy+40), (hx, hy-190)], 9, TIMBER, False); c.rect(hx-100, hy-306, hx+100, hy-190, PAPER, INK, 6, 4)
            elif i % 2 == 1: man(c, x, 860, 240, "stand", ex, COATS[(i*2) % 5], ("cap", "fedora")[(i//2) % 2])
            else: frau(c, x, 860, 232, "stand", ex, ("rose", "blue", "green")[(i//2) % 3])
        for i in range(6):
            x = 320+i*258; ex = ("worry", "angry", "sad", "det")[i % 4]
            f = frau(c, x, 1000, 290, "hold", ex, ("blue", "green", "rose")[i % 3]) if i % 2 == 0 else man(c, x, 1000, 300, "hold", ex, COATS[(i+1) % 5], ("fedora", "cap")[(i//2) % 2])
            c_basket(c, f["hand"][0]+6, f["hand"][1], .82)
        rain(c, 50); L(c, "HUNGER PROTESTS", 150, 1200, 70, bg=MARI); hud(c, "1923"); return c
    c = bstreet("grey", 640, 4, skip=(1, 2, 3)); c.shopde(420, 720, 1000, 560, "LEBENSMITTEL", .45, goods=None); c.rect(1120, 350, 1340, 720, (40, 34, 32), INK, 6, 4); c.rect(1300, 350, 1420, 720, (96, 70, 50), INK, 6, 4)
    c_basket(c, 760, 840, 1.2)
    rain(c, 40); L(c, "AND LOOTING, ACROSS THE COUNTRY", 870, 1460, 54, bg=MARI); hud(c, "1923"); return c
def c_lend(k):
    if k == 0:
        c = c_hall(); man(c, 1440, 880, 330, "hold", "smile", "banker", None, flip=True, tie=RED); c.rect(1100, 640, 1720, 700, WOOD, INK, 6, 4); c.rect(1120, 700, 1700, 930, shade(WOOD, .9), INK, 6)
        c.rect(1110, 230, 1710, 370, CREAM, INK, 7, 10); c.text(1410, 296, "WAR LOAN", 86); c.cert(1230, 590, .42, "")
        for i, x in enumerate((880, 580, 280)):
            f = man(c, x, 1010, 320, "hold", "smile", COATS[i], ("fedora", "bowler", "cap")[i]) if i != 1 else frau(c, x, 1010, 310, "hold", "smile", "rose")
            for j in range(3): c.coin(f["hand"][0]+34, f["hand"][1]-j*16, 24, "M", GOLD)
        L(c, "THEY LENT THE STATE MONEY FOR THE WAR", 470, 600, 52); return c
    c = C(EV); c.text(960, 440, "?", 280, RED)
    for i, x in enumerate((180, 560, 1360, 1740)):
        f = man(c, x, 1000, 320, "hold", ("worry", "sad")[i % 2], COATS[i], ("fedora", "bowler", "cap", "fedora")[i], flip=x > 960) if i != 1 else frau(c, x, 1000, 310, "hold", "worry", "rose")
        c.cert(f["hand"][0]+(-76 if x > 960 else 76), f["hand"][1]-20, .42, "")
    L(c, "AND THE PEOPLE WHO LENT THE MONEY?", 150, 960, 60); return c
def c_debt(k):
    """The tower of war-loan paper and what is left of it. The last two stills are composed as block D's first still (d_other) is, so the cut between them is invisible."""
    c = C(EV); c.line([(0, 860), (W, 860)], 6, (190, 176, 150), False)
    if k <= 1:
        q = app("fall", 1.3, .25) if k == 1 else 0; n = int(round(lerp(30, 0, q)))
        if k == 1 and q > .5: d_pile(c, 1180, 860, 1.0)
        for i in range(n): y = 860-i*20; off = 8*math.sin(i*1.7); d_sheet(c, 1180+off, y-9, 420, 18, 0, CREAM, DGREEN, False, False); c.ell(1352+off, y-15, 1364+off, y-3, RED, None)
        if k == 1 and 0 < q < 1:
            for i in range(9): a = T.LT*5+i; x = 860+i*80+40*math.sin(a); y = 240+((i*97+T.LT*500) % 560); d_sheet(c, x, y, 230, 130, math.degrees(a) % 360)
        c_lenders(c, ("n", "worry", "n") if k == 0 else ("wow", "wow", "wow")); L(c, "GERMANY'S WAR DEBT AT HOME", 170, 520, 56); c.text(520, 320, "154 BILLION", 110, NAVY); c.text(520, 430, "MARKS", 80, NAVY); return c
    d_pile(c, 1180, 860, 1.0); c_lenders(c); L(c, "154 BILLION MARKS OF WAR DEBT", 150, 960, 64); L(c, "WORTH ABOUT 15.4 PFENNIGS (1913 MONEY)", 470, 1180, 54, bg=MARI); L(c, "THE LENDERS", 500, 390, 52)
    if k == 3:
        cx, cy, r = 1740, 640, 100; c.ell(cx-r, cy-r, cx+r, cy+r, WHITE, INK, 8); a = 55.4*app("pie", .7, .2)
        if a > 1: c.d.pieslice([(cx-r)*S, (cy-r)*S, (cx+r)*S, (cy+r)*S], -90, -90+a, fill=RED, outline=INK, width=8*S)
        c.text(cx, cy+r+40, "ONE MARK", 50, GREYT); c.text(1180, 964, "FIFTEEN HUNDREDTHS OF ONE MARK", 58, NAVY)
    return c
def c_fail(k=0):
    c = room("dusk", win=(160, 150, 480, 450)); s = sidp(c, 640, 1000, 400, "hold", "sad"); bx, by = s["hand"][0]+60, s["hand"][1]-44; c_inset(c, 1040, 230, 1720, 720, bx+50, by-30)
    c.sparbuch(bx, by, .5, word=""); c_openbook(c, 1380, 472, 1.25, struck=.5); hud(c, "1923"); return c

# (narration, [frames], chime?)   The fallback for the second line, if June and July are not confirmed on the scan, is in the comment under it.

# ================= block D =================
"""EP007 block D: narration lines 64 to 76 (the hidden quest: who owed; the borrowers; the Pomeranian story; the rule; Stinnes; the win isn't clean;
creditor to debtor; the November rates; the biggest notes and the union members out of work). Every function here is prefixed d_."""
GRASSC = (150, 188, 118); MAPSEA = (200, 220, 230); TILEC = (176, 96, 76); GOLDC = (236, 190, 70); FADE = (150, 144, 136)

# ---------- props and small helpers ----------
def d_sheet(c, x, y, w, h, ang=0.0, col=CREAM, edge=DGREEN, seal=True, lines=True):
    """One sheet of war-loan paper centred on (x, y), turned by ang degrees."""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); R = lambda px, py: (x+px*ca-py*sa, y+px*sa+py*ca)
    c.poly([R(-w/2, -h/2), R(w/2, -h/2), R(w/2, h/2), R(-w/2, h/2)], col, INK, 5); c.poly([R(-w*.42, -h*.36), R(w*.42, -h*.36), R(w*.42, h*.36), R(-w*.42, h*.36)], None, edge, 3)
    for i in range(2 if lines else 0): c.line([R(-w*.3, -h*.12+i*h*.2), R(w*.12, -h*.12+i*h*.2)], 3, (150, 140, 128), False)
    if seal: sx, sy = R(w*.28, h*.1); c.ell(sx-h*.14, sy-h*.14, sx+h*.14, sy+h*.14, RED, INK, 3)
def d_pile(c, x, y, k=1.0):
    """What is left of the tower of war-loan paper: a low heap of fallen sheets lying on y, centred on x."""
    for i, (dx, dy, a) in enumerate(((-250, -30, 8), (240, -26, -12), (-130, -40, -20), (130, -44, 16), (0, -36, 4), (-190, -92, 24), (180, -96, -28), (-60, -104, -10), (70, -110, 14), (0, -160, -6), (-20, -206, 18))):
        d_sheet(c, x+dx*k, y+dy*k, 230*k, 130*k, a, (250, 240, 214) if i % 3 else (238, 226, 196))
def d_shadow(c, x, y, h=420, mark=True):
    """Somebody not yet named: a dark figure with a question mark."""
    u = h*1.25/3.5; col = (74, 74, 88); c.da.ellipse([(x-h*.42)*S, (y-14)*S, (x+h*.42)*S, (y+22)*S], fill=(40, 30, 20, 46))
    for sx in (-.18, .18): c.line([(x+sx*u, y-1.3*u), (x+sx*1.3*u, y)], u*.14, col, False)
    c.line([(x, y-1.4*u), (x, y-2.25*u)], .92*u, col, False); c.rect(x-.6*u, y-3.5*u, x+.6*u, y-2.5*u, col, None, 0, .3*u)
    for sx in (-1, 1): c.line([(x+sx*.36*u, y-2.15*u), (x+sx*.76*u, y-1.2*u)], u*.12, col, False)
    if mark: c.text(x, y-1.82*u, "?", u*.9, PAPER)
def d_volume(c, x0, y0, x1, y1, lines, col=(126, 150, 170), size=58, tc=INK):
    """A closed book standing upright, its title on the cover."""
    c.rect(x0, y0, x1, y1, col, INK, 9, 10); c.rect(x0, y0, x0+54, y1, shade(col, .78), INK, 7, 6); c.rect(x0+90, y0+40, x1-36, y1-40, None, shade(col, .7), 5, 6); n = len(lines); cx = (x0+54+x1)/2+10; cy = (y0+y1)/2
    for i, t in enumerate(lines): c.text(cx, cy+(i-(n-1)/2)*size*1.3, t, size, tc)
def d_house(c, x, y, w=520, h=230, col=STUCCO, roof=TILEC):
    """A country house on an estate: (x, y) = bottom left."""
    for q in (.2, .78): c.rect(x+w*q, y-h-h*.72, x+w*q+34, y-h-h*.3, BRICK, INK, 5)
    c.poly([(x-22, y-h), (x+w*.12, y-h-h*.6), (x+w*.88, y-h-h*.6), (x+w+22, y-h)], roof, INK, 7); c.rect(x, y-h, x+w, y, col, INK, 7)
    for r in range(2):
        for i in range(5):
            if r == 1 and i == 2: continue
            wx = x+w*(.12+i*.19); wy = y-h+24+r*h*.46; c.rect(wx-20, wy, wx+20, wy+h*.3, (126, 140, 162), INK, 4); c.line([(wx, wy), (wx, wy+h*.3)], 3, INK, False)
    c.rect(x+w*.5-28, y-h*.44, x+w*.5+28, y, (96, 70, 50), INK, 5, 4); c.rect(x+w*.5-48, y-10, x+w*.5+48, y+6, CONC, INK, 4)
def d_land(sky="day", hz=660, ground=GRASSC):
    c = C(ground); bsky(c, hz, sky); c.rect(0, hz, W, H, ground, None); c.line([(0, hz), (W, hz)], 6, INK, False)
    for i in range(12): x = (i*197+60) % W; y = hz+60+(i*83) % (H-hz-110); c.line([(x, y), (x+8, y-24)], 5, shade(ground, .78), False); c.line([(x+14, y), (x+24, y-20)], 5, shade(ground, .78), False)
    return c
def d_fence(c, x0, x1, y, h=70):
    for x in range(int(x0), int(x1)+1, 70): c.line([(x, y), (x, y-h)], 9, TIMBER, False)
    c.line([(x0-10, y-h*.75), (x1+10, y-h*.75)], 7, TIMBER, False); c.line([(x0-10, y-h*.35), (x1+10, y-h*.35)], 7, TIMBER, False)
def d_owner(c, x, y, h=340, pose="stand", ex="n", flip=False): return man(c, x, y, h, pose, ex, "green", "fedora", flip=flip)
def d_banker(c, x, y, h=340, pose="stand", ex="smile", flip=False): return man(c, x, y, h, pose, ex, "banker", "bowler", flip=flip, tie=RED)
def d_statefig(c, x, y, h=360, pose="stand", ex="n", flip=False): return man(c, x, y, h, pose, ex, "broker", "top", flip=flip, tie=RED)
def d_gold(c, x, y, r=34): c.ell(x-r, y-r, x+r, y+r, GOLDC, INK, max(3, r*.14)); c.ell(x-r*.7, y-r*.7, x+r*.7, y+r*.7, None, (190, 140, 40), max(2, r*.08)); c.text(x, y-r*.06, "M", r*1.05)
def d_slip(c, x, y, k=1.0, col=NOTEC): c.rect(x-46*k, y-26*k, x+46*k, y+26*k, col, INK, max(3, 5*k), 4*k); c.text(x, y-3*k, "M", 38*k, NOTED if col == NOTEC else FADE)
def d_stamp(c, x, y, t="PAID", size=90):
    w = c.tw(t, size)+50; c.rect(x-w/2, y-size*.62, x+w/2, y+size*.62, None, RED, 9, 10); c.text(x, y-4, t, size, RED)
def d_mini(c, x, y, k=1.0, col=(196, 178, 160)):
    """A very small works: one shed with a saw-tooth roof and a chimney."""
    c.rect(x-40*k, y-36*k, x+40*k, y, col, INK, max(2, 4*k)); c.poly([(x-40*k, y-36*k), (x-40*k, y-60*k), (x, y-36*k), (x, y-60*k), (x+40*k, y-36*k)], col, INK, max(2, 4*k)); c.rect(x+18*k, y-86*k, x+34*k, y-36*k, BRICK, INK, max(2, 4*k))
def d_mapnote(c, t="SKETCH MAP, NOT TO SCALE"):
    w = c.tw(t, 52)+48; c.rect(20, 980, 20+w, 1056, MAPSEA, None, 0, 10); c.text(44, 1016, t, 52, (60, 88, 104), "lm")

# ================= the other side =================
def d_other(k):
    c = C(EV); q = app("swing", 1.1, .15) if k else 0; sh = 620*q
    c.line([(0, 860), (W, 860)], 6, (190, 176, 150), False); d_pile(c, 1180-sh, 860, 1.0)
    for i, (dx, hh, kind) in enumerate(((0, 300, 0), (190, 290, 1), (380, 300, 2))):
        x = 200+dx-sh*1.5
        if x < -140: continue
        if kind == 1: frau(c, x, 990, hh, "stand", "sad", "rose")
        else: man(c, x, 990, hh, "stand", "sad" if kind == 0 else "worry", ("slate", "", "brown")[kind], ("fedora", "", "cap")[kind])
    if k == 0: L(c, "154 BILLION MARKS OF WAR DEBT", 150, 960, 64); L(c, "WORTH ABOUT 15.4 PFENNIGS (1913 MONEY)", 470, 1180, 54, bg=MARI); L(c, "THE LENDERS", 500, 390, 52)
    else:
        if q > .55: d_shadow(c, lerp(2200, 1400, T.ease((q-.55)/.45)), 990, 420)
        L(c, "NOW READ IT FROM THE OTHER SIDE", 150, 960, 64, bg=MARI)
    return c
def d_state(k):
    if k == 0:
        c = C(EV); c.line([(0, 900), (W, 900)], 6, (190, 176, 150), False); d_shadow(c, 1320, 1030, 600); q = app("iou", .5, .2)
        d_sheet(c, 620, 560, 760*q, 440*q, -5, (250, 240, 214), DGREEN, False, False)
        if q > .9: c.text(620, 500, "OWED:", 76, DGREEN); c.text(620, 620, "154 BILLION MARKS", 76, RED)
        L(c, "SOMEBODY OWED IT", 150, 700, 66); return c
    c = C(PAVE7["day"][0]); bsky(c, 700, "day"); c.rect(0, 700, W, H, PAVE7["day"][0], None); c.line([(0, 700), (W, 700)], 6, INK, False)
    c.bankfront(640, 900, 760, 500, "THE STATE"); d_pile(c, 300, 990, .8); d_statefig(c, 1640, 1010, 330, "self", "smug"); L(c, "THE STATE OWED IT", 150, 520, 72, bg=MARI)
    return c

# ================= who gained =================
def d_gain(k):
    c = C(EV)
    if k == 0:
        y = tbl(c, 440, 1300, 1010, 136); d_volume(c, 600, 300, 1140, y, ["HISTORISCHES", "LEXIKON", "BAYERNS"], (150, 172, 190), 62); sidp(c, 1580, 1000, 330, "point", "n", flip=True)
        L(c, "A BAVARIAN HISTORICAL ENCYCLOPEDIA", 150, 960, 60); return c
    L(c, "WHO GAINED: THE BORROWERS", 120, 960, 70, bg=MARI); caps = ["THE STATE", "THE ENTREPRENEURS", "THE FARMERS"]
    for i in range(1 if k == 1 else 3):
        x = 96+i*586; a = app(("gn", i), .4, .1 if i < 2 else 1.0)
        if a <= 0: continue
        panel(c, x, 230, x+540, 930, caps[i], WHITE, 54); cx = x+270
        if i == 0: c.bankfront(x+120, 520, 300, 190, " "); d_statefig(c, cx, 846, 190, "stand", "smug")
        if i == 1: c.factory(cx, 520, 1.25); d_entre(c, cx, 846, 215, "stand", "smile")
        if i == 2:
            c.rect(x+50, 430, x+490, 520, (176, 200, 120), INK, 6, 8)
            for j in range(1, 4): c.line([(x+62, 430+j*22), (x+478, 430+j*22)], 4, (136, 164, 96), False)
            for sx_ in (140, 270, 400): c.sheaf(x+sx_, 512, .9)
            f = man(c, cx, 846, 215, "stand", "smile", "brown", None); c.strawhat(f)
    return c
def d_loan(k):
    c = d_hall(); xa, xb = 470, 1450; ty = tbl(c, 700, 1220, 1000, 190)
    if k == 0:
        q = app("lend", 1.1, .2); b = man(c, xa, 1000, 380, "hold", "smile", "brown", "fedora"); l = d_lender(c, xb, 1000, 380, "hold", "n", True)
        for i in range(5):
            qi = T.ease((q*5-i)/1.0) if q < 1 else 1; x0 = l["hand"][0]-60; x1 = 792+i*84; d_gold(c, lerp(x0, x1, qi), lerp(l["hand"][1], ty-44, qi)-math.sin(qi*math.pi)*150, 40)
        L(c, "A LOAN IN GOLD-BACKED MARKS", 190, 1000, 64); hud(c, "BEFORE THE WAR"); return c
    b = man(c, xa, 1000, 380, "hold" if k == 1 else "cheer", "smug" if k == 1 else "joy", "brown", "fedora"); l = d_lender(c, xb, 1000, 380, "stand" if k == 1 else "shrug", "worry" if k == 1 else "sad", True)
    q = app("back", 1.1, .2) if k == 1 else 1
    for i in range(5):
        qi = T.ease((q*5-i)/1.0) if q < 1 else 1; x0 = b["hand"][0]+70; x1 = (826+i*134) if i < 3 else (893+(i-3)*134); y1 = ty-38 if i < 3 else ty-112
        d_slip(c, lerp(x0, x1, qi), lerp(b["hand"][1], y1, qi)-math.sin(qi*math.pi)*150, 1.4)
    if k == 1: L(c, "PAID BACK IN PAPER MARKS", 190, 1000, 64)
    else: L(c, "THE SAME NUMBER OF MARKS. WORTHLESS.", 190, 1040, 62, bg=MARI)
    hud(c, "1923"); return c

# ================= one story, as it's told =================
def d_pom(k):
    if k == 0:
        c = C(MAPSEA); P = c.germap(12.0, 51.2, 110, cx=1130); x, y = P(*GERPLACES["POMERANIA"])
        for i in range(3): rr = 24+34*((T.TT*.8+i/3) % 1); c.ell(x-rr, y-rr, x+rr, y+rr, None, RED, 4)
        r = 15*app("dotp", .25); c.ell(x-r, y-r, x+r, y+r, RED, INK, 5); c.label(x+40, y-84, "POMERANIA", 56)
        c.label(350, 520, "ONE STORY,\nAS IT'S TOLD", 68, bg=MARI); hud(c, "EARLY 1922"); d_mapnote(c); return c
    if k < 3:
        c = d_land("day", 640); d_house(c, 90, 720, 580, 300); d_house(c, 1200, 720, 620, 320, (226, 206, 190), (120, 130, 150)); d_fence(c, 740, 810, 790); d_fence(c, 990, 1130, 790)
        d_owner(c, 900, 1030, 270, "point", "smile" if k == 1 else "det")
        if k == 1: L(c, "HIS ESTATE", 800, 380, 54); L(c, "THE ESTATE NEXT DOOR", 800, 1510, 54)
        else:
            q = app("sold", .5, .2); c.line([(1510, 800), (1510, 930)], 9, TIMBER, False); c.rect(1510-290*q, 830-70*q, 1510+290*q, 830+70*q, CREAM, INK, 7, 10)
            if q > .9: c.text(1510, 826, "PRICE: 4 MILLION MARKS", 56)
            L(c, "HE BUYS THE ESTATE NEXT DOOR", 119, 1390, 52, bg=MARI)
        d_told(c, "EARLY 1922"); return c
    c = d_hall(); b = d_banker(c, 1400, 960, 350, "hold", "smile", flip=True); c.desk(1060, 1000, 620, 200); o = d_owner(c, 520, 1000, 370, "hold", "smile")
    q = app("ln", .9, .25); n = int(6*q+.5); c.marks(lerp(1180, o["hand"][0]+70, q), lerp(800, o["hand"][1]+44, q)-math.sin(q*math.pi)*90, max(1, n), .9)
    L(c, "WITH A LOAN FROM A FRIENDLY BANKER", 212, 1000, 58); d_told(c, "EARLY 1922"); return c
def d_pot(k):
    if k == 0:
        c = C((126, 96, 70)); bsky(c, 560, "day"); c.potfield(560); c.line([(0, 560), (W, 560)], 6, INK, False); d_owner(c, 330, 1010, 330, "chin", "n")
        L(c, "ONE POTATO FIELD", 300, 1100, 64); d_told(c, "AUTUMN 1922"); return c
    if k == 1:
        c = d_land("day", 600, (170, 150, 104)); q = app("sell", 1.0, .3)
        for i in range(8):
            sold = i >= 5; x = 240+i*170+(200*q if sold else 0); c.sack(x, 930, 1.05, (206, 178, 128)); c.potatoes(x, 760, .5, 3)
        c.line([(1090+200*q, 590), (1090+200*q, 560), (1630+200*q, 560), (1630+200*q, 590)], 7, RED, False); c.text(1360+200*q, 506, "SOLD", 72, RED)
        L(c, "LESS THAN HALF THE POTATOES FROM ONE FIELD", 330, 960, 56, bg=MARI); d_told(c, "AUTUMN 1922"); return c
    c = d_hall(); c.rect(700, 300, 1220, 720, CREAM, INK, 8, 10); c.text(960, 384, "LOAN", 84); c.line([(760, 446), (1160, 446)], 5, INK, False)
    for i in range(3): squig(c, 780, 1140-(i % 2)*110, 500+i*44, (150, 140, 128), 5, 5)
    if T.LT > .5 or not life._new(("paidst",)): d_stamp(c, 960, 640, "PAID", 110)
    d_owner(c, 380, 1000, 370, "cheer", "joy"); d_banker(c, 1500, 1000, 350, "shrug", "n", flip=True); d_told(c, "AUTUMN 1922"); return c

# ================= the rule, and Stinnes =================
def d_rule(k):
    if k == 0:
        c = room("dusk", win=(1460, 140, 1780, 460)); y = tbl(c, 380, 1380, 1010, 200); c.poly([(560, y-150), (840, y-124), (1120, y-150), (1120, y-14), (840, y+4), (560, y-14)], CREAM, INK, 7); c.line([(840, y-124), (840, y+4)], 6, INK, False)
        for i in range(4): squig(c, 600, 800, y-112+i*26, (150, 140, 128), 4, 4)
        for i in range(int(1+3*T.LP)): squig(c, 880, 1080-(i % 2)*40, y-112+i*26, INK, 4, 4)
        f = man(c, 1250, 1010, 370, "write", "det", "slate", None, flip=True, tie=NAVY); c.glasses(f); c.line([f["hand"], (f["hand"][0]+50, f["hand"][1]-80)], 6, INK, False)
        L(c, "ONE ECONOMIST WROTE", 220, 760, 64); return c
    if k == 1:
        c = C(EV); c.rect(210, 250, 1710, 820, WHITE, INK, 8, 16)
        for i, t in enumerate(("\"IT BECAME ONE OF THE RULES", "OF GOOD MANAGEMENT TO CONTRACT", "AS MANY DEBTS AS POSSIBLE\"")):
            if T.LP*4 > i or not life._new(("rl", i)): c.text(960, 380+i*150, t, 84, INK)
        L(c, "IN THOSE YEARS", 150, 960, 72, bg=MARI); c.text(960, 900, "BRESCIANI-TURRONI, THE ECONOMICS OF INFLATION", 52, (90, 82, 72)); return c
    c = C(EV); c.line([(0, 900), (W, 900)], 6, (190, 176, 150), False); c.rect(520, 290, 1800, 830, WHITE, INK, 7, 20); d_entre(c, 270, 1010, 330, "point", "n")
    n = int(1+3*app("deb", .9, .15)); m = int(4*app("rep", .9, 1.2)+.01)
    for i in range(n):
        x = 700+(i % 2)*250; y = 470+(i//2)*200; c.rect(x-108, y-70, x+108, y+70, CREAM, INK, 6, 6); c.text(x, y-20, "LOAN", 50); squig(c, x-70, x+50, y+30, (150, 140, 128), 4, 4)
    arrow(c, 1120, 570, 1300, 570, RED, 14, 40); c.text(1210, 500, "LATER", 52, RED)
    for i in range(m): d_slip(c, 1470+(i % 2)*180, 480+(i//2)*190, 1.3, (232, 226, 214))
    L(c, "DEBTS, REPAID LATER WITH DEPRECIATED CURRENCY", 180, 1160, 50); hud(c, "IN THOSE YEARS"); return c
def d_stinnes(k):
    if k == 0:
        c = C(PAVE7["day"][0]); bsky(c, 720, "day"); c.rect(0, 720, W, H, PAVE7["day"][0], None); c.line([(0, 720), (W, 720)], 6, INK, False); c.bankfront(640, 930, 1040, 560, "DEUTSCHES HISTORISCHES MUSEUM")
        sidp(c, 320, 1010, 260, "chin", "n"); L(c, "THE GERMAN HISTORICAL MUSEUM", 170, 1160, 60); return c
    if k == 1:
        c = C(EV); c.line([(0, 900), (W, 900)], 6, (190, 176, 150), False); c.factory(1390, 900, 2.4)
        d_stin(c, 520, 1010, 360, "stand", "n"); L(c, "HUGO STINNES, INDUSTRIALIST", 250, 520, 54); L(c, "THE MUSEUM COUNTS HIM AMONG\nTHE INFLATION'S MAIN PROFITEERS", 250, 1400, 46, bg=MARI); return c
    c = C(EV); n = count(0, 1535, 1.5, .1, "sn") if k == 2 else 1535; shown = 84 if k == 3 else int(84*n/1535)
    for i in range(shown): d_mini(c, 470+(i % 14)*100, 500+(i//14)*82, .9, (196, 178, 160) if (i*7) % 3 else (206, 190, 150))
    d_stin(c, 200, 1000, 300, "point" if k == 2 else "stand", "n"); c.text(1120, 330, num(n)+" COMPANIES", 100, RED)
    if k == 3: L(c, "MORE THAN 1,500 COMPANIES", 160, 1120, 64, bg=MARI)
    c.text(1120, 968, "HIS GROUP, BY THE MUSEUM'S COUNT. NOT ALL DRAWN.", 50, (90, 82, 72)); return c

# ================= the win isn't clean =================
def d_cup(c, x, y, k=1.0, crack=1.0):
    """A winner's cup standing on y; crack 0..1 runs a split down the bowl."""
    c.rect(x-90*k, y-36*k, x+90*k, y, (150, 108, 74), INK, 6*k, 6*k); c.rect(x-22*k, y-130*k, x+22*k, y-36*k, GOLDC, INK, 6*k)
    for sx in (-1, 1): c.d.arc([(x+sx*150*k-70*k)*S, (y-330*k)*S, (x+sx*150*k+70*k)*S, (y-190*k)*S], 0, 360, fill=INK, width=int(12*k*S))
    c.poly([(x-150*k, y-360*k), (x+150*k, y-360*k), (x+120*k, y-210*k), (x+40*k, y-124*k), (x-40*k, y-124*k), (x-120*k, y-210*k)], GOLDC, INK, 7*k)
    if crack > 0:
        pts = [(x+30*k, y-360*k), (x-6*k, y-310*k), (x+34*k, y-270*k), (x-4*k, y-226*k), (x+24*k, y-180*k), (x+4*k, y-130*k)]; m = max(2, int(len(pts)*crack+.5)); c.line(pts[:m], 9*k, INK, False)
def d_clean(k):
    if k == 0:
        c = C(EV); c.line([(0, 1000), (W, 1000)], 6, (190, 176, 150), False); c.rect(820, 800, 1100, 1000, CONC, INK, 7, 6); d_cup(c, 960, 800, 1.3, app("crk", .8, .5))
        man(c, 400, 1000, 340, "cheer" if T.LT < .6 and life._new(("chr",)) else "chin", "joy" if T.LT < .6 and life._new(("chr2",)) else "worry", "brown", "fedora"); d_lender(c, 1520, 1000, 340, "stand", "worry", True)
        L(c, "EVEN HERE, THE WIN ISN'T CLEAN", 150, 960, 66, bg=MARI); return c
    if k == 1:
        c = C(EV); q = app("law", .4, .1); c.rect(600, 230, 1320, 950, CREAM, INK, 8, 10); c.text(960, 330, "LAW OF", 70); c.text(960, 430, "16 JULY 1925", 84, RED); c.line([(680, 500), (1240, 500)], 5, INK, False)
        for i in range(6): squig(c, 690, 1230-(i % 3)*60, 570+i*56, (150, 140, 128), 5, 5)
        c.ell(1150, 800, 1270, 920, RED, INK, 6); sidp(c, 300, 1000, 330, "point", "n"); return c
    if k == 2:
        c = C(EV); q = app("qtr", .9, .3); c.rect(290, 190, 1110, 740, WHITE, INK, 7, 20); c.text(700, 256, "AN OLD MORTGAGE", 62)
        for i in range(4):
            x = 340+i*180; on = i == 0; c.rect(x, 320, x+170, 690, (TEAL if q > .5 else WHITE) if on else WHITE, INK, 7, 8)
            if not on: c.line([(x+20, 340), (x+150, 670)], 6, (214, 204, 188), False); c.line([(x+150, 340), (x+20, 670)], 6, (214, 204, 188), False)
        if q > .5: c.text(425, 505, "25%", 76, PAPER)
        man(c, 1560, 1000, 360, "shrug", "bored", "brown", "fedora", flip=True); L(c, "THE 1925 LAW: A QUARTER OF ITS VALUE", 830, 700, 56, bg=MARI)
        c.text(700, 950, "PAYABLE FROM 1 JANUARY 1932", 50, (90, 82, 72)); return c
    if k == 3:
        c = bstreet("day", 640, 2, skip=(1, 2)); c.tenement(360, 760, 620, 620, TENC[1], 5); c.rect(610, 600, 730, 760, (96, 70, 50), INK, 6, 6)
        f = d_landlord(c, 1340, 1000, 380, "hold", "n"); c.keyp(f["hand"][0]+90, f["hand"][1]+20, .8); L(c, "CITY LANDLORDS", 170, 1340, 64); hud(c, "1923"); return c
    if k == 4:
        c = C(EV); c.line([(0, 1000), (W, 1000)], 6, (190, 176, 150), False); c.rect(214, 180, 826, 900, WHITE, INK, 7, 20); c.calpage(520, 540, 1.7, "JULY", "1914"); d_landlord(c, 1400, 1000, 380, "chin", "worry", True)
        L(c, "THE LEGAL RENT'S BASE:\nTHE RENT OF JULY 1914", 280, 1340, 54, bg=MARI); return c
    c = room("day", win=(110, 170, 390, 470)); f = d_landlord(c, 1280, 1000, 400, "hold", "sad", True); t = frau(c, 640, 1000, 350, "hold", "n", "blue")
    q = app("rent", .9, .3); hx = lerp(t["hand"][0]+30, f["hand"][0]-22, q); hy = lerp(t["hand"][1], f["hand"][1]-2, q)-math.sin(q*math.pi)*100; c.ell(hx-15, hy-15, hx+15, hy+15, (190, 150, 110), INK, 4)
    L(c, "WHAT THEY COLLECT: NEXT TO NOTHING", 190, 1160, 56, bg=MARI); hud(c, "1923"); return c

# ================= add it up =================
def d_sum(k):
    if k == 0:
        c = C(EV); y = tbl(c, 560, 1500, 1010, 136); d_volume(c, 740, 290, 1330, y, ["EXCHANGE, PRICES,", "AND PRODUCTION", "IN HYPER-INFLATION:", "GERMANY, 1920-1923"], (222, 204, 168), 50); sidp(c, 300, 1000, 330, "chin", "n")
        L(c, "ADD IT UP, AS ONE STUDY DID", 150, 960, 62); return c
    c = C(EV); c.line([(0, 900), (W, 900)], 6, (190, 176, 150), False); q = (app("mv", 1.6, .2) if k == 2 else (0 if k == 1 else 1))
    frau(c, 150, 1000, 290, "stand", "sad", "rose", grey=True); man(c, 330, 1000, 300, "stand", "worry", "slate", "fedora"); frau(c, 510, 1000, 280, "stand", "sad", "blue")
    d_statefig(c, 1410, 1000, 290, "stand", "smug", flip=True); d_entre(c, 1590, 1000, 290, "stand", "smile", True); f = man(c, 1770, 1000, 280, "stand", "smile", "brown", None, flip=True); c.strawhat(f)
    c.marks(690, 1010, int(lerp(9, 1, q)+.5), 1.0); c.marks(1210, 1010, int(lerp(1, 9, q)+.5), 1.0)
    if k < 3:
        for i in range(6):
            p = (T.TT*.45+i/6) % 1; x = lerp(690, 1210, p); y = 790-math.sin(p*math.pi)*190; d_slip(c, x, y, .8)
    arrow(c, 760, 440, 1160, 440, RED, 14, 40); c.text(330, 440, "CREDITORS", 60); c.text(1590, 440, "DEBTORS", 60)
    if k < 3: L(c, "ONE STUDY: \"TRANSFERRED IMMENSE SUMS FROM CREDITOR TO DEBTOR\"", 190, 960, 46, bg=MARI); return c
    x = lerp(1000, 870, app("join", .8, .1)); s = sidp(c, x, 1000, 320, "hold", "wow"); c.sparbuch(s["hand"][0]+56, s["hand"][1]-20, .56); chip(c, s["head"][0], s["head"][1]-70, "CREDITOR", RED, 56)
    L(c, "AND YOU, WITH YOUR SAVINGS BOOK", 190, 960, 58, bg=MARI); return c

# ================= November =================
def d_board(c, date, val, col=(252, 236, 150)):
    c.rect(588, 268, 1832, 812, WOOD, INK, 7, 8); c.rect(604, 284, 1816, 796, (56, 70, 64), INK, 5)
    c.text(1210, 356, "OFFICIAL RATE, BERLIN", 60, (226, 236, 224)); c.line([(660, 410), (1760, 410)], 4, (120, 136, 128), False); c.text(1210, 490, "1 DOLLAR =", 70, PAPER); c.text(1210, 620, val, 104, col); c.text(1210, 730, "MARKS", 58, PAPER)
def d_nov(k):
    if k == 0:
        c = bstreet("grey", 640, 3, skip=(2, 3)); c.bankfront(700, 720, 700, 500, "BANK"); c.line([(1665, 600), (1665, 960)], 12, (70, 64, 60), False); c.calpage(1665, 440, 1.25, "1923", "NOV")
        sidp(c, 360, 1010, 300, "chin", "worry"); rain(c, 60); hud(c, "NOVEMBER 1923"); return c
    c = C(EV); day = "13" if k == 1 else "15"; c.calpage(300, 580, 1.45, "NOV", day, "1923")
    if k == 1: d_board(c, day, "840,000,000,000"); L(c, "840 BILLION MARKS", 900, 1210, 76, bg=MARI); hud(c, "13 NOVEMBER 1923")
    else:
        q = app("spin15", 1.3, .15) if k == 2 else 1; v = 840e9*(2.52e12/840e9)**q; d_board(c, day, num(v) if q < 1 else "2,520,000,000,000", RED if q < 1 else (252, 236, 150))
        if k == 3: L(c, "2.52 TRILLION MARKS", 900, 1210, 76, bg=MARI)
        hud(c, "15 NOVEMBER 1923")
    return c
def d_big(k):
    if k < 2:
        c = C(EV); z = int(lerp(2, 14, app("zz", 1.5, .15))+.5) if k == 0 else 14; c.zeronote(960, 520, 1720, z, 0, h=470, size=150)
        for sx in (-1, 1):
            for r in (56, 38, 20): c.ell(960+sx*740-r, 372-r, 960+sx*740+r, 372+r, None, NOTED, 5)
            squig(c, 960+sx*560-170, 960+sx*560+170, 676, NOTED, 5, 10)
        squig(c, 400, 1520, 372, NOTED, 5, 8); c.text(960, 672, "MARK", 80, NOTED)
        L(c, "THE BIGGEST BANKNOTES OF THIS INFLATION", 170, 960, 60)
        if k == 1: L(c, "100 TRILLION MARKS", 850, 960, 84, bg=MARI); c.text(960, 970, "A 1 AND FOURTEEN NOUGHTS", 52, (90, 82, 72))
        return c
    c = C(EV); c.line([(0, 900), (W, 900)], 6, (190, 176, 150), False); c.factory(320, 900, 2.3); cols = ("blue", "brown", "slate", "green"); q = app("out", .9, .3) if k == 2 else 1
    for i in range(3): man(c, 740+i*190, 1010, 300, "stand", "n", cols[i], "cap")
    x = lerp(1310, 1440, q); f = man(c, x, 1010, 300, "stand" if q < 1 else "drop", "worry" if q < 1 else "sad", cols[3], "cap", flip=q >= 1)
    if k == 2: L(c, "TRADE UNION MEMBERS", 250, 1160, 58)
    else: L(c, "NEARLY 1 IN 4 OUT OF WORK", 250, 1180, 64, bg=MARI); L(c, "23.4% OF TRADE UNION MEMBERS", 380, 1180, 50); c.label(1700, 700, "NO WORK", 54, c=RED)
    hud(c, "NOVEMBER 1923"); return c

# ================= block E =================
# Block E of EP007: narration lines idx 77 to 91 (November 1923 to the epilogue). Scene functions are prefixed e_.
MAPSEA = (200, 220, 230); TRAMW = (204, 178, 132); NEWM = (206, 222, 196)

# ---------- small helpers ----------
def e_mapnote(c, t="SKETCH MAP, NOT TO SCALE"):
    w = c.tw(t, 50)+44; c.rect(20, 996, 20+w, 1070, MAPSEA, None, 0, 10); c.text(42, 1034, t, 50, (44, 72, 88), "lm")
def e_pen(c, f): c.line([f["hand"], (f["hand"][0]+60+5*math.sin(T.TT*9), f["hand"][1]-84)], 6, INK, False)
def e_eighth(c, x0, y0, x1, y1, q=1.0, rest=None, n=8):
    """A bar cut into eight parts; the first part fills as q goes 0..1. rest = a colour hatched over the other seven."""
    w = (x1-x0)/n; c.rect(x0, y0, x1, y1, WHITE, INK, 7, 8)
    if q > 0: c.rect(x0, y0, x0+w*min(1, q), y1, TEAL, INK, 7, 8)
    if rest:
        c.rect(x0+w, y0, x1, y1, (246, 214, 206), INK, 7, 8); i = 0; xx = x0+w+30
        while xx < x1-10: c.line([(xx, y1-10), (min(xx+(y1-y0)*.5, x1-8), y0+10)], 5, rest, False); xx += 44
    for i in range(1, n): c.line([(x0+w*i, y0), (x0+w*i, y1)], 6, INK, False)
def e_sheet(c, x, y, w=420, h=540, title="LAW", sub=None, lines=5, col=WHITE):
    """A printed sheet centred on (x, y): a heading, ruled lines."""
    c.rect(x-w/2, y-h/2, x+w/2, y+h/2, col, INK, 7, 6); c.text(x, y-h/2+70, title, 62)
    if sub: c.text(x, y-h/2+140, sub, 50, (110, 100, 88))
    c.line([(x-w/2+40, y-h/2+(190 if sub else 120)), (x+w/2-40, y-h/2+(190 if sub else 120))], 5, INK, False)
    for i in range(lines): yy = y-h/2+(240 if sub else 170)+i*52; c.line([(x-w/2+50, yy), (x+w/2-50-(i % 3)*40, yy)], 4, (170, 160, 140), False)
def e_stamp(c, x, y, t="PAID", size=96, q=1.0):
    """A red rubber stamp, slightly askew; q 0..1 brings it down."""
    if q <= 0: return
    k = 1+1.2*(1-q); w = (c.tw(t, size)+60)*k; h = size*1.3*k
    c.line([(x-w/2, y-h/2+14), (x+w/2, y-h/2-14), (x+w/2, y+h/2-14), (x-w/2, y+h/2+14), (x-w/2, y-h/2+14)], 10*k, RED, False); c.text(x, y-6, t, size*k, RED)
def e_head(c, x, y, w=62, ex="n"):
    """A small face in a vehicle window."""
    c.rect(x-w/2, y-w/2, x+w/2, y+w/2, PAPER, INK, 5, 12)
    for e in (-.2, .2): c.line([(x+e*w, y-w*.14), (x+e*w, y+w*.06)], 5, INK, False)

# ================= the dollar on the wires =================
def e_koll(k=0):
    c = room("dusk", win=(1480, 150, 1800, 480)); f = frau(c, 620, 1010, 380, "write", "n", "slate", hat=None, hc=(92, 82, 78)); y = deskf(c, 420, 1220, 1010, 190)
    book(c, 960, y-34, 1.5); e_pen(c, f); c.candle(1150, y, 1.0, T.TT); q = app("kth", .5, .5)
    if q > 0:
        for (dx, dy, r) in ((150, -70, 14), (230, -150, 22)): c.ell(f["head"][0]+dx-r, f["head"][1]+dy-r, f["head"][0]+dx+r, f["head"][1]+dy+r, WHITE, INK, 5)
        c.rect(900, 150, 1400, 500, WHITE, INK, 7, 60); c.tram(1150, 440, .6*lerp(.3, 1, q))
    L(c, "KÄTHE KOLLWITZ, ARTIST", 250, 480, 56); hud(c, "NOVEMBER 1923"); return c
def e_tram(k=0):
    c = bstreet("grey", 640, 6); c.line([(0, 452), (W, 452)], 5, INK, False)
    for yy in (930, 948): c.line([(0, yy), (W, yy)], 5, (120, 116, 112), False)
    q = app("etr", 2.2, 0); x = lerp(-460, 860, q); c.tram(x, 932, 1.15, wire=452)
    e_head(c, x-250*1.15+2*115, 932-176*1.15, 64); e_head(c, x-250*1.15+3*115, 932-162*1.15, 48)
    L(c, "A STORY FROM THE TRAM", 150, 1180, 58); hud(c, "NOVEMBER 1923"); return c
def e_tramin():
    """Inside a tram, looking out of the long side window: telegraph poles pass and the wires between them dip and climb."""
    c = C(TRAMW); x0, y0, x1, y1 = 140, 170, 1780, 650; c.rect(x0, y0, x1, y1, (208, 216, 218), None); c.rect(x0, y1-70, x1, y1, (168, 170, 176), None)
    P = 560; off = (T.TT*300) % P
    for w in range(3):
        pts = []
        for i in range(83):
            x = x0+(x1-x0)*i/82; u = ((x+off) % P)/P; pts.append((x, y0+70+w*46+150*4*u*(1-u)))
        c.line(pts, 5, INK, False)
    n = 0
    while n*P-off < x1:
        px = n*P-off; n += 1
        if px > x0+12 and px < x1-12: c.line([(px, y0+40), (px, y1)], 14, TIMBER, False); c.line([(max(x0+4, px-46), y0+70), (min(x1-4, px+46), y0+70)], 9, TIMBER, False)
    c.rect(x0, y0, x1, y1, None, INK, 10)
    for q in (1/3, 2/3): xx = x0+(x1-x0)*q; c.rect(xx-14, y0, xx+14, y1, TRAMW, INK, 6)
    c.rect(x0-24, y1, x1+24, y1+26, WOOD, INK, 6); c.line([(0, 100), (W, 100)], 8, BRASS, False)
    for i in range(6): sx = 240+i*290; sw = 8*math.sin(T.TT*2+i); c.line([(sx, 100), (sx+sw, 150)], 6, INK, False); c.ell(sx+sw-20, 150, sx+sw+20, 190, None, INK, 6)
    c.rect(0, 740, W, 800, WOOD, INK, 6); c.rect(0, 800, W, 880, shade(WOOD, .86), INK, 6)
    for xx in range(100, W, 200): c.line([(xx, 806), (xx, 874)], 4, shade(WOOD, .7), False)
    c.rect(0, 880, W, H, (140, 112, 90), None); c.line([(0, 880), (W, 880)], 6, INK, False); return c
def e_wires(k):
    c = e_tramin(); f = kid(c, 580, 792, 230, "point", "wow", "green", flip=True); frau(c, 940, 1030, 340, "stand", "n", "blue", flip=True)   # the child stands on the seat to see out
    if k == 0: L(c, "THE TELEGRAPH WIRES", 905, 1420, 56)
    else: say(c, f, 410, 330, '"MOTHER, IS THAT\nTHE DOLLAR?"', 56, True)
    return c

# ================= 8 and 9 November (sensitive: a date, a place, the outcome; nobody is drawn) =================
def e_munich(k):
    if k == 0:
        c = C(EV)
        for i, d in enumerate(("8", "9")):
            if app(("cp", i), .3, i*.4) > 0: c.calpage(700+i*520, 580, 1.55, "NOV", d, "1923")
        L(c, "THE SAME MONTH", 150, 960, 64); return c
    c = C(MAPSEA); P = c.germap(11.6, 51.3, 96, cx=1200); e_mapnote(c); x, y = P(*GERPLACES["MUNICH"])
    for i in range(3): rr = 22+34*((T.TT*.8+i/3) % 1); c.ell(x-rr, y-rr, x+rr, y+rr, None, RED, 4)
    c.ell(x-15, y-15, x+15, y+15, RED, INK, 5); c.label(x+190, y-10, "MUNICH", 54); hud(c, "8 AND 9 NOVEMBER 1923")
    if k == 2: L(c, "AN ATTEMPT TO SEIZE POWER\nIN BAVARIA: IT FAILS", 540, 470, 50, bg=MARI)
    return c
def e_zweig(k):
    c = room("day", win=(1480, 150, 1800, 480)); e_shelves(c, 130, 300, 640, 800); f = man(c, 900, 1000, 400, "hold", "det", "brown", None, tie=NAVY); book(c, f["hand"][0]+56, f["hand"][1]-6, 1.3)
    L(c, "STEFAN ZWEIG, WRITER", 180, 540, 56)
    if k == 1:
        q = app("zth", .4, .1)
        if q > 0:
            for (dx, dy, r) in ((130, -30, 14), (190, -100, 22)): c.ell(f["head"][0]+dx-r, f["head"][1]+dy-r, f["head"][0]+dx+r, f["head"][1]+dy+r, WHITE, INK, 5)
            c.rect(1040, 130, 1440, 440, WHITE, INK, 7, 60)
            for i, n in enumerate((4, 7, 11)): c.marks(1130+i*108, 410, int(n*q+.5), .62)
    return c
def e_vote(k):
    c = C(EV)
    if k == 0:
        c.calpage(560, 560, 1.5, "YEAR", "1923"); q = app("y28", .4, .5); arrow(c, 800, 560, 800+300*max(.1, q), 560, INK, 16, 44)
        if q > .9: c.calpage(1360, 560, 1.5, "YEAR", "1928")
        L(c, "FIVE YEARS LATER", 150, 960, 64); return c
    n = 2.6*app("pct", 1.0, .2)
    for i in range(100):
        x = 240+(i % 10)*70; y = 200+(i//10)*70; c.rect(x, y, x+60, y+60, WHITE, INK, 4, 6); f = max(0, min(1, n-i))
        if f > 0: c.rect(x, y, x+60*f, y+60, (70, 76, 100), INK, 4, 6)
    c.text(585, 950, "ONE SQUARE = ONE VOTE IN A HUNDRED", 50, (84, 76, 66))
    L(c, "REICHSTAG ELECTION, 1928", 300, 1400, 56); c.text(1400, 560, "2.6%", 250, NAVY); c.text(1400, 740, "OF THE VOTE", 70); return c
def e_museum(k):
    c = C(EV); c.rect(360, 190, 1560, 900, WHITE, INK, 8, 12); c.text(960, 290, "UNITED STATES", 70); c.text(960, 380, "HOLOCAUST MEMORIAL MUSEUM", 70); c.line([(440, 450), (1480, 450)], 6, INK, False)
    if k == 0:
        for i in range(4): squig(c, 520, 1400-(i % 2)*160, 540+i*84, (170, 160, 140), 6, 7)
    else:
        for i, (t, col) in enumerate((("WHAT MOST CONTRIBUTED:", (110, 100, 88)), ("GERMANY'S ECONOMIC COLLAPSE", INK), ("IN THE GREAT DEPRESSION", RED))):
            if T.LP*4 > i or not life._new(("mus", i)): c.text(960, 560+i*110, t, 64 if i else 56, col)
    return c
def e_two(k):
    c = C(EV)
    for i in range(2):
        x = 140+i*880; cx = x+380
        if i > k: c.rect(x, 250, x+760, 900, None, (204, 194, 176), 7, 20); c.text(cx, 320, "THE GREAT DEPRESSION", 64, (176, 166, 150)); c.text(cx, 600, "?", 260, (204, 194, 176)); continue
        a = app(("two", i), .35, .05)
        if a <= 0: continue
        panel(c, x, 250, x+760, 900, ["PRICES RISING", "PRICES FALLING"][i], WHITE, 64); c.text(cx, 320, ["1923", "THE GREAT DEPRESSION"][i], 64, (110, 100, 88))
        bob = 16*math.sin(T.TT*4+i); c.pricetag(cx-130, 590, 1.5, ""); squig(c, cx-190, cx-10, 586, INK, 7)
        if i == 0: arrow(c, cx+190, 740, cx+190, 440-bob, RED, 26, 64)
        else: arrow(c, cx+190, 440, cx+190, 740+bob, (60, 110, 170), 26, 64)
    if k == 1: L(c, "A DIFFERENT CRISIS", 130, 960, 70, bg=MARI)
    return c

# ================= 15 November: the press is closed, a new money starts =================
def e_two15(k=0):
    c = C(EV); c.calpage(400, 600, 1.8, "NOV", "15", "1923"); L(c, "TWO THINGS HAPPEN", 150, 1260, 66)
    for i, t in enumerate(("THE PRINTING PRESS", "A NEW MONEY")):
        q = app(("n12", i), .3, .3+i*.5)
        if q > 0:
            x = 1020+i*480; c.ell(x-160*q, 540-160*q, x+160*q, 540+160*q, MARI if i == 0 else TEAL, INK, 8); c.text(x, 532, str(i+1), 210*q, INK if i == 0 else PAPER)
            if q > .9: c.text(x, 790, t, 56)
    return c
def e_iou(k=0):
    c = bankhall(); b = man(c, 1420, 930, 360, "stand", "det", "banker", None, tie=RED, flip=True); e_desk(c, 1100, 1000, 640, 200)
    g = d_statefig(c, 600, 1000, 380, "hold", "worry"); cx, cy = g["hand"][0]+150, g["hand"][1]-20; c.rect(cx-150, cy-100, cx+150, cy+100, CREAM, INK, 6, 4); c.rect(cx-134, cy-84, cx+134, cy+84, None, DGREEN, 4, 4); c.text(cx-24, cy-12, "IOU", 110)
    if T.LT > .8 or not life._new(("ioux",)): c.redx(cx+100, cy+52, 32, 14)
    chip(c, g["head"][0], g["head"][1]-190, "THE GOVERNMENT", NAVY, 54); chip(c, b["head"][0], b["head"][1]-80, "THE CENTRAL BANK", (88, 84, 96), 54)
    L(c, "NO MORE CASH FOR ITS IOUS", 150, 1180, 58, bg=MARI); tag(c, "15 NOVEMBER 1923", 170, 36); return c
def e_closed(k=0):
    c = C((176, 180, 190)); c.rect(0, 860, W, H, (132, 124, 120), None); c.line([(0, 860), (W, 860)], 6, INK, False)
    for xx in range(0, W, 240): c.line([(xx, 0), (xx, 860)], 4, (160, 164, 176), False)
    q = app("pstop", 1.3, 0); c.press(860, 920, 1.7, (q-q*q/2)*5, 3 if q < 1 else 0)
    if q >= 1:
        c.line([(600, 330), (1130, 800)], 16, (70, 64, 60), False); c.line([(1130, 330), (600, 800)], 16, (70, 64, 60), False)
        s = max(.1, app("csign", .25, 0)); c.rect(865-400*s, 520-104*s, 865+400*s, 520+104*s, CREAM, INK, 7, 10); c.text(865, 520-44*s, "THE CENTRAL BANK'S PRESS", 56*s); c.text(865, 520+40*s, "CLOSED TO THE STATE", 64*s, RED)
    man(c, 1620, 1010, 360, "shrug", "sad", "slate", "top", tie=NAVY, flip=True); hud(c, "15 NOVEMBER 1923"); return c
def e_newbank(k=0):
    c = bstreet("day", 640, 7, skip=(0, 1, 2)); c.bankfront(150, 760, 700, 450, "RENTENBANK")
    man(c, 960, 990, 300, "hold", "smile", "banker", None, tie=RED); y = tbl(c, 810, 1110, 1010, 150); c.marks(960, y, 5, .8, RENTC, DGREEN)
    for i, (x, kind) in enumerate(((1290, 0), (1520, 1), (1750, 0))):
        q = app(("nb", i), .4, .2+i*.3); f = (frau(c, x, 990, 300, "hold", "smile", ("rose", "green")[i % 2], flip=True) if kind == 0 else man(c, x, 990, 310, "hold", "smile", "brown", "cap", flip=True))
        if q > 0: c.mnote(f["hand"][0]-50, f["hand"][1]-10, 120*lerp(.4, 1, q), "1", RENTC)
    L(c, "A NEW BANK, A NEW MONEY", 130, 1380, 58, bg=MARI); hud(c, "15 NOVEMBER 1923"); return c
def e_limit(k=0):
    c = C(EV); q = app("lim", 1.6, .1)
    c.marks(520, 850, int(lerp(6, 76, q)), 1.25, NOTEC); c.rect(250, 852, 790, 868, WOOD, INK, 5, 4); c.text(520, 915, "PAPER MARKS", 60)
    n = int(lerp(1, 22, min(1, q*1.5))); top = c.marks(1340, 850, n, 1.25, RENTC, DGREEN); c.rect(1070, 852, 1610, 868, WOOD, INK, 5, 4); c.text(1340, 915, "RENTENMARKS", 60)
    ly = 850-22*13*1.25-30*1.25-26
    for xx in range(1060, 1640, 60): c.line([(xx, ly), (xx+34, ly)], 9, RED, False)
    if q > .66 or not life._new(("limL",)): L(c, "A FIXED LIMIT", ly-90, 1340, 64, bg=MARI)
    return c
def e_renten(k=0):
    c = C(EV); c.mnote(880, 560, 1040*lerp(.5, 1, app("rn", .4, .05)), "1", RENTC, "RENTENMARK"); L(c, "THE RENTENMARK", 150, 880, 70, bg=MARI); sidp(c, 1700, 1010, 300, "point", "n", flip=True); return c
def e_ugly(k=0):
    c = room("dusk", win=(1480, 150, 1800, 480)); y = tbl(c, 360, 1060, 1010, 190); c.candle(980, y, 1.0, T.TT)
    for i in range(3): c.mnote(480+i*170, y-40, 150, "1", RENTC)
    f = man(c, 1290, 1010, 380, "hold", "bored", "slate", None, tie=NAVY, flip=True); q = app("ugl", .4, .2); c.mnote(f["hand"][0]-90, f["hand"][1]-16, 170*lerp(.5, 1, q), "1", RENTC)
    L(c, "THE CIVIL SERVANT'S SON, REMEMBERING", 150, 800, 50); L(c, "SMALL, UGLY, GREY-GREEN", 340, 700, 60, bg=MARI); return c

# ================= 20 November: twelve zeros =================
def e_fix(k):
    c = C(EV)
    if k < 2:
        c.calpage(300, 560, 1.4, "NOV", "20", "1923"); c.bill(1200, 290, 2.0); c.text(1200, 440, "=", 110); q = app("fx", .4, .1); c.zeronote(1200, 610, 1160*lerp(.6, 1, q), 11, 0, lead="42", h=210*lerp(.6, 1, q)); c.text(1200, 780, "PAPER MARKS", 60)
        if k == 1: L(c, "FIXED: 4.2 TRILLION MARKS TO THE DOLLAR", 890, 1200, 54, bg=MARI)
        return c
    c.mnote(960, 250, 520, "1", RENTC, "RENTENMARK"); c.text(960, 450, "=", 110); q = app("fx2", .4, .1); c.zeronote(960, 630, 1400*lerp(.6, 1, q), 12, 0, h=230*lerp(.6, 1, q)); c.text(960, 800, "PAPER MARKS", 60)
    L(c, "ONE RENTENMARK STANDS FOR ONE TRILLION", 915, 960, 54, bg=MARI); return c
def e_eq(c, y, head, unit, q=1.0):
    """One line of the comparison: a heading, then '$1 = 4.20 <unit>' with the 4.20 in red."""
    c.text(960, y-100, head, 56, (110, 100, 88)); sz = 130; a, b = "$1 = ", "4.20"; w = c.tw(a+b+" "+unit, sz); x = 960-w/2
    c.text(x, y, a, sz, INK, "lm"); x += c.tw(a, sz); c.text(x, y, b, sz*q, RED, "lm"); x += c.tw(b+" ", sz); c.text(x, y, unit, sz, INK, "lm")
def e_same(k):
    c = C(EV)
    if k == 0: e_eq(c, 430, "20 NOVEMBER 1923", "RENTENMARKS"); s = sidp(c, 960, 1020, 300, "hold", "smile"); c.mnote(s["hand"][0]+90, s["hand"][1]-10, 170, "1", RENTC); return c
    p = 1+.05*math.sin(T.TT*6); e_eq(c, 380, "BEFORE THE WAR", "MARKS", p); e_eq(c, 700, "20 NOVEMBER 1923", "RENTENMARKS", p); L(c, "THE SAME NUMBER", 900, 960, 64, bg=MARI); return c
def e_zeros(k=0):
    c = C(EV); st = 3*int(4*app("z12", 1.7, .3)+.01); c.zeronote(960, 440, 1640, 12, st, h=300); c.text(960, 650, "PAPER MARKS", 60)
    if st >= 12: q = app("z1", .3, 0); arrow(c, 960, 700, 960, 760, INK, 14, 34); c.mnote(960, 870, 340*lerp(.4, 1, q), "1", RENTC)
    L(c, "TWELVE ZEROS, CROSSED OFF", 150, 960, 66, bg=MARI); return c

# ================= Christmas Day =================
def e_wait(k=0):
    c = C(EV); d = int(round(lerp(0, 35, app("days", 1.9, .1)))); day = 20+d
    for i in range(7):
        x = (i*271+T.TT*40*(1+i % 3)) % 900+760; y = (i*173+T.TT*150*(1+(i % 4)*.3)) % 700+330; a = T.TT*3+i; dx, dy = 40*math.cos(a), 40*math.sin(a)
        if d < 35: c.poly([(x-dx, y-dy), (x+dy*.6, y-dx*.6), (x+dx, y+dy), (x-dy*.6, y+dx*.6)], WHITE, INK, 4)
    c.calpage(1160, 600, 1.7, "NOV" if day <= 30 else "DEC", str(day if day <= 30 else day-30), "1923"); sidp(c, 480, 1010, 380, "chin", "bored")
    L(c, "NO OVERNIGHT MIRACLE", 150, 960, 66); return c
def e_amb(k=0):
    c = C(EV); c.rect(430, 150, 1190, 990, WHITE, INK, 8, 8); c.text(810, 240, "25 DECEMBER 1923", 62, (60, 70, 110)); n = 7; q = app("amb", 1.9, .1)*n; tx, ty = 500, 350
    for i in range(n):
        f = max(0, min(1, q-i))
        if f > 0: tx = 500+(600-(i % 3)*70)*f; ty = 350+i*86; squig(c, 500, tx, ty, (60, 70, 110), 6, 7)
    b_hand(c, tx+4, ty-6, (tx+600, ty+330), 1.0, (88, 84, 96), PAPER, (60, 70, 110))
    L(c, "LORD D'ABERNON,\nBRITISH AMBASSADOR", 300, 1540, 50); L(c, "AS ONE HISTORY\nQUOTES HIM", 520, 1540, 50, bg=MARI); return c
def e_butcher(k=0):
    c = bstreet("day", 640, 8, skip=(2, 3)); box = c.shopde(980, 700, 800, 440, "FLEISCHEREI", goods=None)
    for i in range(4): hamhang(c, box[0]+70+i*(box[2]-box[0]-140)/3, box[1]+4, .56)
    q = app("gone", 1.7, .15)
    for i, x in enumerate((1560, 1380, 1200, 1020, 840, 660)):
        xx = x-q*(x+320)
        if q < 1: (man(c, xx, 960, 300, "walk" if step() else "stand", "n", COATS[i % 5], ("cap", "fedora", "bowler")[i % 3], flip=True) if i % 2 else frau(c, xx, 960, 290, "walk" if step() else "stand", "n", ("rose", "blue", "green")[i % 3], flip=True))
    s = sidp(c, 560, 990, 360, "hold", "smile"); px, py = s["hand"][0]+8, s["hand"][1]-34; c.rect(px, py, px+130, py+96, (196, 156, 110), INK, 6, 6); c.line([(px+2, py+48), (px+128, py+48)], 4, (110, 84, 56), False); c.line([(px+65, py+2), (px+65, py+94)], 4, (110, 84, 56), False)
    L(c, "THE QUEUES HAVE DISAPPEARED", 130, 1220, 58, bg=MARI); L(c, "D'ABERNON, AS ONE HISTORY QUOTES HIM", 880, 1300, 46); hud(c, "25 DECEMBER 1923"); return c

# ================= the savings book, at a trillion to one =================
def e_book(k):
    if k == 0:
        c = room("dusk", win=(1500, 130, 1820, 430)); c.chest(300, 860, 1.5, .45); s = sidp(c, 1040, 1000, 400, "hold", "worry"); c.sparbuch(s["hand"][0]+118, s["hand"][1]-112, 1.0)
        L(c, "AND YOUR SAVINGS BOOK?", 200, 940, 64); return c
    c = C(EV); c.sparbuch(330, 540, 1.4); c.text(1160, 300, "10,000 MARKS", 120); c.text(1160, 470, "÷ 1,000,000,000,000", 110, (110, 100, 88)); c.line([(700, 560), (1620, 560)], 8, INK, False)
    if k == 1: c.text(1160, 660, "= ?", 120, RED); L(c, "AT A TRILLION TO ONE", 890, 1160, 60); return c
    c.text(1160, 670, "= 0.00000001", 130*(.7+.3*app("eqr", .3, .05)), RED); c.text(1160, 790, "RENTENMARK", 70, RED); L(c, "ONE HUNDRED-MILLIONTH OF A RENTENMARK", 915, 1100, 52, bg=MARI); return c

# ================= epilogue =================
def e_law(k):
    c = C(EV)
    if k == 0:
        e_sheet(c, 960, 590, 520, 640, "§", "THE 1925 LAW", 6); L(c, "AN EPILOGUE", 150, 960, 66, bg=MARI); return c
    if k == 1:
        e_sheet(c, 1600, 560, 400, 500, "§", "THE 1925 LAW", 4)
        for i, x in enumerate((220, 560, 900)):
            f = (frau(c, x, 980, 320, "hold", "smile", "teal", grey=True) if i == 0 else (sidp(c, x, 980, 330, "hold", "smile") if i == 1 else man(c, x, 980, 330, "hold", "smile", "brown", "fedora")))
            q = app(("back", i), .7, .2+i*.25)
            if q > 0: hx, hy = f["hand"][0]+44, f["hand"][1]-16; cx = lerp(1420, hx, q); cy = lerp(560, hy, q)-150*math.sin(math.pi*q); c.coin(cx, cy, 34, "M")
        L(c, "THE 1925 LAW GIVES SAVERS SOMETHING BACK", 150, 860, 56); return c
    c.sparbuch(300, 560, 1.4); e_eighth(c, 620, 470, 1740, 610, app("fl8", .6, .2)); c.line([(620, 640), (620, 690), (760, 690), (760, 640)], 7, INK, False); c.text(620, 760, "AT LEAST 1/8", 80, (20, 120, 116), "lm")
    L(c, "FOR SAVINGS BOOKS, A FLOOR: AN EIGHTH", 200, 960, 56, bg=MARI); return c
def e_you(k):
    if k == 0:
        c = bankhall(); b = man(c, 1400, 930, 350, "stand", "n", "banker", None, tie=RED, flip=True); e_desk(c, 1080, 1000, 640, 200); c.marks(1250, 800, 3, .9, NEWM, DGREEN)
        s = sidp(c, 560, 1000, 380, "hold", "n"); c.sparbuch(s["hand"][0]+118, s["hand"][1]-112, 1.0); L(c, "FOR YOU, EVENTUALLY: AT LEAST 1,250 MARKS,\nAT GOLD-MARK VALUE", 180, 960, 54, bg=MARI); return c
    c = C(EV); e_eighth(c, 300, 400, 1620, 540, app("yo8", .5, .1)); c.line([(300, 370), (300, 330), (1620, 330), (1620, 370)], 7, INK, False); c.text(960, 270, "WHAT YOU SAVED: 10,000 MARKS", 60)
    c.line([(300, 570), (300, 610), (465, 610), (465, 570)], 7, (20, 120, 116), False); c.text(300, 670, "AT LEAST 1,250 MARKS, AT GOLD-MARK VALUE", 54, (20, 120, 116), "lm"); L(c, "AT LEAST AN EIGHTH OF WHAT YOU SAVED", 820, 860, 56, bg=MARI); sidp(c, 1660, 1020, 300, "shrug", "sad", flip=True); return c
def e_group(c, side, face):
    """Three savers (left) or three who owed (right)."""
    if side == 0: return [frau(c, 200, 930, 300, "stand", face, "teal", grey=True), sidp(c, 400, 950, 310, "stand", face), man(c, 600, 930, 300, "stand", face, "brown", "fedora")]
    d_statefig(c, 1320, 930, 300, "stand", face, True); d_entre(c, 1520, 950, 300, "stand", face, True); f = man(c, 1720, 930, 300, "stand", face, "brown", None, flip=True); c.strawhat(f)   # the same three as in d_sum: the State, an entrepreneur, a farmer
def e_moved(k):
    c = C(EV)
    if k == 0:
        c.text(960, 330, "VANISHED", 230, NAVY)
        if T.LT > .5 or not life._new(("van",)): c.strike(470, 346, 1450, 20)
        y = tbl(c, 780, 1300, 1030, 170); c.marks(1040, y, 6, 1.3); sidp(c, 480, 1030, 320, "chin", "n"); return c
    e_group(c, 0, "sad"); e_group(c, 1, "smile")
    for i in range(7):
        q = (T.TT*.35+i/7) % 1; x = lerp(700, 1220, q); y = 700-170*math.sin(math.pi*q); c.coin(x, y, 30, "M")
    arrow(c, 760, 860, 1160, 860, RED, 18, 46); L(c, "IT MOVED", 130, 960, 76, bg=MARI)
    if k == 2: L(c, "THE PEOPLE WHO HAD SAVED IT", 370, 400, 50); L(c, "THE PEOPLE WHO OWED IT", 370, 1520, 50)
    return c
def e_notyou(k=0):
    c = hiddenq(1, 4, HID, True); sidp(c, 270, 1010, 300, "shrug", "sad"); d_statefig(c, 1650, 1010, 300, "self", "joy", True); L(c, "JUST NOT BY YOU", 110, 960, 62, bg=MARI); return c
def e_keep(k):
    if k in (0, 3):
        c = room("dusk", win=(1500, 130, 1820, 430)); c.chest(300, 860, 1.5, 0)
        if k == 0: s = sidp(c, 1000, 1000, 400, "hold", "n"); c.sparbuch(s["hand"][0]+118, s["hand"][1]-112, 1.0); return c
        e_sheet(c, 1300, 430, 340, 420, "THE BILL", None, 4); c.ell(1286, 232, 1314, 260, RED, INK, 4); e_stamp(c, 1300, 480, "PAID", 90, app("paid", .22, .25))
        s = sidp(c, 700, 1000, 400, "hold", "n"); c.sparbuch(s["hand"][0]+118, s["hand"][1]-112, 1.0); return c
    c = C(EV); c.sparbuch(430, 520, 1.25, 1, "10,000 M"); e_eighth(c, 820, 440, 1780, 580, 1 if k == 2 else app("kp8", .5, .1), RED if k == 2 else None)
    c.line([(820, 610), (820, 650), (940, 650), (940, 610)], 7, (20, 120, 116), False); c.text(820, 704, "AT LEAST AN EIGHTH", 56, (20, 120, 116), "lm")
    if k == 1: L(c, "THE 1925 LAW: AT LEAST AN EIGHTH", 180, 960, 60, bg=MARI); return c
    c.line([(940, 410), (940, 370), (1780, 370), (1780, 410)], 7, RED, False); c.text(1360, 310, "THE REST", 60, RED); L(c, "THE BILL FOR SOMEBODY ELSE'S DEBT", 860, 1100, 58, bg=MARI); return c

def a_bag(c, x, y, k=1.0, col=(176, 150, 120)):
    """The cloth bag of wages hanging from a hand at (x, y): banded bundles of notes stand out of its open top."""
    for i, dx in enumerate((-38, 0, 38)):
        top = y+(30+(i % 2)*16)*k; c.rect(x+(dx-18)*k, top, x+(dx+18)*k, y+130*k, NOTEC, INK, max(2, 4*k), 3*k); c.rect(x+(dx-18)*k, top+16*k, x+(dx+18)*k, top+32*k, RED, INK, max(2, 3*k))
    c.line([(x-34*k, y+96*k), (x, y), (x+34*k, y+96*k)], max(3, 6*k), INK, False)
    c.poly([(x-62*k, y+92*k), (x+62*k, y+92*k), (x+74*k, y+206*k), (x+44*k, y+232*k), (x-44*k, y+232*k), (x-74*k, y+206*k)], col, INK, max(3, 6*k))
    for dx in (-24, 14): c.line([(x+dx*k, y+116*k), (x+(dx+8)*k, y+206*k)], max(2, 4*k), shade(col, .8), False)
def a_book(c, x, y, k=1.0):
    """The savings book held in a hand: small, green, a pale label on the cover (too small for words)."""
    c.rect(x-44*k, y-60*k, x+44*k, y+60*k, SPARC, INK, max(3, 6*k), 5*k); c.rect(x-44*k, y-60*k, x-30*k, y+60*k, shade(SPARC, .7), INK, max(2, 4*k), 3*k); c.rect(x-18*k, y-38*k, x+32*k, y-8*k, CREAM, INK, max(2, 4*k), 3*k)
def a_sack(c, x, y, k=1.0):
    """A sack of wages: bundles of notes stand out of its neck."""
    for dx in (-17, 17): c.rect(x+(dx-14)*k, y-222*k, x+(dx+14)*k, y-150*k, NOTEC, INK, max(2, 4*k), 2*k); c.rect(x+(dx-14)*k, y-206*k, x+(dx+14)*k, y-192*k, RED, None)
    c.sack(x, y, k, (206, 190, 150))
def a_cart(c, x, y, k=1.0, sacks=0, flip=False, turn=0.0):
    """The handcart with sacks of wages riding in it (the sacks sit behind the ladder sides)."""
    by = y-52*k
    for i in range(int(sacks)):
        if i < 3: a_sack(c, x+(-76+i*76)*k, by-6*k, .6*k)
        else: a_sack(c, x+(-38+(i-3)*76)*k, by-96*k, .6*k)
    return c.handcart(x, y, k, 0, flip, turn)
def a_yard(kind="grey"):
    """The factory gate for the pay scenes, drawn to the people's scale: a brick wall taller than a man, the gateway, the works behind."""
    c = C(PAVE7[kind][0]); bsky(c, 600, kind); c.factory(330, 520, 2.2); c.factory(1500, 520, 2.0, (186, 170, 156)); c.smoke(521, 36, 3); c.smoke(1674, 80, 3)
    c.rect(720, 600, 1200, 722, PAVE7[kind][1], None); c.line([(720, 600), (1200, 600)], 5, INK, False)
    for x0, x1 in ((-10, 720), (1200, W+10)):
        c.rect(x0, 300, x1, 720, BRICK, INK, 7)
        for yy in range(330, 720, 40):
            for xx in range(int(x0)+20+(yy % 80)//2, int(x1)-70, 110): c.line([(xx, yy), (xx+60, yy)], 3, shade(BRICK, .8), False)
    for gx in (720, 1200): c.rect(gx-36, 240, gx+36, 720, shade(BRICK, .86), INK, 7); c.rect(gx-48, 214, gx+48, 246, CONC, INK, 6)
    c.rect(0, 720, W, H, PAVE7[kind][0], None); c.line([(0, 720), (720, 720)], 6, INK, False); c.line([(1200, 720), (W, 720)], 6, INK, False)
    for i in range(8): c.line([(120+i*260, 728), (40+i*290, H)], 3, PAVE7[kind][1])
    return c
def a_hatch(c):
    """The pay window in the works wall: the clerk behind his ledge, the sign over it."""
    c.rect(300, 314, 510, 384, CREAM, INK, 5, 8); c.text(405, 346, "LOHN", 54)
    c.rect(250, 396, 560, 668, (60, 50, 44), INK, 7, 6); man(c, 395, 690, 216, "hold", "n", "banker", None, tie=RED)
    c.rect(244, 672, 566, 716, BRICK, None); c.line([(240, 720), (570, 720)], 6, INK, False); c.rect(226, 652, 584, 682, WOOD, INK, 5, 4)
def a_chest(c, x, y, k=1.0, o=0.0, col=WOOD):
    """A chest of drawers seen from the front, standing on y. o 0..1 pulls the top drawer out toward us. Returns the middle of the open drawer's inside."""
    c.rect(x-170*k, y-330*k, x+170*k, y, col, INK, max(3, 7*k), 6*k); c.rect(x-186*k, y-350*k, x+186*k, y-324*k, col, INK, max(3, 6*k), 4*k)
    for dx in (-150, 150): c.rect(x+dx*k-14*k, y, x+dx*k+14*k, y+18*k, col, INK, max(2, 4*k))
    for i in (1, 2):
        yy = y-300*k+i*100*k; c.rect(x-150*k, yy, x+150*k, yy+80*k, None, INK, max(2, 5*k), 4*k)
        for dx in (-80, 80): c.ell(x+dx*k-10*k, yy+30*k, x+dx*k+10*k, yy+50*k, BRASS, INK, max(2, 3*k))
    yy = y-300*k; d = o*70*k; g = o*18*k
    if o > 0: c.rect(x-150*k, yy, x+150*k, yy+80*k, (50, 38, 32), INK, max(2, 5*k), 4*k); c.poly([(x-150*k, yy+8*k), (x+150*k, yy+8*k), (x+150*k+g, yy+d), (x-150*k-g, yy+d)], shade(col, .7), INK, max(2, 5*k))
    c.rect(x-150*k-g, yy+d, x+150*k+g, yy+80*k+d*1.12, shade(col, 1.06) if o > 0 else None, INK, max(2, 5*k), 4*k)
    for dx in (-80, 80): c.ell(x+dx*k-10*k, yy+d*1.06+30*k, x+dx*k+10*k, yy+d*1.06+50*k, BRASS, INK, max(2, 3*k))
    return (x, yy+4*k+d*.5)
def a_case(c, x, y, k=1.0, o=1.0, col=(120, 78, 50)):
    """The briefcase seen close, standing open on y: the flap thrown back, banded bundles of notes packed to the brim."""
    c.poly([(x-80*k, y-100*k), (x-58*k, y-(104+96*o)*k), (x+104*k, y-(104+96*o)*k), (x+80*k, y-100*k)], shade(col, .8), INK, max(3, 6*k)); up = min(1, o*1.4)
    for r in (1, 0):
        for i in range(3):
            bx = x+(-50+i*50)*k; by = y-(108+r*27)*k*up
            c.rect(bx-23*k, by-25*k, bx+23*k, by, NOTEC, INK, max(2, 4*k), 2*k); c.rect(bx-8*k, by-25*k, bx+8*k, by, RED, INK, max(2, 3*k))
    c.rect(x-80*k, y-104*k, x+80*k, y, col, INK, max(3, 6*k), 10*k); c.rect(x-12*k, y-72*k, x+12*k, y-50*k, BRASS, INK, max(2, 3*k))
def a_head(c, x, y, w=60, h=64, cap=None):
    """A head seen through a cab window."""
    c.rect(x-w/2, y-h/2, x+w/2, y+h/2, PAPER, INK, 5, 12)
    for e in (-w*.18, w*.2): c.line([(x+e, y-6), (x+e, y+8)], 5, INK, False)
    if cap: c.rect(x-w/2-4, y-h/2-14, x+w/2+4, y-h/2+10, cap, INK, 5, 8); c.line([(x+w/2-4, y-h/2+10), (x+w/2+30, y-h/2+14)], 8, INK, False)
def b_say(c, f, bx, by, t, size=62, flip=False):
    """A speech bubble centred on (bx, by) whose tail ends at the corner of the speaker's mouth. Keep the bubble on the side the speaker faces, so the tail never crosses a hat."""
    u = f["u"]; d = -1 if flip else 1; mx, my = f["head"][0]+d*.4*u, f["head"][1]+.77*u; n = t.count("\n")+1; h = size*1.2*n+34*1.3; c.bubble(bx, by, t, size, (mx-bx, my-(by+h/2)))
def b_slice(c, x, y, k=1.0, a=0.0):
    """One slice of rye bread seen flat: a domed top wider than the body, a dark crust, pale crumb with a few holes. (x, y) = bottom centre; a tilts it."""
    ca, sa = math.cos(a), math.sin(a); R = lambda px, py: (x+(px*ca-py*sa)*k, y+(px*sa+py*ca)*k)
    pts = [(-40, 0), (-46, -8), (-48, -70), (-60, -84), (-62, -104), (-50, -122), (-26, -132), (0, -134), (26, -132), (50, -122), (62, -104), (60, -84), (48, -70), (46, -8), (40, 0)]
    c.poly([R(px, py) for px, py in pts], RYE, INK, max(3, 5*k)); c.poly([R(px*.8, -66+(py+66)*.82) for px, py in pts], CRUMBC, None)
    for hx, hy, r in ((-18, -96, 7), (16, -78, 6), (-8, -48, 6), (22, -110, 5), (-24, -26, 5), (14, -22, 6)): p = R(hx, hy); c.ell(p[0]-r*k, p[1]-r*k, p[0]+r*k, p[1]+r*k, shade(CRUMBC, .8), None)
def b_coal(c, x, y, k=1.0, n=9):
    """A pile of coal drawn as separate lumps standing on y."""
    for dx, dy, r in ((-120, 0, 44), (-40, 0, 50), (50, 0, 46), (130, 0, 40), (-80, -62, 44), (10, -70, 48), (90, -58, 40), (-30, -128, 42), (40, -122, 36))[:n]:
        cx, cy = x+dx*k, y+dy*k-r*k*.75; r = r*k
        c.poly([(cx-r, cy+r*.5), (cx-r*.7, cy-r*.6), (cx+r*.3, cy-r*.8), (cx+r, cy-r*.1), (cx+r*.6, cy+r*.7), (cx-r*.2, cy+r*.8)], COALC, INK, max(3, 5*k)); c.line([(cx-r*.4, cy-r*.2), (cx+r*.2, cy-r*.4)], max(2, 4*k), (134, 126, 124), False)
def b_cubes(c, x, y, k=1.0):
    """Three sugar cubes."""
    for dx, dy in ((-36, 28), (36, 28), (0, -26)):
        cx, cy = x+dx*k, y+dy*k; r = 32*k
        c.poly([(cx-r, cy-r*.5), (cx, cy-r), (cx+r, cy-r*.5), (cx+r, cy+r*.5), (cx, cy+r), (cx-r, cy+r*.5)], WHITE, INK, max(2, 4*k)); c.line([(cx-r, cy-r*.5), (cx, cy), (cx+r, cy-r*.5)], max(2, 3*k), INK, False); c.line([(cx, cy), (cx, cy+r)], max(2, 3*k), INK, False)
def b_pincard(c, x, y, k=1.0):
    """A card of hairpins standing on y: small bent wire pins pushed through a card."""
    c.rect(x-110*k, y-150*k, x+110*k, y, CREAM, INK, max(3, 6*k), 8*k); c.line([(x-90*k, y-118*k), (x+90*k, y-118*k)], max(2, 4*k), (190, 150, 150), False)
    for i in range(5): px = x+(-72+i*36)*k; c.line([(px-9*k, y-96*k), (px-9*k, y-34*k), (px, y-24*k), (px+9*k, y-34*k), (px+9*k, y-96*k)], max(2, 4*k), (60, 56, 54), False)
def b_wall(board=False, bx=1380, by=330, bw=760, bh=300, size=110):
    """The waiting-room wall seen closer: panelling below, and (unless board is False) the chalk board with its price, or a wiped smear when the price is None."""
    c = C(WAITW); c.rect(0, 640, W, 860, WAINS, None); c.line([(0, 640), (W, 640)], 6, INK, False)
    for x in range(60, W, 200): c.line([(x, 646), (x, 860)], 4, shade(WAINS, .85), False)
    c.rect(0, 860, W, H, (150, 126, 104), None); c.line([(0, 860), (W, 860)], 6, INK, False)
    for i in range(1, 8): c.line([(i*260-60, 866), (i*280-180, H)], 3, (128, 106, 88))
    if board is not False: c.priceboard(bx, by, bw, bh, [("KAFFEE", board)], size=size)
    return c
def b_stock():
    """A stockyard wall under a grey sky: no works, no chimneys."""
    c = C(PAVE7["grey"][0]); bsky(c, 600, "grey"); c.rect(0, 400, W, 600, BRICK, INK, 7)
    for yy in range(430, 600, 40):
        for xx in range(-20+(yy % 80), W, 110): c.line([(xx, yy), (xx+60, yy)], 3, shade(BRICK, .8), False)
    c.rect(0, 600, W, H, PAVE7["grey"][0], None); c.line([(0, 600), (W, 600)], 6, INK, False)
    for i in range(8): c.line([(120+i*260, 608), (40+i*290, H)], 3, PAVE7["grey"][1])
    return c
def c_say(c, f, bx, by, t, size=62, flip=False):
    """A speech bubble centred on (bx, by) whose tail ends at the corner of the speaker's mouth."""
    u = f["u"]; mx, my = f["head"][0]+(-.42 if flip else .42)*u, f["head"][1]+.74*u; n = t.count("\n")+1; h = size*1.2*n+34*1.3; c.bubble(bx, by, t, size, (mx-bx, my-(by+h/2)))
def c_openbook(c, x, y, k=1.0, amt="10,000 M", struck=None):
    """The savings book open, its balance in dark ink so that a red line through it can still be read. struck = seconds into the still at which the line is drawn."""
    c.sparbuch(x, y, k, 1, " "); c.text(x+116*k, y+52*k, amt, 54*k, NAVY)
    if struck is not None and (T.LT > struck or not life._new(("cob", int(x), int(y)))): c.strike(x+10*k, y+56*k, x+222*k, 8)
def c_inset(c, x0, y0, x1, y1, fx, fy):
    """A white card that shows something small enlarged, tied by a thin line to the small thing at (fx, fy)."""
    c.line([(fx, fy), ((x0+x1)/2, y1)], 4, GREYT, False); c.rect(x0, y0, x1, y1, WHITE, INK, 7, 30)
def c_hall():
    """A banking hall with one column, on the right: the left side is kept clear for the date chip."""
    c = C(MARBLE); c.rect(0, 820, W, H, (214, 206, 196), None); c.line([(0, 820), (W, 820)], 6, INK, False)
    for i in range(9):
        for j in range(2):
            if (i+j) % 2 == 0: c.poly([(i*240-120+j*60, 826+j*128), (i*240+120+j*60, 826+j*128), (i*240+180+j*60, 954+j*128), (i*240-60+j*60, 954+j*128)], (196, 188, 178), None)
    c.rect(1780, 0, 1880, 820, WHITE, INK, 6); c.rect(1760, 770, 1900, 820, WHITE, INK, 6); return c
def c_office(c):
    """The insurance office: a board on the wall, a desk."""
    c.rect(1240, 170, 1800, 330, CREAM, INK, 7, 10); c.text(1520, 246, "LIFE INSURANCE", 70, DGREEN); c.desk(760, 1000, 620, 190)
def c_lenders(c, faces=("sad", "sad", "worry")):
    """The three lenders, standing where block D's first still has them."""
    man(c, 200, 990, 300, "stand", faces[0], "slate", "fedora"); frau(c, 390, 990, 290, "stand", faces[1], "rose"); man(c, 580, 990, 300, "stand", faces[2], "brown", "cap")
def d_lender(c, x, y, h=380, pose="stand", ex="n", flip=False):
    """Whoever lent the money: a grey coat and a bowler. (The black top hat with the red band is kept for THE STATE.)"""
    return man(c, x, y, h, pose, ex, "banker", "bowler", flip=flip, tie=NAVY)
def d_entre(c, x, y, h=320, pose="stand", ex="smile", flip=False):
    """An entrepreneur, nobody in particular: a teal coat and a grey fedora. Never drawn like Stinnes (see d_stin)."""
    return man(c, x, y, h, pose, ex, "teal", "fedora", flip=flip, tie=MARI)
def d_landlord(c, x, y, h=380, pose="stand", ex="n", flip=False):
    """A city landlord: a rose coat and a brown hat."""
    return c.person(x, y, h, pose, ex, "rose", "fedora", NAVY, flip=flip, hc=(120, 84, 58))
def d_hall():
    """A bank hall like ep02's, but with no column in the top-left corner, where the date chip sits."""
    c = C(MARBLE); c.rect(0, 820, W, H, (214, 206, 196), None); c.line([(0, 820), (W, 820)], 6, INK, False)
    for i in range(9):
        for j in range(2):
            if (i+j) % 2 == 0: c.poly([(i*240-120+j*60, 826+j*128), (i*240+120+j*60, 826+j*128), (i*240+180+j*60, 954+j*128), (i*240-60+j*60, 954+j*128)], (196, 188, 178), None)
    c.rect(1780, 0, 1880, 820, WHITE, INK, 6); c.rect(1760, 770, 1900, 820, WHITE, INK, 6); c.line([(0, 560), (1780, 560)], 4, (214, 208, 198), False)
    return c
def e_desk(c, x, y, w=640, h=200):
    """A bank desk with a closed front, so that whoever stands behind it is hidden from the waist down."""
    c.rect(x+w*.3, y-h+26, x+w-28, y-8, shade(WOOD, .82), INK, 6); c.desk(x, y, w, h)
def e_shelves(c, x0, y0, x1, y1, rows=4):
    """A bookcase: rows of book spines."""
    c.rect(x0, y0, x1, y1, WOOD, INK, 7, 4); h = (y1-y0)/rows
    for r in range(rows):
        sy = y0+h*(r+1)-10; c.rect(x0+14, y0+h*r+12, x1-14, sy, (92, 66, 50), None); xx = x0+22; i = 0
        while xx < x1-56:
            w = 26+((i*7+r*5) % 3)*10; hh = h*(.6+.1*((i+r) % 3)); c.rect(xx, sy-hh, xx+w, sy, ((150, 60, 50), (60, 90, 120), (190, 160, 90), (70, 110, 80), (120, 84, 110))[(i+r*2) % 5], INK, 4); xx += w+4; i += 1
        c.line([(x0+8, sy), (x1-8, sy)], 7, INK, False)
def deskf(c, x0, x1, y=1010, h=190, col=WOOD):
    """A writing desk with a closed front, standing on y. Draw the writer first: the desk then hides them from the waist down, so nobody stands inside it. Returns the y of the desk top."""
    c.rect(x0+24, y-h, x1-24, y+24, shade(col, .88), INK, 6, 4); c.rect(x0+60, y-h+34, x1-60, y-14, None, shade(col, .7), 4, 4); c.rect(x0, y-h-34, x1, y-h, col, INK, 6, 4); return y-h-34
def d_told(c, when):
    """The date chip with a second chip beside it that keeps the story marked as a story."""
    x = tag(c, when)+16; tag(c, "ONE STORY, AS IT'S TOLD", x, 36, MARI); return c
def d_stin(c, x, y, h=340, pose="stand", ex="n", flip=False):
    """Hugo Stinnes as drawn here: bare-headed, dark hair, a dark beard, a slate coat. A generic figure, not a likeness, and nobody else in the film is drawn like this (the bankers wear bowlers)."""
    f = man(c, x, y, h, pose, ex, "slate", None, flip=flip, tie=INK); u = f["u"]; hx, hy = f["head"]
    c.d.pieslice([(hx-.64*u)*S, (hy-.2*u)*S, (hx+.64*u)*S, (hy+.5*u)*S], 180, 360, fill=(44, 40, 44), outline=INK, width=int(max(4, u*.07)*S)); beard(c, f, flip, (44, 40, 44)); return f
def b_hand(c, tx, ty, far, k=1.0, sleeve=(92, 88, 86), skin=(232, 222, 208), pen=(214, 180, 90)):
    """A hand holding a pencil whose point is at (tx, ty); the sleeve, with a white cuff, runs off toward `far`. The pencil shows above and below the fingers, so it reads as held."""
    wx, wy = tx+110*k, ty-58*k; Ln = math.hypot(far[0]-wx, far[1]-wy); ux, uy = (far[0]-wx)/Ln, (far[1]-wy)/Ln
    c.line([(wx, wy), far], 92*k, INK, False); c.line([(wx, wy), far], 80*k, sleeve, False)
    c.line([(wx-ux*10*k, wy-uy*10*k), (wx+ux*30*k, wy+uy*30*k)], 92*k, INK, False); c.line([(wx-ux*10*k, wy-uy*10*k), (wx+ux*30*k, wy+uy*30*k)], 80*k, WHITE, False)
    c.line([(tx, ty), (tx+96*k, ty-156*k)], 18*k, INK, False); c.line([(tx+10*k, ty-16*k), (tx+96*k, ty-156*k)], 9*k, pen, False)
    c.ell(tx+16*k, ty-116*k, tx+124*k, ty-30*k, skin, INK, max(3, 5*k))
    for i in range(3): c.line([(tx+(38+i*22)*k, ty-(52-i*4)*k), (tx+(54+i*22)*k, ty-(84-i*4)*k)], max(2, 4*k), INK, False)
def b_oval(c, x, y, k=1.0):
    """One slice of the rye loaf, cut across and leaning on its neighbour: a broad oval of pale crumb inside a thick dark crust. (x, y) = bottom centre."""
    c.ell(x-84*k, y-136*k, x+84*k, y, RYE, INK, max(3, 6*k)); c.ell(x-66*k, y-120*k, x+66*k, y-16*k, CRUMBC, None)
    c.line([(x-30*k, y-92*k), (x-6*k, y-100*k)], max(2, 4*k), shade(CRUMBC, .82), False); c.line([(x+8*k, y-52*k), (x+34*k, y-60*k)], max(2, 4*k), shade(CRUMBC, .82), False)
def Fq(n, t): g = lambda: qcard(n, t); g.scene = "qcard"+n; return g
# (narration, [frames], chime?)   Respellings are for the voice only; CAPTION_FIX restores the display forms.
UA = [
 ("You're in a bread queue in Berlin, with your wages in a bag.", [F(queue, 0), F(queue, 1)]),
 ("In January a kilo of bread costs two hundred and fifty marks. In November it averages two hundred and one billion.", [F(loaf2, 0), F(loaf2, 1), F(loaf2, 2)]),
 ("It's nineteen twenty-three. By autumn a price at five o'clock is not what it was at ten.", [F(fiveten, 0), F(fiveten, 1)], "chime"),
 ("In a drawer at home there's a savings book. Ten thousand marks, put away before the war. Back then, that was about two thousand four hundred dollars.", [F(drawer, 0), F(drawer, 1), F(drawer, 2)]),
 ("Count it in bread. In January nineteen thirteen it bought about thirty-four thousand kilos. This January it buys forty.", [F(inbread, 0), F(inbread, 1), F(inbread, 2)]),
 ("You're made up, and so is the savings book. The monthly bread prices are real. Germany's own statistics office printed them.", [F(madeup, 0), F(madeup, 1), F(madeup, 2)]),
 ("Here's your quest log. One: turn your pay into food before the price changes.", [F(qstreet, 0), F(qstreet, 1)], "tick"),
 ("Two: find something that holds its value.", [F(qstreet, 2)], "tick"),
 ("Three: save your savings.", [F(qstreet, 3)], "tick"),
 ("There's a fourth quest hidden at the end. It's the one you didn't know you were playing.", [F(qstreet, 4), F(hiddenq, 1, 0), F(lockq)], "tick"),
 ("Quest one. Turn your pay into food.", [Fq("ONE", "TURN YOUR PAY INTO FOOD"), F(paywin)], "tick"),
 ("Here's what this year does to payday. Firms go from paying weekly, to paying daily, and then to paying in the lunch break.", [F(payday, 0), F(payday, 1), F(payday, 2)]),
 ("Not everyone. Some are still paid by the week.", [F(notall)]),
 ("At some factory gates, workers fetch their wages with handcarts. The notes are handed out by the sack. Then it's straight to the nearest shops.", [F(gate, 0), F(gate, 1), F(gate, 2)]),
 ("A woman who was a child that year remembered her father, a teacher, being paid every day.", [F(memory, 0), F(memory, 1)]),
 ("He came home at noon with a briefcase full of notes, and her mother ran straight to the grocer.", [F(noon, 0), F(noon, 1), F(noon, 2)]),
 ("Often the grocer had just pulled down his shutters. Lunch break. He used it to change the price tags.", [F(shutter, 0), F(shutter, 1), F(shutter, 2)]),
 ("A senior civil servant's son remembered a father still paid once a month.", [F(monthly, 0), F(monthly, 1)]),
 ("So on payday: a monthly ticket for the underground, cheques for the rent, and the whole family to the barber.", [F(errands, 0), F(errands, 1), F(errands, 2)]),
 ("Then up at four or five, and off to the wholesale market by taxi.", [F(early, 0), F(early, 1)]),
 ("Within an hour, what's left of the month's salary is gone. Giant cheeses. Whole hams. Potatoes by the hundredweight.", [F(market, 0), F(market, 1), F(market, 2), F(market, 3)]),
 ("Then no more money for a month. In nineteen twenty-three that isn't panic. That's the correct move.", [F(nomoney, 0), F(nomoney, 1), F(nomoney, 2)]),
]
UB = [
 ("How did it come to this? In three steps. Germany paid for the war mostly by borrowing. Then came the demand for reparations. And the state, short of funds, multiplied its own paper money.", [F(b_steps, 0), F(b_steps, 1), F(b_steps, 2), F(b_steps, 3)]),
 ("Before the war a dollar cost four marks twenty. In December nineteen twenty-two it averages about seven thousand six hundred.", [F(b_dollar, 0), F(b_dollar, 1), F(b_dollar, 2)]),
 ("Then, on January the eleventh, French and Belgian troops march into the Ruhr, the centre of German heavy industry, to force bigger deliveries of timber and coal.", [F(b_ruhr, 0), F(b_ruhr, 1), F(b_ruhr, 2), F(b_ruhr, 3)]),
 ("Berlin answers with passive resistance, and pays the striking workers by cashing government IOUs at the central bank. In other words, with new notes.", [F(b_resist, 0), F(b_resist, 1), F(b_resist, 2)]),
 ("By July the dollar averages three hundred and fifty thousand marks.", [F(b_july, 0), F(b_july, 1)]),
 ("In early August the scholar Victor Klemperer notes down what happened to his wife on the way home from holiday.", [F(b_klemp, 0), F(b_klemp, 1), F(b_klemp, 2)]),
 ("In a waiting room she orders a coffee. The board says six thousand marks.", [F(b_cafe, 0), F(b_cafe, 1)]),
 ("While she drinks it, the price disappears. The waiter asks for twelve thousand.", [F(b_cafe, 2), F(b_cafe, 3)]),
 ("She says the board said six. Oh, says the waiter, you were here during the old price? Then pay six thousand.", [F(b_cafe, 4), F(b_cafe, 5), F(b_cafe, 6)]),
 ("Civilisation holds, at one table.", [F(b_holds)]),
 ("Over August, bread averages sixty-nine thousand marks a kilo. At that price your savings book buys a seventh of a kilo. A few slices.", [F(b_aug, 0), F(b_aug, 1), F(b_aug, 2)]),
 ("Quest one: complete, for as long as you can run.", [F(b_run), F(qdone, 1)], "chime"),
 ("Quest two. Find something that holds its value.", [Fq("TWO", "FIND SOMETHING THAT HOLDS ITS VALUE"), F(b_holdq)], "tick"),
 ("Not the mark. In August, by one account, the president of the central bank tells a state council it is issuing twenty trillion marks of new money a day. Next week, he says, forty-six.", [F(b_pres, 0), F(b_pres, 1), F(b_pres, 2), F(b_pres, 3)]),
 ("Some notes are printed on one side only.", [F(b_oneside, 0), F(b_oneside, 1)]),
 ("The caption of a photograph from October says resourceful people are writing on the back of the one-million-mark note. A new pad, it says, would cost billions.", [F(b_padf, 0), F(b_padf, 1), F(b_padf, 2)]),
 ("Foreign money holds. Back in September nineteen twenty-two, the reporter Ernest Hemingway wrote about crossing to the border town of Kehl. Ten francs, about ninety Canadian cents, got him six hundred and seventy marks.", [F(b_hem, 0), F(b_hem, 1), F(b_hem, 2), F(b_hem, 3), F(b_hem, 4)]),
 ("It lasted him and his wife a day of heavy spending.", [F(b_spend, 0), F(b_spend, 1)]),
 ("You don't have francs. So you do what the German Historical Museum says everyone tried to do: turn cash into things, as fast as possible.", [F(b_things, 0), F(b_things, 1), F(b_things, 2)]),
 ("More than five thousand eight hundred towns, municipalities and companies issue their own emergency money.", [F(b_notg, 0), F(b_notg, 1)]),
 ("And some of it isn't in marks at all. There are notes made out in rye. In coal. In sugar. In bacon.", [F(b_goods, 0), F(b_goods, 1), F(b_goods, 2), F(b_goods, 3)]),
 ("So that's the answer. Things. Food. Coal. Anything but marks.", [F(b_answer, 0), F(b_answer, 1)]),
 ("Quest two. You now own soap, hairpins, and a piano you can't play. Call it complete.", [F(b_own, 0), F(b_own, 1), F(qdone, 2)], "chime"),
]
UC = [
 ("Quest three. Save your savings.", [Fq("THREE", "SAVE YOUR SAVINGS"), F(c_back, 0)], "tick"),
 ("Back to the savings book. Forty kilos of bread in January.", [F(c_back, 1), F(c_jan, 0)]),
 ("In June, seven kilos. In July, not quite three. In September, six or seven grams. A crumb.", [F(c_shrink, "jun"), F(c_shrink, "jul"), F(c_shrink, "sep"), F(c_shrink, "crumb")]),
 # ("In August, a seventh of a kilo. In September, six or seven grams. A crumb.", [F(c_shrink, "aug"), F(c_shrink, "sep"), F(c_shrink, "crumb")]),
 ("At the end of September the banks in one Bavarian town put a notice in the local paper. No more transactions under fifty million marks. Your book says ten thousand.", [F(c_notice, 0), F(c_notice, 1), F(c_bank, 0), F(c_bank, 1)]),
 ("You're not alone. The German Historical Museum says it flatly: savings were wiped out. The savings of generations.", [F(c_wiped, 0), F(c_wiped, 1), F(c_wiped, 2)]),
 ("One man remembered his father's life insurance. A twenty-year policy, taken out in nineteen-oh-three.", [F(c_policy, 0), F(c_policy, 1), F(c_policy, 2)]),
 ("When it came due, his father cashed it in and bought a single loaf of bread.", [F(c_due, 0), F(c_due, 1), F(c_due, 2)]),
 ("It isn't only savers. It's anyone on a fixed income.", [F(c_fixed, 0), F(c_fixed, 1)]),
 ("Back in February a letter from Berlin said: in our house, where many old ladies live on small pensions, almost every week someone dies of exhaustion.", [F(c_letter, 0), F(c_letter, 1), F(c_letter, 2), F(c_letter, 3)]),
 ("October. Wholesale prices are doubling every three point seven days. That is the measured peak.", [F(c_oct, 0), F(c_oct, 1), F(c_oct, 2)]),
 ("Mid-October. A printer's wife in Berlin, Betty Scholem, writes to her son. A loaf is five hundred and forty million today. Tomorrow, she's sure, double.", [F(c_betty, 0), F(c_betty, 1), F(c_betty, 2), F(c_betty, 3)]),
 ("Eight days later she writes again. It's lucky, she says, we're in the business of printing money.", [F(c_lucky, 0), F(c_lucky, 1), F(c_lucky, 2)]),
 ("Then the bread price as it climbs. Nine hundred million. Two and a half billion. Five and a half billion.", [F(c_climb, 0), F(c_climb, 1), F(c_climb, 2), F(c_climb, 3)]),
 ("Two days earlier, as one history quotes him, the British ambassador does a sum. At sixty billion marks to the pound, that's about one mark for every second since the birth of Christ.", [F(c_amb, 0), F(c_amb, 1), F(c_amb, 2), F(c_amb, 3)]),
 ("By the twenty-seventh of October, a tram ride in Berlin that cost seventy marks in January costs one and a half billion.", [F(c_tramsc, 0), F(c_tramsc, 1), F(c_tramsc, 2)]),
 ("Farmers refuse to sell grain for paper marks. There are hunger protests, and looting, across the country.", [F(c_farm, 0), F(c_farm, 1), F(c_farm, 2)]),
 ("And the people who lent the government money to fight the war?", [F(c_lend, 0), F(c_lend, 1)]),
 ("Germany's whole war debt at home, a hundred and fifty-four billion marks, ends up worth about fifteen pfennigs in pre-war money. Fifteen hundredths of one mark.", [F(c_debt, 0), F(c_debt, 1), F(c_debt, 2), F(c_debt, 3)]),
 ("Quest three: failed.", [F(c_fail), F(qdone, 2, None, "sad", "grey", True)], "tick"),
]
UD = [
 ("Unless you read that last number from the other side.", [F(d_other, 0), F(d_other, 1)]),
 ("Somebody owed those hundred and fifty-four billion marks. The state.", [F(d_state, 0), F(d_state, 1)]),
 ("That's the hidden quest of nineteen twenty-three. Four: be the one who owes.", [F(hiddenq, 1, 2, None, True), F(hiddenq, 1, 2, HID, True)], "tick"),
 ("A Bavarian historical encyclopedia names who gained: the borrowers. The state, the entrepreneurs, the farmers.", [F(d_gain, 0), F(d_gain, 1), F(d_gain, 2)]),
 ("A loan taken out in gold-backed pre-war marks could be paid back with the same number of worthless ones.", [F(d_loan, 0), F(d_loan, 1), F(d_loan, 2)]),
 ("One story, as it's told: early in nineteen twenty-two a landowner in Pomerania buys the estate next door for four million marks, with a loan from a friendly banker.", [F(d_pom, 0), F(d_pom, 1), F(d_pom, 2), F(d_pom, 3)]),
 ("That autumn he pays it off by selling less than half the potatoes from one field.", [F(d_pot, 0), F(d_pot, 1), F(d_pot, 2)]),
 ("One economist wrote that in those years it became a rule of good management: contract as many debts as possible.", [F(d_rule, 0), F(d_rule, 1), F(d_rule, 2)]),
 ("The German Historical Museum counts the industrialist Hugo Stinness among the inflation's main profiteers. His group comprised more than fifteen hundred companies.", [F(d_stinnes, 0), F(d_stinnes, 1), F(d_stinnes, 2), F(d_stinnes, 3)]),
 ("Even here the win isn't clean. A law in nineteen twenty-five brings back a quarter of an old mortgage's value. And city landlords must take the rent of July nineteen fourteen as their base. What they collect is next to nothing.", [F(d_clean, 0), F(d_clean, 1), F(d_clean, 2), F(d_clean, 3), F(d_clean, 4), F(d_clean, 5)]),
 ("Add it up, as one study did: the inflation transferred immense sums from creditor to debtor. And you, with your savings book, were a creditor.", [F(d_sum, 0), F(d_sum, 1), F(d_sum, 2), F(d_sum, 3)]),
 ("November. On the thirteenth the official dollar rate is eight hundred and forty billion marks. On the fifteenth, two and a half trillion.", [F(d_nov, 0), F(d_nov, 1), F(d_nov, 2), F(d_nov, 3)]),
 ("The biggest banknotes of this inflation say one hundred trillion marks. This month, nearly one trade union member in four is out of work.", [F(d_big, 0), F(d_big, 1), F(d_big, 2), F(d_big, 3)]),
]
UE = [
 ("The artist Käthe Kollwitz writes down a story from the tram. A six-year-old looks out at the telegraph wires going up and down, and asks: Mother, is that the dollar?", [F(e_koll), F(e_tram), F(e_wires, 0), F(e_wires, 1)]),
 ("The same month, on the eighth and ninth, Adolf Hitler and his followers try to seize power in Bavaria, and fail.", [F(e_munich, 0), F(e_munich, 1), F(e_munich, 2)]),
 ("The writer Stefan Zweig said nothing made the German people so ripe for him as this inflation. But five years later, in the Reichstag election of nineteen twenty-eight, his party won two point six percent of the vote.", [F(e_zweig, 0), F(e_zweig, 1), F(e_vote, 0), F(e_vote, 1)]),
 ("The United States Holocaust Memorial Museum says what most contributed to the Nazi Party's success was Germany's economic collapse in the Great Depression. A different crisis, and a time of falling prices, not rising ones.", [F(e_museum, 0), F(e_museum, 1), F(e_two, 0), F(e_two, 1)]),
 ("On the fifteenth of November, two things happen. The central bank stops cashing the government's IOUs. That printing press is closed to the state.", [F(e_two15), F(e_iou), F(e_closed)]),
 ("And a new bank starts handing out a new money, with a fixed limit on how much can be issued. The Rentenmark. Small, ugly, grey-green notes, the civil servant's son remembered.", [F(e_newbank), F(e_limit), F(e_renten), F(e_ugly)]),
 ("On the twentieth the dollar is fixed at four point two trillion marks. One Rentenmark stands for one trillion.", [F(e_fix, 0), F(e_fix, 1), F(e_fix, 2)]),
 ("Which makes a dollar four Rentenmarks twenty. The same number as before the war, with twelve zeros crossed off.", [F(e_same, 0), F(e_same, 1), F(e_zeros)]),
 ("It's no overnight miracle. But on Christmas Day the British ambassador writes that the queues outside the butchers have disappeared.", [F(e_wait), F(e_amb), F(e_butcher)]),
 ("And your savings book? Ten thousand marks, at a trillion to one. One hundred-millionth of a single Rentenmark.", [F(e_book, 0), F(e_book, 1), F(e_book, 2)]),
 ("There's an epilogue. The nineteen twenty-five law gives savers something back too. For savings books there's a floor: an eighth.", [F(e_law, 0), F(e_law, 1), F(e_law, 2)]),
 ("For you, eventually, at least twelve hundred and fifty marks, at gold-mark value. An eighth of what you saved.", [F(e_you, 0), F(e_you, 1)]),
 ("So here's what happened to the money. It didn't vanish. It moved, from the people who had saved it to the people who owed it.", [F(e_moved, 0), F(e_moved, 1), F(e_moved, 2)]),
 ("Quest four: complete. Just not by you.", [F(finq), F(e_notyou)], "chime"),
 ("Keep the savings book. Under the nineteen twenty-five law, it's worth at least an eighth of what it says. The rest is the bill for somebody else's debt. And you paid it.", [F(e_keep, 0), F(e_keep, 1), F(e_keep, 2), F(e_keep, 3)]),
]
U = UA+UB+UC+UD+UE
CAPTION_FIX = [("Stinness", "Stinnes"), ("two hundred and fifty marks", "250 marks"), ("two hundred and one billion", "201 billion"), ("nineteen twenty-three", "1923"), ("nineteen twenty-two", "1922"), ("nineteen thirteen", "1913"), ("nineteen-oh-three", "1903"),
               ("nineteen twenty-five", "1925"), ("nineteen fourteen", "1914"), ("nineteen twenty-eight", "1928"), ("Ten thousand marks", "10,000 marks"), ("ten thousand", "10,000"), ("two thousand four hundred dollars", "2,400 dollars"), ("thirty-four thousand kilos", "34,000 kilos"),
               ("it buys forty", "it buys 40"), ("Forty kilos", "40 kilos"), ("seven kilos", "7 kilos"), ("six or seven grams", "6 or 7 grams"), ("fifty million marks", "50 million marks"), ("six thousand marks", "6,000 marks"), ("twelve thousand", "12,000"), ("pay six thousand", "pay 6,000"),
               ("sixty-nine thousand marks", "69,000 marks"), ("twenty trillion marks", "20 trillion marks"), ("forty-six", "46"), ("one-million-mark", "1-million-mark"), ("Ten francs", "10 francs"), ("ninety Canadian cents", "90 Canadian cents"), ("six hundred and seventy marks", "670 marks"),
               ("five thousand eight hundred", "5,800"), ("three point seven days", "3.7 days"), ("five hundred and forty million", "540 million"), ("Nine hundred million", "900 million"), ("Two and a half billion", "2.5 billion"), ("Five and a half billion", "5.5 billion"),
               ("sixty billion marks", "60 billion marks"), ("seventy marks", "70 marks"), ("one and a half billion", "1.5 billion"), ("a hundred and fifty-four billion marks", "154 billion marks"), ("hundred and fifty-four billion marks", "154 billion marks"), ("fifteen pfennigs", "15 pfennigs"),
               ("four million marks", "4 million marks"), ("fifteen hundred companies", "1,500 companies"), ("eight hundred and forty billion marks", "840 billion marks"), ("two and a half trillion", "2.5 trillion"), ("one hundred trillion marks", "100 trillion marks"),
               ("two point six percent", "2.6 percent"), ("four point two trillion marks", "4.2 trillion marks"), ("four marks twenty", "4 marks 20"), ("four Rentenmarks twenty", "4 Rentenmarks 20"), ("twelve zeros", "12 zeros"), ("twelve hundred and fifty marks", "1,250 marks"),
               ("three hundred and fifty thousand marks", "350,000 marks"), ("seven thousand six hundred", "7,600"), ("twenty-year policy", "20-year policy")]
