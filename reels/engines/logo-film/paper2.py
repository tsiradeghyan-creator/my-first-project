"""More paper theatre for logo film v4. python paper2.py <window|duo|strings|domino|tower> <fonts> <out> [poses] [scale%] [samples]
Poses: window 15, duo 15, strings 23, domino 23, tower 23. Helpers and render loop come from paper.py."""
from pathlib import Path
_p = (Path(__file__).resolve().parent / "paper.py").read_text(); _h, _r = _p.split('\nif shot == "drama"', 1); _t = "\nfor o in S.objects:\n    if o.type" + _r.split("\nfor o in S.objects:\n    if o.type", 1)[1]
exec(compile(_h, "paper.py", "exec"))
def pill(x, y0, y1, r): return [(x + r * math.cos(a), y0 + r + r * math.sin(a)) for a in [math.pi + k / 24 * math.pi for k in range(25)]] + [(x + r, y1), (x - r, y1)]
def at0(h, y=0.): h.location = (0, y, 0); return h
def seg(m, w=3):                                       # a string between two moving points
    h = cut([rect(540 - w / 2, 0, 540 + w / 2, 1000)], 0, m, None, (540, 0)); h.scale = (1, 1, 1); return h
def span(h, p, q, y): dx, dz = q[0] - p[0], q[1] - p[1]; h.location = (p[0], y, p[1]); h.rotation_euler = (0, math.atan2(-dx, -dz), 0); h.scale = (1, 1, math.hypot(dx, dz))

if shot == "window":                                   # Yerevan, 2016: one lit window in a tuff house, somebody writes
    set_(BLACK, light=.30); cut([ring(735, 235, 60)], .56, WHITE, None, (540, 960))
    cut([[(-200, 760), (250, 330), (330, 210), (400, 250), (560, 420), (700, 400), (800, 300), (1300, 760), (1300, 2600), (-200, 2600)]], .5, GREY, None, (540, 960)); wx, wy = 540, 905
    def arch(cx, y0, w, h): return [(cx - w / 2, y0 + h), (cx - w / 2, y0 + w / 2)] + [(cx - w / 2 * math.cos(k / 18 * math.pi), y0 + w / 2 - w / 2 * math.sin(k / 18 * math.pi)) for k in range(1, 18)] + [(cx + w / 2, y0 + w / 2), (cx + w / 2, y0 + h)]
    WN = [(x, y) for y in (560, 905 - 125, 1000, 1220, 1440) for x in (240, 540, 840)]
    cut([[(90, 480), (990, 480), (990, 2600), (90, 2600)]] + [arch(x, y, 190, 178 if y != 780 else 178) for x, y in WN], .10, REDW, None, (540, 960), .05); cut([rect(60, 450, 1020, 486)], .07, REDP, None, (540, 960), .06); cut([rect(90, 480, 990, 2600)], .34, BLACK, None, (540, 960))
    for x, y in WN: cut([rect(x - 108, y + 178, x + 108, y + 192)], .05, REDP, None, (540, 960), .05); (x, y) != (540, 780) and [cut([rect(x - 3, y, x + 3, y + 178)], .14, BLACK, None, (540, 960)), cut([rect(x - 95, y + 80, x + 95, y + 86)], .14, BLACK, None, (540, 960))]
    cut([rect(430, 770, 650, 970)], .30, WHITE, None, (540, 960)); q = lambda pts, m, y: cut([pts], y, m, None, (540, 960))
    q(rect(452, 930, 640, 938), BLACK, .19); q([(478, 958), (478, 906), (492, 886), (522, 884), (540, 900), (566, 922), (562, 931), (532, 922), (528, 958)], BLACK, .20); q(ring(506, 862, 19), BLACK, .20); q(ring(489, 850, 11), BLACK, .205)
    pen = empty(564, 926, .18); at0(cut([[(562, 926), (566, 926), (578, 898), (573, 896)]], 0, REDP, pen, (564, 926))); q(rect(610, 880, 613, 931), BLACK, .19); q([(611, 846), (590, 884), (633, 884)], REDP, .18); pg = [q([(556 + i, 930 - i * 4), (596 + i, 930 - i * 4), (596 + i, 927 - i * 4), (556 + i, 927 - i * 4)], WHITE, .185) for i in range(4)]
    d = bpy.data.lights.new("p", "POINT"); d.shadow_soft_size = .02; po = bpy.data.objects.new("p", d); S.collection.objects.link(po); po.location = (.07, .22, .065)
    def step(t):
        d.energy = (0 if t < .10 else .25 if t < .16 else .02 if t < .22 else 1.15); pen.location.x = pen["x"] + .012 * math.sin(t * 40); pen.location.z = pen["z"] + .004 * math.cos(t * 55)
        for i, h in enumerate(pg): grow(h, 1 if t > .3 + i * .16 else .001)
        g = io((t - .12) / .88); co.location = (.25 * (1 - g), -4.2 + 2.45 * g, .05 + .04 * g); aim(co, (0, .1, .0 + .075 * g))
