"""More paper theatre for logo film v4. python paper2.py <face|strings|domino|tower|balance> <fonts> <out> [poses] [scale%] [samples]
Poses: face 15, strings 23, domino 23, tower 23, balance 15. Helpers and render loop come from paper.py."""
from pathlib import Path
_p = (Path(__file__).resolve().parent / "paper.py").read_text(); _h, _r = _p.split('\nif shot == "drama"', 1); _t = "\nfor o in S.objects:\n    if o.type" + _r.split("\nfor o in S.objects:\n    if o.type", 1)[1]
exec(compile(_h, "paper.py", "exec"))
def pill(x, y0, y1, r): return [(x + r * math.cos(a), y0 + r + r * math.sin(a)) for a in [math.pi + k / 24 * math.pi for k in range(25)]] + [(x + r, y1), (x - r, y1)]
def lens(cx, cy, w, h, n=30): return [(cx - w + 2 * w * i / n, cy - h * (1 - (2 * i / n - 1) ** 2)) for i in range(n + 1)] + [(cx + w - 2 * w * i / n, cy + h * .8 * (1 - (2 * i / n - 1) ** 2)) for i in range(1, n)]
def at0(h, y=0.): h.location = (0, y, 0); return h
def seg(m, w=3):                                       # a string between two moving points
    h = cut([rect(540 - w / 2, 0, 540 + w / 2, 1000)], 0, m, None, (540, 0)); h.scale = (1, 1, 1); return h
def span(h, p, q, y): dx, dz = q[0] - p[0], q[1] - p[1]; h.location = (p[0], y, p[1]); h.rotation_euler = (0, math.atan2(-dx, -dz), 0); h.scale = (1, 1, math.hypot(dx, dz))

