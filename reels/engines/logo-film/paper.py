"""Paper theatre for logo film v3: cut-paper sets with real shadows, moved on twos like stop motion (15 poses a second).
python paper.py <drama|melo|comedy|history|family|kids|book> <fonts> <out> [poses 0,1,..] [scale%] [samples]"""
import math, random, sys
from pathlib import Path
import bpy
from mathutils import Vector
ARG = sys.argv; F = Path(ARG[2]).resolve(); shot = ARG[1]
_src = (Path(__file__).resolve().parent / "objects.py").read_text().split("\ndef decal(")[0]     # shared helpers: mat, box, scene, RED
sys.argv = [ARG[0], shot, ARG[2], ARG[3]] + ARG[4:]; exec(compile(_src, "objects.py", "exec"))
def aim(o, target): o.rotation_euler = (Vector(target) - o.location).to_track_quat("-Z", "Y").to_euler()
def area(power, loc, size, target=(0, 0, 0)):
    d = bpy.data.lights.new("a", "AREA"); d.energy = power; d.size = size; o = bpy.data.objects.new("a", d); S.collection.objects.link(o); o.location = loc; aim(o, target); return o
def world(v): w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (v, v, v, 1)
FR = Path(__file__).resolve().parent.parent / "fonts"
WHITE, BLACK, GREY, REDP = (mat(n, c, .92, .35, 260, .15) for n, c in (("w", (.84, .84, .82)), ("k", (.012, .012, .012)), ("g", (.33, .33, .33)), ("r", RED)))
REDW = mat("rw", tuple(c * .72 for c in RED), .92, .35, 260, .15)       # wall red: lands on #D90429 under the key light
X = lambda px: (px - 540) / 1000
Z = lambda py: (960 - py) / 1000
def empty(px=540, py=960, y=0., parent=None):
    o = bpy.data.objects.new("e", None); S.collection.objects.link(o); o.location = (X(px), y, Z(py)); o.parent = parent; return o
def cut(rings, y, m, parent=None, org=(540, 960), t=.010):
    """A sheet cut along pixel outlines (later rings are holes), standing at depth y and turning around org."""
    cu = bpy.data.curves.new("c", "CURVE"); cu.dimensions = "2D"; cu.fill_mode = "BOTH"; cu.extrude = t / 2; cu.bevel_depth = .0012
    for r in rings:
        s = cu.splines.new("POLY"); s.points.add(len(r) - 1); s.use_cyclic_u = True
        for p, (a, b) in zip(s.points, r): p.co = ((a - org[0]) / 1000, (org[1] - b) / 1000, 0, 1)
    o = bpy.data.objects.new("c", cu); S.collection.objects.link(o); cu.materials.append(m); o.rotation_mode = "XYZ"
    h = empty(*org, y, parent) if parent is None else empty(540, 960, y, parent)
    if parent is not None: h.location = ((org[0] - 540) / 1000 - 0, y, (960 - org[1]) / 1000)
    o.parent = h; o.rotation_euler = (math.pi / 2, 0, 0); return h
def ring(cx, cy, r, n=72, ry=None): return [(cx + r * math.cos(i / n * 6.28318), cy + (ry or r) * math.sin(i / n * 6.28318)) for i in range(n)]
def rect(a, b, c, d): return [(a, b), (c, b), (c, d), (a, d)]
def word(t, font, width, px, base, y, m, thick=.05, track=0, sy=1.):
    """Standing letters, one object each, fitted to width in pixels. Returns the letter handles, left to right."""
    f = bpy.data.fonts.load(str(font)); from PIL import ImageFont
    pf = ImageFont.truetype(str(font), 1000); adv = [pf.getlength(c) + track for c in t]; tot = sum(adv) - track; k = width / tot; x = px - width / 2; out = []
    # Blender's text size is not the em of every font, so measure the first letter and correct
    probe = bpy.data.curves.new("p", "FONT"); probe.font = f; probe.body = t[0]; po = bpy.data.objects.new("p", probe); S.collection.objects.link(po); bpy.context.view_layer.update()
    b = pf.getbbox(t[0]); fix = ((b[3] - b[1]) / 1000) / max(1e-6, po.dimensions.y); bpy.data.objects.remove(po)
    for c, a in zip(t, adv):
        cu = bpy.data.curves.new("t", "FONT"); cu.font = f; cu.body = c; cu.size = k * fix; cu.extrude = thick / 2; cu.bevel_depth = .002; cu.materials.append(m)
        o = bpy.data.objects.new("t", cu); S.collection.objects.link(o); h = empty(x + (a - track) * k / 2, base, y); o.parent = h; o.rotation_euler = (math.pi / 2, 0, 0); o.location = (-(a - track) * k / 2000, 0, 0); o.scale = (1, sy, 1); x += a * k; out.append(h)
    return out