elif shot == "duo":                                    # Ani writes, Tigran produces
    set_(WHITE, light=.9); LH, RH = empty(-60, 700, 0), empty(1140, 1180, 0)
    def fist(h, org, x, y, s):                         # four fingers and a thumb closed round something
        at0(cut([[(x - 62, y - 84), (x + 62, y - 84), (x + 70, y + 84), (x - 62, y + 84)]], 0, WHITE, h, org, .02), .02)
        for i in range(4): at0(cut([[(b, a) for a, b in pill(y - 63 + i * 42, x - 74, x + 40, 20)] + [(x + 58, y - 43 + i * 42), (x + 58, y - 83 + i * 42)]] if s < 0 else [[(2 * x - b, a) for a, b in pill(y - 63 + i * 42, x - 74, x + 40, 20)] + [(x - 58, y - 43 + i * 42), (x - 58, y - 83 + i * 42)]], 0, WHITE, h, org, .02), -.055 - .002 * i)
    a = (-60, 700); at0(cut([[(-700, 610), (230, 590), (230, 810), (-700, 850)]], 0, BLACK, LH, a, .03), .0); at0(cut([rect(214, 582, 262, 818)], 0, REDP, LH, a, .03), -.02); fist(LH, a, 325, 700, 1)
    pn = empty(540, 960, 0, LH); pn.location = ((325 + 60) / 1000, -.02, 0); P_ = lambda pts, m, y: at0(cut([pts], 0, m, pn, (325, 700), .02), y); P_(rect(302, 440, 348, 960), REDP, 0); P_(rect(318, 440, 332, 960), BLACK, -.014); P_([(302, 960), (348, 960), (325, 1050)], WHITE, 0); P_([(314, 1010), (336, 1010), (325, 1052)], BLACK, -.014); P_(rect(302, 410, 348, 442), GREY, 0); rot(pn, 24)
    b = (1140, 1180); at0(cut([[(1700, 1080), (900, 1075), (900, 1290), (1700, 1330)]], 0, REDP, RH, b, .03)); at0(cut([rect(868, 1067, 916, 1298)], 0, BLACK, RH, b, .03), -.02); fist(RH, b, 800, 1180, -1)
    sl = empty(540, 960, 0, RH); sl.location = ((740 - 1140) / 1000, .0, 0); K_ = lambda pts, m, y: at0(cut([pts], 0, m, sl, (740, 1180), .02), y); K_(rect(520, 890, 905, 1215), BLACK, 0)
    for yy in (960, 1035): K_(rect(540, yy, 885, yy + 4), WHITE, -.013)
    ar = empty(540, 960, 0, sl); ar.location = ((520 - 740) / 1000, 0, (1180 - 890) / 1000); at0(cut([rect(520, 826, 905, 884)], 0, BLACK, ar, (520, 890), .02))
    for i in range(5): at0(cut([[(540 + i * 76, 884), (574 + i * 76, 826), (608 + i * 76, 826), (574 + i * 76, 884)]], 0, WHITE, ar, (520, 890), .005), -.014)
    W1 = word("Անի", F / "SerifXC.ttf", 420, 790, 520, -.10, BLACK); W2 = word("Տիգրան", F / "SerifXC.ttf", 640, 385, 1540, -.10, REDP)
    def step(t):
        LH.location.x = LH["x"] - 1.0 * (1 - back(t / .28, 1.1)) + .018 * math.sin(t * 26) * (t > .28); LH.location.z = LH["z"] + .014 * math.cos(t * 31) * (t > .28); RH.location.x = RH["x"] + 1.0 * (1 - back((t - .12) / .28, 1.1)); rot(RH, 2 * math.sin(t * 9))
        rot(ar, 30 * (1 - io((t - .60) / .10)) if t < .72 else 5 * math.exp(-(t - .72) * 14))
        for L, z0 in ((W1, .06), (W2, .22)):
            for i, h in enumerate(L): h.location.z = h["z"] - .4 * (1 - back((t - z0 - i * .025) / .22)); grow(h, max(.001, min(1, (t - z0 - i * .025) / .08)))
        drift(t, .7)
