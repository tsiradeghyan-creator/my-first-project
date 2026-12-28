"""Five 3D objects for the logo film. python objects.py <shot> <decal_dir> <out_dir> [frames] [scale%] [samples]
Needs the bpy wheel. Units: frame is 1.08 x 1.92 at y=0; the signature plane is y=0, facing the camera."""
import math, sys
from pathlib import Path
import bpy, bmesh
from mathutils import Vector

shot, D, OUT = sys.argv[1], Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
frames = [int(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else range(20)
scale = int(sys.argv[5]) if len(sys.argv) > 5 else 100
samples = int(sys.argv[6]) if len(sys.argv) > 6 else 48
OUT.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
RED = (0.694, 0.0012, 0.0222)      # #D90429 in linear light


def mat(name, col, rough=.6, noise=0, nscale=300, spec=.4, metal=0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links; b = n["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = spec; b.inputs["Metallic"].default_value = metal
    if noise:
        c = n.new("ShaderNodeTexCoord"); t = n.new("ShaderNodeTexNoise"); u = n.new("ShaderNodeBump")
        t.inputs["Scale"].default_value = nscale; t.inputs["Detail"].default_value = 6
        u.inputs["Strength"].default_value = noise; u.inputs["Distance"].default_value = .004
        l.new(c.outputs["Object"], t.inputs["Vector"]); l.new(t.outputs[0], u.inputs["Height"]); l.new(u.outputs[0], b.inputs["Normal"])
    return m


def weave(name, col, rough=.85, strength=.5, scale=420):
    m = mat(name, col, rough, spec=.2); n, l = m.node_tree.nodes, m.node_tree.links
    c = n.new("ShaderNodeTexCoord"); add = n.new("ShaderNodeMath"); u = n.new("ShaderNodeBump")
    for i, d in enumerate(("X", "Z")):
        w = n.new("ShaderNodeTexWave"); w.bands_direction = d; w.inputs["Scale"].default_value = scale / 6.28
        w.inputs["Distortion"].default_value = .6; w.inputs["Detail"].default_value = 2
        l.new(c.outputs["Object"], w.inputs["Vector"]); l.new(w.outputs[1], add.inputs[i])
    u.inputs["Strength"].default_value = strength; u.inputs["Distance"].default_value = .002
    l.new(add.outputs[0], u.inputs["Height"]); l.new(u.outputs[0], n["Principled BSDF"].inputs["Normal"])
    return m


def box(size, loc, m, bevel=.006, rot=(0, 0, 0)):
    me = bpy.data.meshes.new("b"); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("b", me); S.collection.objects.link(o); o.location, o.rotation_euler = loc, rot
    if bevel:
        v = o.modifiers.new("v", "BEVEL"); v.width = bevel; v.segments = 4
        for p in me.polygons: p.use_smooth = True
        o.modifiers.new("n", "WEIGHTED_NORMAL")
    me.materials.append(m); return o


def decal(img, w, h=None, loc=(0, 0, 0), rough=.6, opaque=False):
    i = bpy.data.images.load(str(D / img)); h = h or w * i.size[1] / i.size[0]
    me = bpy.data.meshes.new("d")
    me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for k, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[k].uv = c
    o = bpy.data.objects.new("d", me); S.collection.objects.link(o); o.location = loc
    m = mat("d" + img, (1, 1, 1), rough); n, l = m.node_tree.nodes, m.node_tree.links
    t = n.new("ShaderNodeTexImage"); t.image = i; t.interpolation = "Cubic"; b = n["Principled BSDF"]
    l.new(t.outputs[0], b.inputs["Base Color"])
    if not opaque: l.new(t.outputs[1], b.inputs["Alpha"])
    me.materials.append(m); return o


def aim(o, target): o.rotation_euler = (Vector(target) - o.location).to_track_quat("-Z", "Y").to_euler()


def area(power, loc, size, target=(0, 0, 0), sy=None):
    d = bpy.data.lights.new("a", "AREA"); d.energy = power; d.size = size
    if sy: d.shape = "RECTANGLE"; d.size_y = sy
    o = bpy.data.objects.new("a", d); S.collection.objects.link(o); o.location = loc; aim(o, target); return o


def world(v):
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (v, v, v, 1)


cam = bpy.data.cameras.new("c"); cam.sensor_fit = "VERTICAL"; cam.angle = 2 * math.atan(.96 / 6)
co = bpy.data.objects.new("c", cam); S.collection.objects.link(co); co.location = (0, -6, 0); co.rotation_euler = (math.pi / 2, 0, 0); S.camera = co
ease = lambda t: t * t * (3 - 2 * t)
LW = .66

if shot == "page":
    world(.05)
    box((6, .02, 6), (0, .10, 0), mat("desk", (.006, .006, .006), .45, .3, 60), 0)
    paper = mat("paper", (.86, .86, .85), .85, .12, 260)
    for i, r in enumerate((-3.2, 2.1, -1.2, .7)):
        box((1.30, .004, 1.84), (.012 * (-1) ** i, .075 - i * .015, .01 * i - .02), paper, .001, (0, math.radians(r), 0))
    top = box((1.30, .004, 1.84), (0, .0035, 0), paper, .001)
    decal("page.png", 1.30, 1.84, (0, .001, 0)); decal("logo_black.png", LW)
    clip = mat("clip", RED, .35, spec=.6)
    cu = bpy.data.curves.new("k", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .0065; cu.bevel_resolution = 6
    s = cu.splines.new("NURBS"); P = [(0, -.10), (0, .10), (.015, .135), (.05, .135), (.065, .10), (.065, -.13), (.05, -.165), (.0, -.165), (-.02, -.13), (-.02, .06)]
    s.points.add(len(P) - 1)
    for k, (x, z) in enumerate(P): s.points[k].co = (x, 0, z, 1)
    s.use_endpoint_u = True; s.order_u = 3
    k = bpy.data.objects.new("k", cu); S.collection.objects.link(k); k.location = (-.40, -.009, .84); cu.materials.append(clip)
    key = area(125, (-3, -1.6, 2.4), .35)
    def step(t): key.location = (-3.4 + 2.6 * t, -1.5, 2.6 - .5 * t); aim(key, (0, 0, 0))
elif shot == "slate":
    world(.03)
    box((8, .02, 8), (0, .9, 0), mat("bg", (.007, .007, .007), .9, .2, 12), 0)
    blk = mat("slate", (.012, .012, .012), .42, .12, 200)
    box((1.0, .035, .86), (0, .019, 0), blk, .012); decal("slate.png", 1.0, .86, (0, .0008, 0)); decal("logo_white.png", LW)
    def stick(img, z):
        o = box((1.0, .045, .115), (0, .012, z), blk, .004); q = decal(img, 1.0, .115, (0, -.0112, z), .4, True); return o, q
    stick("sticks_bottom.png", .492)
    piv = bpy.data.objects.new("p", None); S.collection.objects.link(piv); piv.location = (-.48, .012, .552)
    for o in stick("sticks_top.png", .612): o.location = Vector(o.location) - piv.location; o.parent = piv
    for x in (-.46, -.40):
        for z in (.492,):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.012, location=(x, -.013, z)); bpy.context.object.data.materials.append(mat("rivet", (.7, .7, .7), .25, metal=1))
    area(170, (-2.2, -2.6, 2.6), .7); area(90, (2.6, .5, 1.2), .5, sy=2)
    glow = area(60, (0, .3, -1.6), 1.5, (0, .9, .1))
    def step(t):
        k = t * 19; ang = 24 * max(0, 1 - (k / 4) ** 2) if k < 4 else (1.6 if int(k) == 5 else 0)
        piv.rotation_euler = (0, -math.radians(ang), 0)
elif shot == "chair":
    world(.30)
    me = bpy.data.meshes.new("cyc"); n = 24; pts = [(-6, -4, -0.915), (6, -4, -0.915)]
    for i in range(n + 1):
        a = i / n * math.pi / 2; pts += [(x, 1.6 + 1.2 * math.sin(a), -0.915 + 1.2 * (1 - math.cos(a))) for x in (-6, 6)]
    pts += [(-6, 2.8, 6), (6, 2.8, 6)]
    me.from_pydata(pts, [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(pts) // 2 - 1)])
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new("cyc", me); S.collection.objects.link(o); me.materials.append(mat("white", (.82, .82, .82), .9))
    wood = mat("wood", (.012, .011, .010), .32, .1, 40); can = weave("canvas", (.014, .014, .014))
    box((.86, .012, .36), (0, .007, 0), can, .005); decal("logo_white.png", LW, rough=.8)
    for x in (-.43, .43):
        box((.045, .045, 1.02), (x, .02, -.27), wood, .010)
        box((.06, .62, .032), (x, .30, -.32), wood, .012)
        box((.035, .035, .32), (x, .56, -.48), wood, .008)
        box((.045, .62, .035), (x, .30, -.64), wood, .008)
        box((.045, .62, .035), (x, .30, -.895), wood, .008)
    box((.86, .50, .014), (0, .31, -.625), can, .005)
    for y in (.06, .54):
        for r in (1, -1): box((.92, .028, .036), (0, y + .03 * r, -.765), wood, .006, (0, r * math.radians(16), 0))
    key = area(260, (-3, -3, 3), 1.0)
    def step(t): key.location = (-3.6 + 3.0 * t, -2.6, 3.0); aim(key, (0, .3, -.4))
elif shot == "book":
    world(.10)
    box((8, .02, 8), (0, .20, 0), mat("redbg", RED, .75, .15, 30, .2), 0)
    cloth = weave("cloth", RED, .8, .4, 330)
    box((1.0, .022, 1.44), (.0, .012, 0), cloth, .008)
    box((.94, .13, 1.39), (.02, .09, 0), mat("pages", (.85, .83, .78), .9), .002)
    box((1.0, .022, 1.44), (.0, .165, 0), cloth, .008)
    box((.022, .17, 1.44), (-.495, .09, 0), cloth, .009)
    box((.012, .006, 1.44), (-.425, -.0005, 0), mat("groove", (.25, .0004, .006), .9), .003)
    decal("logo_mono.png", LW, rough=.35)
    key = area(115, (-3, -1.4, 2), .5)
    def step(t): key.location = (-3.2 + 1.9 * t, -1.35, 2.6 - .3 * t); aim(key, (0, 0, 0))
elif shot == "light":
    world(.0025)
    box((8, .02, 8), (0, .011, 0), mat("wall", (.62, .62, .62), .95, 1.0, 9), 0)
    decal("logo_black.png", LW, rough=.95)
    d = bpy.data.lights.new("s", "SPOT"); d.spot_size = math.radians(15.5); d.spot_blend = .06; d.shadow_soft_size = .02
    sp = bpy.data.objects.new("s", d); S.collection.objects.link(sp); sp.location = (-.75, -3.4, .55); aim(sp, (0, 0, 0))
    pat = (0, .25, 0, .9, .35, 1, 1.5, 1.15)
    def step(t): k = round(t * 19); d.energy = 600 * (pat[k] if k < len(pat) else 1)

S.render.engine = "CYCLES"; C = S.cycles; C.samples = samples; C.use_denoising = True; C.denoiser = "OPENIMAGEDENOISE"
C.use_adaptive_sampling = True; C.adaptive_threshold = .03; C.max_bounces = 5; S.render.use_persistent_data = True
S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage = 1080, 1920, scale
S.view_settings.view_transform = "Standard"; S.render.image_settings.file_format = "PNG"
for f in frames:
    step(f / 19); S.render.filepath = str(OUT / f"{shot}-{f:02d}.png"); bpy.ops.render.render(write_still=True)