def set_(bg, floor=None, light=1.):
    box((6, .02, 6), (0, .62, 0), bg, 0)["fix"] = 1; world(.10 * light)
    area(185 * light, (-1.9, -2.3, 2.6), .35, (0, .2, 0)); area(38 * light, (2.6, -3, .6), 2.2)
def back(t, s=1.9): t = max(0, min(1, t)) - 1; return t * t * ((s + 1) * t + s) + 1
def out(t, p=3): return 1 - (1 - max(0, min(1, t))) ** p
def io(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
rot = lambda h, deg: setattr(h, "rotation_euler", (0, -math.radians(deg), 0))         # turn in the picture plane, clockwise is negative
def grow(h, s): s = max(.001, s); h.scale = (s, s, s)
cam = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", cam); S.collection.objects.link(co); S.camera = co; cam.sensor_fit = "VERTICAL"; cam.angle = 2 * math.atan(.96 / 4.2); T = 15
def drift(t, a=1): co.location = (.55 * a * (1 - 2 * t), -4.2 + .25 * (1 - out(t)), .22 - .15 * t); aim(co, (0, .1, 0))

GP = None
def poster(top, bottom, m1, m2=None, y1=.575, y2=.575, w=930, y_top=235, y_bot=1535):
    """Two giant lines cut from flat paper on the wall: the first hangs from y_top, the second stands on y_bot. Screen pixels."""
    from PIL import ImageFont
    out_ = []
    def lit(m):                                        # the type keeps its colour where a shadow crosses it
        k = m.copy(); b = k.node_tree.nodes["Principled BSDF"]; b.inputs["Emission Color"].default_value = b.inputs["Base Color"].default_value; b.inputs["Emission Strength"].default_value = .42; return k
    for t, m, y, up in ((top, m1, y1, 1), (bottom, m2 or m1, y2, 0)):
        if not t: continue
        pf = ImageFont.truetype(str(F / "XB.otf"), 1000); cap = -pf.getbbox("Մ", anchor="ls")[1]; size = w / pf.getlength(t); base = y_top + cap * size if up else y_bot; k = (4.2 + y) / 4.2
        L = word(t, F / "XB.otf", w * k, 540, 960 + (base - 960) * k, y, lit(m), .012)
        for h in L: h["fix"] = 1
        out_.append(L)
    return out_
def settle(LL, t, d=.16):                              # the lines slide in from the two sides and stop
    for j, L in enumerate(LL):
        for h in L: h.location.x = h["x"] + (-1 if j % 2 == 0 else 1) * 1.3 * (1 - out(t / d, 4))

if shot == "drama":                                    # the crack that splits the house goes on through the word
    set_(BLACK); zig = [(540, 300), (566, 470), (512, 560), (572, 680), (510, 800), (560, 930), (528, 1130)]; H = []
    for s in (-1, 1):
        e = empty(540, 1130, 0); H.append((s, e)); side = 250 if s < 0 else 830
        L = [p for p in zig if p[1] >= 620] ; top = [(541, 620)]
        cut([[(side, 620)] + [(545, 620)] + [p for p in zig if p[1] > 620] + [(side, 1130)]] + [rect(*(q for q in ((320, 740, 440, 890) if s < 0 else (640, 740, 760, 890))))], .10, WHITE, e, (540, 1130)).location = (0, .10, 0)
        r = cut([[(540, 300)] + [p for p in zig if 300 < p[1] < 640] + [(545, 640), (side - s * -90, 640)]], .02, REDP, e, (540, 1130)); r.location = (0, .0, 0)
        for a, b in ([((372, 740, 388, 890), (320, 807, 440, 823))] if s < 0 else [((692, 740, 708, 890), (640, 807, 760, 823))]):
            cut([rect(*a)], 0, WHITE, e, (540, 1130)).location = (0, .10, 0); cut([rect(*b)], 0, WHITE, e, (540, 1130)).location = (0, .10, 0)
    W_ = poster("ԴՐԱ", "ՄԱ", WHITE); GP = (.92, 715, 850, 0)
    def step(t):
        g = back((t - .25) / .5) if t > .25 else 0
        for s, e in H: rot(e, -s * 6 * g); e.location.x = s * .03 * g
        settle(W_, t); drift(t, .6)
elif shot == "melo":                                   # a love letter: the flap is the triangle
    set_(REDW); e = empty(540, 900, 0)
    cut([rect(170, 640, 910, 1140)], .16, WHITE, e, (540, 900)).location = (0, .16, 0)
    let = cut([rect(230, 640, 850, 1100)], .1, WHITE, e, (540, 1100)); lines = [cut([rect(290, 690 + i * 48, (790, 740, 770, 600)[i], 700 + i * 48)], 0, BLACK, let, (540, 960)) for i in range(4)]
    for i, l in enumerate(lines): l.location = (0, -.008, .14)
    cut([[(170, 660), (540, 930), (910, 660), (910, 1140), (170, 1140)]], .04, WHITE, e, (540, 900)).location = (0, .03, 0)
    flap = cut([[(170, 640), (910, 640), (540, 930)]], .0, REDP, e, (540, 640)); flap.location = (0, .0, .26)
    hearts = [cut([[(x + s * 16 * math.sin(a) ** 3, y - s * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in [k / 40 * 6.28318 for k in range(40)]]], -.05 - i * .02, (WHITE, BLACK)[i % 2], None, (x, y)) for i, (x, y, s) in enumerate(((330, 430, 3.4), (560, 330, 5), (770, 450, 3), (450, 520, 2.2), (690, 540, 2.4)))]
    W_ = poster("ՄԵԼՈ", "ԴՐԱՄԱ", WHITE); GP = (.92, 890, 1020, 0)
    def step(t):
        a = out((t - .05) / .35); flap.rotation_euler = (math.radians(-172 * a), 0, 0); let.location = (0, .1, -.2 + .30 * back((t - .3) / .35)); rot(e, 3 * math.sin(t * 5))
        for i, h in enumerate(hearts): q = back((t - .42 - i * .05) / .3); grow(h, q); h.location.z = h["z"] + .05 * math.sin(t * 6 + i) - .3 * (1 - max(0, min(1, q)))
        settle(W_, t); drift(t, -.6)
elif shot == "comedy":                                 # the clown; the letters cannot stand still
    set_(WHITE, light=.8); e = empty(540, 1150, 0)
    for d in (-1, 1):
        for j, (x, y, r) in enumerate(((215, 700, 82), (270, 800, 92), (225, 900, 78))): cut([ring(540 + d * x, y, r)], .12, REDP, e, (540, 1150)).location = (0, .115 + .014 * j, 0)
    cl = [cut([ring(540, 800, 235)], .06, WHITE, e, (540, 1150)), cut([ring(540, 800, 250)], .09, BLACK, e, (540, 1150))]
    parts = [[rect(434, 700, 450, 800)], [rect(392, 742, 492, 758)], [rect(630, 700, 646, 800)], [rect(588, 742, 688, 758)], [[(400 + i * 7, 880 + 95 * math.sin(i / 40 * math.pi)) for i in range(41)] + [(680 - i * 7, 880 + 62 * math.sin(i / 40 * math.pi)) for i in range(41)]]]
    pk = [cut(p, 0, BLACK, e, (540, 1150)) for p in parts]; nose = cut([ring(540, 835, 54)], 0, REDP, e, (540, 835)); hat = empty(540, 620, 0, e); hat.location = (0, 0, .53)
    hh = [cut([[(540, 200), (365, 640), (715, 640)]], 0, REDP, hat, (540, 620)), cut([ring(540, 205, 54)], 0, BLACK, hat, (540, 620))] + [cut([ring(*q, 25)], 0, WHITE, hat, (540, 620)) for q in ((505, 480), (595, 560), (545, 370))]
    for i, h in enumerate(hh): h.location = (0, (.03, .0, .015, .015, .015)[i], 0)
    for h, y in zip(cl, (.06, .09)): h.location = (0, y, 0)
    for h in pk: h.location = (0, .048, 0)
    nose.location = (0, .01, .315)
    W_ = poster("ԿՈՄԵ", "ԴԻԱ", BLACK); GP = (.92, 650, 850, 0)
    def step(t):
        k = math.sin(t * 19); rot(e, 6 * k); rot(hat, -9 * math.sin(t * 19 - .9)); hat.location.z = .53 + .10 * max(0, math.sin((t - .45) / .3 * math.pi)) * (.45 < t < .75); grow(nose, 1 + .35 * max(0, math.sin(t * 19)))
        settle(W_, t); drift(t, .6)
elif shot == "history":                                # two peaks behind ridges, a sun, a church on the ridge
    set_(BLACK); sun = cut([ring(300, 420, 105)], .5, WHITE, None, (300, 420))
    m2 = cut([[(800, 560), (640, 1000), (1000, 1000)]], .42, GREY, None, (800, 1000)); m1 = cut([[(450, 330), (60, 1040), (880, 1040)]], .34, REDP, None, (450, 1040))
    cap = cut([[(450, 330), (350, 512), (402, 486), (446, 540), (498, 476), (556, 515)]], .32, WHITE, None, (450, 1040)); rs = random.Random(3); RI = []
    for j, (m, y, b) in enumerate(((GREY, .22, 930), (WHITE, .12, 1010), (BLACK, .03, 1090))):
        RI.append(cut([[(-300, 2600)] + [(-300 + i * 60, b + 38 * math.sin(i * (.5 + .13 * j) + j * 2) + rs.uniform(-9, 9)) for i in range(29)] + [(1380, 2600)]], y, m, None, (540, 1400)))
    ch = empty(700, 1010, .10); q = [[(660, 1035), (660, 930), (740, 930), (740, 1035)]], [[(648, 932), (700, 880), (752, 932)]], [[(682, 890), (682, 840), (718, 840), (718, 890)]], [[(672, 842), (700, 775), (728, 842)]], [rect(697, 735, 703, 780)], [rect(686, 748, 714, 754)]
    for p in q: h = cut(p, 0, BLACK, ch, (700, 1010)); h.location = (0, 0, 0)
    W_ = poster("ՊԱՏ", "ՄԱԿԱՆ", WHITE, None, .59, -.02); GP = (1, 960, 1130, 0)
    def step(t):
        for h, a in ((m1, 0), (cap, 0), (m2, .12)): h.location.z = h["z"] - .9 * (1 - back((t - a) / .4, 1.1))
        for i, h in enumerate(RI): h.location.z = h["z"] - .55 * (1 - out((t - .08 * i) / .35))
        ch.location.z = ch["z"] - .5 * (1 - back((t - .3) / .3)); sun.location.z = sun["z"] - .5 * (1 - out((t - .15) / .8)); settle(W_, t); drift(t, -.6)
elif shot == "family":                                 # one lamp, one table, everybody home
    set_(REDW); e = empty(540, 1170, 0)
    house = [(540, 280), (930, 620), (930, 1170), (150, 1170), (150, 620)]; inn = [(540, 360), (865, 645), (865, 1110), (215, 1110), (215, 645)]
    cut([house], .3, BLACK, None, (540, 960)); cut([house, inn], .06, WHITE, None, (540, 960)); cut([rect(300, 985, 780, 1010), ], -.0, WHITE, None, (540, 960)); cut([rect(350, 1005, 372, 1115)], .02, WHITE, None, (540, 960)); cut([rect(708, 1005, 730, 1115)], .02, WHITE, None, (540, 960))
    P = []
    for x, hd, r, sh in ((370, 800, 52, 78), (710, 790, 54, 84), (480, 885, 36, 52), (600, 868, 40, 56)):
        p = empty(x, 1010, .16); a = cut([ring(x, hd, r)], 0, WHITE, p, (x, 1010)); b = cut([[(x + sh * math.cos(k / 30 * math.pi), hd + r + 14 + sh - sh * math.sin(k / 30 * math.pi)) for k in range(31)] + [(x - sh, 1010), (x + sh, 1010)]], 0, WHITE, p, (x, 1010)); a.location = b.location = (0, 0, 0); P.append(p)
    lamp = empty(540, 370, .1); l1 = cut([rect(537, 370, 543, 570)], 0, WHITE, lamp, (540, 370)); l2 = cut([[(540, 545), (430, 690), (650, 690)]], 0, REDP, lamp, (540, 370)); l1.location = l2.location = (0, 0, 0)
    d = bpy.data.lights.new("p", "POINT"); d.energy = 3.2; d.shadow_soft_size = .03; po = bpy.data.objects.new("p", d); S.collection.objects.link(po); po.parent = lamp; po.location = (0, -.03, -.36)
    W_ = poster("ԸՆՏԱ", "ՆԵԿԱՆ", WHITE); GP = (.98, 725, 880, 0)
    def step(t):
        rot(lamp, 13 * math.cos(t * 9) * (1 - t * .6))
        for i, p in enumerate(P): grow(p, back((t - .02 - i * .1) / .28)); rot(p, 4 * math.sin(t * 11 + i * 2))
        d.energy = 3.2 * (t > .04); settle(W_, t); drift(t, .6)
else:
    pass
if shot == "kids":                                     # a paper sea
    set_(WHITE, light=.85); W = []
    for j, (m, y, b) in enumerate(((GREY, .34, 900), (REDP, .22, 985), (GREY, .02, 1075), (BLACK, -.06, 1165))):
        W.append(cut([[(-500, 2600)] + [(-500 + i * 13, b - 34 * abs(math.sin(i * 13 / 150 * math.pi))) for i in range(160)] + [(1580, 2600)]], y, m, None, (540, 960)))
    bo = empty(540, 960, .11); q = [([[(560, 330), (560, 830), (850, 830)]], REDP), ([[(525, 440), (525, 830), (300, 830)]], BLACK), ([[(235, 860), (845, 860), (745, 1010), (335, 1010)]], BLACK), ([rect(538, 300, 548, 865)], BLACK)]
    for p, m in q: cut(p, 0, m, bo, (540, 960)).location = (0, 0, 0)
    C = []
    for x, y, s, dp in ((150, 560, 1., .3), (930, 520, 1.15, .2), (820, 660, .7, .4)):
        c = empty(x, y - 500, dp); cut([rect(x - 1.5, y - 600, x + 1.5, y)], 0, BLACK, c, (x, y - 500)).location = (0, 0, 0)
        for k, (dx, dy, r) in enumerate(((-60, 10, 42), (0, -14, 60), (62, 8, 46))): cut([ring(x + dx * s, y + dy * s, r * s)], 0, WHITE, c, (x, y - 500)).location = (0, -.014 * k, 0)
        C.append(c)
    W_ = poster("ՄԱՆ", "ԿԱԿԱՆ", REDP, WHITE, .59, -.10); GP = (1, 960, 1100, 0)
    def step(t):
        for j, h in enumerate(W): h.location.x = (.16 * math.sin(t * 5 + j * 2)); h.location.z = h["z"] + .02 * math.sin(t * 8 + j)
        rot(bo, 7 * math.sin(t * 7)); bo.location.z = bo["z"] + .035 * math.sin(t * 10); bo.location.x = -.25 + .3 * t
        for j, c in enumerate(C): rot(c, 4 * math.sin(t * 5 + j * 2))
        settle(W_, t); drift(t, -.6)
elif shot == "book":                                   # a pop-up book: open it and the story stands up
    T = 30; box((30, 30, .02), (0, 6, -.70), BLACK, 0); box((40, .1, 40), (0, 14, 0), BLACK, 0); world(.05); area(230, (-1.8, -2.2, 3.4), .35, (0, 0, -.5)); area(50, (3, -3, 1.5), 2)
    base = empty(540, 960, 0); base.location = (0, -.05, -.665)
    def flat(w, h, m, x0, z, parent, th=.016):
        o = box((w, h, th), (x0 + w / 2, 0, z), m, .003); o.parent = parent; return o
    L_, R_ = (bpy.data.objects.new("hinge", None) for _ in "ab")
    for h in (L_, R_): S.collection.objects.link(h); h.parent = base
    for k, h in ((-1, L_), (1, R_)):
        flat(.56, 1.02, REDP, 0 if k > 0 else -.56, -.004, h); [flat(.53 - i * .004, .97, WHITE, 0 if k > 0 else -.53 + i * .004, .012 + i * .007, h, .006) for i in range(5)]
    pops = []
    def pop(rings, y, m, org=(540, 1100)):
        h = cut(rings, 0, m, base, org); h.location = (0, y, .045); pops.append(h); return h
    pop([ring(760, 480, 62)], .40, WHITE); pop([[(700, 560), (520, 1100), (900, 1100)]], .36, GREY); pop([[(480, 380), (150, 1100), (830, 1100)]], .30, REDP); pop([[(480, 380), (398, 559), (440, 535), (478, 585), (522, 527), (570, 571)]], .285, WHITE)
    pop([[(80, 1100), (80, 960)] + [(80 + i * 23, 950 + 34 * math.sin(i * .6)) for i in range(41)] + [(1000, 1100)]], .19, BLACK)
    pop([[(700, 1100), (700, 900), (780, 830), (860, 900), (860, 1100)], rect(755, 950, 805, 1010)], .10, WHITE); pop([[(230, 700), (130, 960), (330, 960)], ], .09, WHITE); pop([rect(220, 960, 240, 1100)], .09, WHITE)
    rnd = random.Random(2)
    def step(t):
        a = io(t / .38); L_.rotation_euler = (0, math.radians(172 * (1 - a)), 0); R_.rotation_euler = (0, 0, 0)
        for i, h in enumerate(pops): q = back((t - .24 - i * .02) / .3, 1.4); h.rotation_euler = (math.radians(-88 * (1 - q)), 0, 0); grow(h, .02 + .98 * max(0, min(1, (t - .2) / .12)))
        g = out(t); co.location = (.7 * (1 - g) - .12, -3.0 - .35 * g, 1.75 - .75 * g); aim(co, (0, 0, -.20 - .1 * (1 - g))); cam.angle = math.radians(34)
for o in S.objects:
    if o.type == "EMPTY": o["x"], o["z"] = o.location.x, o.location.z
if GP:                                                 # the whole set moved and scaled as one: scale, old centre y, new centre y, shift x
    G_ = bpy.data.objects.new("G", None); S.collection.objects.link(G_); G_.scale = (GP[0],) * 3; G_.location = (GP[3] / 1000, 0, Z(GP[2]) - GP[0] * Z(GP[1]))
    for o in list(S.objects):
        if o.parent is None and o is not G_ and o.type not in ("LIGHT", "CAMERA") and not o.get("fix"): o.parent = G_
R = S.render; R.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = samples; S.cycles.use_denoising = True; S.cycles.max_bounces = 3; S.cycles.diffuse_bounces = 2; S.cycles.glossy_bounces = 1; S.cycles.use_adaptive_sampling = True
R.resolution_x, R.resolution_y, R.resolution_percentage = 1080, 1920, scale; R.use_persistent_data = True; S.view_settings.view_transform = "Standard"; R.image_settings.file_format = "PNG"; R.image_settings.color_mode = "RGB"
for f in (frames if len(ARG) > 4 else range(T)):
    step(f / (T - 1)); R.filepath = str(OUT / f"{shot}-{f:02d}.png"); bpy.ops.render.render(write_still=True)