elif shot == "strings":                                # the writer's pencil is the bar that moves the characters
    T = 23; set_(WHITE, light=.85); pc = empty(540, 430, .0)
    for q, m, y in (([[(170, 385), (790, 385), (790, 475), (170, 475)]], REDP, 0), ([rect(170, 414, 790, 446)], BLACK, -.013), ([[(790, 385), (905, 430), (790, 475)]], WHITE, 0), ([[(872, 417), (905, 430), (872, 443)]], BLACK, -.013), ([rect(120, 385, 175, 475)], GREY, -.006), ([rect(75, 390, 125, 470)], BLACK, 0)): at0(cut(q, 0, m, pc, (540, 430)), y)
    PU = []
    for k, (px, m) in enumerate(((330, BLACK), (750, REDP))):
        b = empty(px, 860, .10); C = lambda q, mm, par, org, y=0.: at0(cut(q, 0, mm, par, org), y)
        C([ring(px, 760, 62)], WHITE if k else BLACK, b, (px, 860), -.02)
        if k == 0: C([rect(px - 72, 694, px + 72, 710), ], BLACK, b, (px, 860), -.035); C([rect(px - 46, 628, px + 46, 706)], BLACK, b, (px, 860), -.03); C([rect(px - 66, 828, px + 66, 1040)], BLACK, b, (px, 860)); C([[(px - 26, 828), (px + 26, 828), (px, 905)]], WHITE, b, (px, 860), -.013); C([[(px - 9, 835), (px + 9, 835), (px + 13, 895), (px, 912), (px - 13, 895)]], REDP, b, (px, 860), -.026)
        else: C([[(px + 74 * math.cos(a), 748 + 74 * math.sin(a)) for a in [math.pi * (.93 + i / 20 * 1.14) for i in range(21)]] + [(px + 88, 880), (px + 50, 760), (px, 716), (px - 50, 760), (px - 88, 880)]], BLACK, b, (px, 860), -.033); C([[(px, 815), (px - 135, 1075), (px + 135, 1075)]], REDP, b, (px, 860))
        lim = []
        for s in (-1, 1):
            a = empty(540, 960, 0, b); a.location = (s * .058 if k == 0 else s * .028, .013, .015 if k == 0 else 0); C([pill(px, 860, 1035, 17)], m, a, (px, 877)); C([ring(px, 1040, 23)], WHITE if k == 0 else BLACK, a, (px, 877), -.012)
            l = empty(540, 960, 0, b); l.location = (s * .034, .02, -.17 if k == 0 else -.20); C([pill(px, 1020, 1235, 19)], BLACK, l, (px, 1035)); C([[(px - 20, 1235), (px + 20, 1235), (px + s * 58, 1262), (px - s * 20, 1262)]], REDP if k == 0 else BLACK, l, (px, 1035), -.01); lim.append((a, l, s))
        PU.append((b, lim, [seg(BLACK, 3) for _ in range(3)], k))
    W_ = word("Հերոսներ", F / "SerifXC.ttf", 860, 540, 1510, -.10, BLACK)
    def step(t):
        tl = 9 * math.sin(t * 9.5); rot(pc, tl); pc.location.z = pc["z"] + .02 * math.sin(t * 19); ca, sa = math.cos(math.radians(tl)), math.sin(math.radians(tl)); bar = lambda d: (d * ca, pc.location.z + d * sa - .03)
        for b, lim, st, k in PU:
            base = -.21 if k == 0 else .21; top = bar(base); ph = t * 9.5 + k * 2.2; b.location.x = b["x"] + .03 * math.sin(ph); b.location.z = b["z"] + (top[1] - (pc["z"] - .03)) * 1.1; rot(b, 6 * math.cos(ph)); wx, wz = b.location.x, b.location.z; hd = math.radians(6 * math.cos(ph)); span(st[0], top, (wx - math.sin(hd) * .20, wz + math.cos(hd) * .20), .07)
            for i, (a, l, s) in enumerate(lim):
                ang = s * (72 + 52 * math.sin(ph * 1 + (i + k) * math.pi)); rot(a, ang); rot(l, s * 9 + 26 * math.sin(ph + i * math.pi)); r = math.radians(ang) + hd; ax, az = a.location.x, a.location.z; sx, sz = wx + ax * math.cos(hd) - az * math.sin(hd), wz + ax * math.sin(hd) + az * math.cos(hd); span(st[1 + i], bar(base + s * .13), (sx + .165 * math.sin(r), sz - .165 * math.cos(r)), .085)
        for i, h in enumerate(W_): h.location.z = h["z"] - .3 * (1 - back((t - .04 - i * .018) / .22))
        drift(t, .8)