if shot == "face":                                     # a face as big as the frame, a card over the nose, a finger on the lips
    set_(BLACK); fc = empty(540, 960, .20); at0(cut([ring(540, 820, 600, 90, 900)], 0, REDP, fc))
    for s in (-1, 1):
        for i in range(4): at0(cut([[(540 - s * 12, -200), (540 + s * 900, -200), (540 + s * 900, 1500 + i * 60), (540 + s * (610 - i * 14), 1500 + i * 60), (540 + s * (500 + i * 24), 700), (540 + s * (440 + i * 26), 285 - i * 30), (540 - s * 12, 190 - i * 34)]], 0, BLACK, fc), -.03 - .012 * (3 - i))
    E_ = []
    for s in (-1, 1):
        x = 540 + s * 225; e = empty(x, 530, 0, fc); e.location = ((x - 540) / 1000, -.02, .43); at0(cut([lens(x, 530, 172, 92)], 0, BLACK, e, (x, 530))); at0(cut([lens(x, 532, 150, 74)], 0, WHITE, e, (x, 530)), -.014)
        ir = empty(540, 960, 0, e); at0(cut([ring(x, 526, 66)], 0, BLACK, ir, (x, 530)), -.028); at0(cut([[(x, 488), (x - 34, 547), (x + 34, 547)]], 0, WHITE, ir, (x, 530)), -.040)
        br = empty(540, 960, 0, fc); br.location = ((x - 540) / 1000, -.03, .60); at0(cut([[(x - s * 165, 392), (x + s * 40, 318), (x + s * 190, 352), (x + s * 40, 352)]], 0, BLACK, br, (x, 360))); E_.append((e, ir, br))
    lip = [[(330, 1365), (450, 1305), (540, 1330), (630, 1305), (750, 1365), (540, 1385)]], [[(330, 1372), (540, 1394), (750, 1372), (640, 1450), (540, 1470), (440, 1450)]]
    for q in lip: at0(cut(q, 0, WHITE, fc), -.02)
    fi = empty(540, 1900, -.02); at0(cut([pill(560, 1225, 2300, 74)], 0, REDP, fi, (540, 1900))); at0(cut([pill(560, 1246, 1345, 46)], 0, WHITE, fi, (540, 1900)), -.014)
    for i, (x, y) in enumerate(((735, 1650), (880, 1690))): at0(cut([pill(x, y, 2300, 78)], 0, REDP, fi, (540, 1900)), .02 + .015 * i)
    cd = empty(540, 940, -.12); at0(cut([rect(70, 720, 1010, 1170)], 0, WHITE, cd, (540, 940))); L_ = word("Շշշ…", F / "SerifXC.ttf", 560, 540, 1030, -.145, BLACK, .03)
    for h in L_: p = h.location.copy(); h.parent = cd; h.location = (p.x, -.03, p.z - .02)
    def step(t):
        g = -1 + 2 * io((t - .30) / .16) if t < .62 else 1 - io((t - .62) / .12)
        for i, (e, ir, br) in enumerate(E_):
            b = max(.06, abs(math.cos(min(1, max(0, (t - .80) / .16)) * math.pi))); e.scale = (1, 1, b); ir.location.x = .062 * g; ir.location.z = 0; br.location.z = .60 + .035 * out((t - .3) / .2); rot(br, (4, -4)[i] * io((t - .3) / .2))
        cd.location.x = 1.3 * (1 - back(t / .30, 1.1)); rot(cd, 7 * (1 - out(t / .4))); fi.location.z = fi["z"] - .75 * (1 - back((t - .22) / .26, 1.2))
        for i, h in enumerate(L_): h.location.z = h["z"] + .012 * math.sin(t * 16 + i * 1.4)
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
elif shot == "balance":                                # everything one production needs, standing on one point
    set_(GREY, light=1.25); parts = []; SM = mat("sm", (.012, .012, .012), .35, 0, spec=.5)
    def cyl(r, h, m, z, px=0):
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=96, radius1=r, radius2=r, depth=h); me = bpy.data.meshes.new("c"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("c", me); S.collection.objects.link(o); v = o.modifiers.new("v", "BEVEL"); v.width = .006; v.segments = 3; v.limit_method = "ANGLE"; me.materials.append(m); o.location = (px, 0, z); return o
    def grp(z): h = empty(540, 960, 0); h.location = (0, .05, z); parts.append(h); return h
    def add(h, *os):
        for o in os: o.parent = h
    z = -.40; h = grp(z); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=.115); me = bpy.data.meshes.new("s"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("s", me); S.collection.objects.link(o); [setattr(p, "use_smooth", True) for p in me.polygons]; me.materials.append(REDP); o.location = (0, 0, .115); add(h, o); z += .23
    h = grp(z); add(h, box((.74, .5, .012), (0, 0, .006), BLACK), box((.72, .485, .066), (.008, 0, .045), WHITE), box((.74, .5, .012), (0, 0, .084), BLACK), box((.012, .5, .09), (-.37, 0, .045), BLACK)); z += .09                      # book
    h = grp(z); add(h, cyl(.23, .10, SM, .05), cyl(.24, .018, SM, .012), cyl(.24, .018, SM, .092)); [add(h, box((.012, .012, .07), (.232 * math.sin(a / 9 * math.pi), -.232 * math.cos(a / 9 * math.pi), .052), WHITE, .002, (0, 0, a / 9 * math.pi))) for a in range(-4, 5)]; z += .101      # film can
    rs = random.Random(1); h = grp(z); [add(h, box((.50, .34, .013), (rs.uniform(-.008, .008), 0, .007 + i * .0135), WHITE, .001, (0, 0, rs.uniform(-.05, .05)))) for i in range(11)]; z += .150        # script
    h = grp(z); add(h, box((.44, .05, .19), (0, 0, .095), BLACK, .004)); [add(h, box((.05, .054, .06), (-.17 + i * .085, 0, .160), WHITE, .001, (0, .5, 0))) for i in range(5)]; [add(h, box((.40, .054, .005), (0, 0, q), WHITE, 0)) for q in (.03, .078, .122)]; z += .19         # slate
    h = grp(z); add(h, cyl(.075, .13, WHITE, .065)); bm = 0; cu = bpy.data.curves.new("k", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .012; s = cu.splines.new("POLY"); s.points.add(12); [setattr(p, "co", (.07 + .05 * math.sin(k / 12 * math.pi), 0, .03 + .07 * k / 12, 1)) for k, p in enumerate(s.points)]; cu.materials.append(WHITE); o = bpy.data.objects.new("k", cu); S.collection.objects.link(o); add(h, o); z += .13      # coffee
    tr = empty(540, 960, .05); at0(cut([[(540, 760), (425, 960), (655, 960)]], 0, REDP, tr, (540, 960), .06)); tr.location = (0, .05, z)
    W_ = word("Պրոդյուսինգ", F / "SerifXC.ttf", 830, 540, 1520, -.34, WHITE); box((3, .8, .02), (0, .2, -.411), BLACK, 0)
    def step(t):
        a = 5.2 * math.sin(t * 8.5) * (1 - .35 * t); x = 0.; px, pz = 0., 0.; th = 0.; prev = None
        for i, h in enumerate(parts):
            zz = h["z"]
            if prev is not None: d = zz - prev; px += -math.sin(math.radians(th)) * d; pz += math.cos(math.radians(th)) * d
            h.location.x = px; h.location.z = parts[0]["z"] + pz; th = a * (i / 5) * (1 if i else 0) + (0, 0, 1.5, -2.5, 2, -1)[i] * math.sin(t * 8.5 + i); rot(h, th); prev = zz
        d = tr["z"] - prev; px += -math.sin(math.radians(th)) * d; pz += math.cos(math.radians(th)) * d; q = back((t - .18) / .3, 1.0) if t > .18 else 0; tr.location.x = px; tr.location.z = parts[0]["z"] + pz + .9 * (1 - min(1, out((t - .1) / .34, 1))) ; rot(tr, th + 200 * (1 - out((t - .1) / .36, 1)))
        for i, h in enumerate(W_): h.location.z = h["z"] - .3 * (1 - back((t - i * .015) / .25))
        drift(t, -.8)
exec(compile(_t, "paper.py", "exec"))