elif shot == "domino":                                 # one push: black tiles fall and leave a red road
    T = 23; box((30, 30, .02), (0, 0, -.01), WHITE, 0); world(.12); area(420, (-2.6, 1.6, 4.2), .4, (0, 0, 0)); area(60, (3, -3, 3), 2.5); n = 30; D_ = []
    def path(u): return (.40 * math.sin(u * math.pi * 2.1 + .25) * (1 + .15 * u), 1.32 - 2.42 * u)
    # equal steps along the curve
    Q = [path(i / 800) for i in range(801)]; cu = [0.]
    for a, b in zip(Q, Q[1:]): cu.append(cu[-1] + math.dist(a, b))
    for i in range(n):
        s = cu[-1] * i / (n - 1); j = min(799, next(k for k, v in enumerate(cu) if v >= s)); p, q = Q[j], Q[j + 1]; yaw = math.atan2(q[1] - p[1], q[0] - p[0]); r = bpy.data.objects.new("e", None); S.collection.objects.link(r); r.location = (*p, 0); r.rotation_euler = (0, 0, yaw)
        h = bpy.data.objects.new("e", None); S.collection.objects.link(h); h.parent = r; h.location = (.012, 0, 0); a = box((.024, .20, .36), (-.012, 0, .18), BLACK, .004); a.parent = h; k = box((.004, .184, .344), (-.026, 0, .18), REDP, .001); k.parent = h; D_.append(h)
    gap = cu[-1] / (n - 1); stop = math.degrees(math.acos(min(1, .024 / gap * 1.05)))
    def step(t):
        g = -.02 + t * 1.12
        for i, h in enumerate(D_): u = max(0, (g - i / n * .86) / .16); fin = 88 if i == n - 1 else 76; h.rotation_euler = (0, math.radians(min(fin, fin * min(1, u) ** 1.8)), 0)
        q = io(t); co.location = (.0, -2.7 - .25 * q, 3.7 - .1 * q); aim(co, (0, -.22, 0)); cam.angle = math.radians(43)
elif shot == "tower":                                  # 80 000 sheets are about eight metres of paper; the man is 1.75 m
    T = 23; set_(BLACK); rs = random.Random(8); n = 56; hh = 1.15 / n; SL = []; box((6, 3, .02), (0, 0, -.625), BLACK, 0)
    for i in range(n): o = box((.40 + rs.uniform(-.012, .012), .30, hh * .93), (.10 + .012 * math.sin(i * .35) + rs.uniform(-.012, .012), .22, -.61 + hh * (i + .5)), WHITE, .0015, (0, 0, rs.uniform(-.10, .10))); SL.append((o, o.location.z))
    mk = 0.2516 / 640; M = lambda x, y: (540 - 330 + (x - 100) * mk * 1000, 1570 - (660 - y) * mk * 1000)       # man drawn on a 200 x 660 grid
    mn = empty(540, 960, .0); g_ = lambda pts: [[M(*p) for p in pts]]
    for q in (g_(ring(100, 72, 48)), g_([(52, 135), (148, 135), (160, 380), (40, 380)]), g_([(48, 375), (98, 375), (92, 655), (52, 655)]), g_([(102, 375), (152, 375), (148, 655), (108, 655)])): at0(cut(q, 0, REDP, mn, t=.02))
    arm = empty(540, 960, 0, mn); sx, sy = M(146, 150); arm.location = ((sx - 540) / 1000, -.012, (960 - sy) / 1000); at0(cut([[(sx - 7, sy), (sx + 7, sy), (sx + 7, sy + 92), (sx - 7, sy + 92)]], 0, REDP, arm, (sx, sy), .02)); fl = empty(640, 420, .22); at0(cut([[(640, 316), (580, 420), (700, 420)]], 0, REDP, fl, (640, 420), .05))
    def step(t):
        g = out(t / .72, 1.7) * (n + 6)
        for i, (o, z) in enumerate(SL): u = max(0, min(1, (g - i) / 5)); o.location.z = z + (1 - out(u)) * .5; o.hide_render = u <= 0
        rot(arm, 60 + 85 * io((t - .1) / .5)); q = back((t - .74) / .2, 2.4); grow(fl, q); fl.location.z = fl["z"] + .25 * (1 - min(1, q)); co.location = (.35 - .5 * t, -4.2, .05 + .1 * t); aim(co, (0, .1, 0))
exec(compile(_t, "paper.py", "exec"))
