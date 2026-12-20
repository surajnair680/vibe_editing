# reel-34: the floating 3D shapes, rendered by Blender with a transparent background.
# Run: /Applications/Blender.app/Contents/MacOS/Blender -b -P work/shapes.py -- <out_dir> [frames e.g. 0-118 or 20,60]
# Frame space: orthographic camera, 9 x 16 units = 1080 x 1920 px, 120 px per unit, origin at the centre.
import bpy, bmesh, math, sys
import numpy as np
from mathutils import Vector, Euler

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "/tmp/shapes"
FR = argv[1] if len(argv) > 1 else "0-118"
FPS = 30
LAST = 118  # last frame with shapes; 119 is the cut to white

# ---------- scene ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
    try:
        sc.render.engine = eng; break
    except TypeError:
        pass
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = 100
sc.render.fps = FPS
sc.render.film_transparent = True
sc.render.image_settings.file_format = "PNG"
sc.render.image_settings.color_mode = "RGBA"
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
try:
    sc.eevee.taa_render_samples = 32
except Exception:
    pass

world = bpy.data.worlds.new("W"); sc.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.02, 0.04, 0.16, 1); bg.inputs[1].default_value = 1.0

cam_d = bpy.data.cameras.new("C"); cam_d.type = "ORTHO"; cam_d.ortho_scale = 16
cam = bpy.data.objects.new("C", cam_d); sc.collection.objects.link(cam)
cam.location = (0, 0, 40); sc.camera = cam
cam_d.clip_end = 100


def light(name, kind, loc, energy, color, size=6):
    d = bpy.data.lights.new(name, kind); d.energy = energy; d.color = color
    if kind == "AREA":
        d.size = size
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o

light("key", "AREA", (-9, 10, 14), 5200, (0.75, 0.95, 1.0), 10)   # soft cool key, top left
light("rim", "AREA", (10, -9, 6), 3800, (0.55, 0.35, 1.0), 8)     # violet from bottom right
light("fill", "AREA", (2, -2, 20), 900, (0.6, 0.7, 1.0), 14)      # front fill


# ---------- materials ----------
def mat(name, base, rough=0.32, coat=0.6, sss=0.0, emit=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*base, 1)
    p.inputs["Roughness"].default_value = rough
    for k in ("Coat Weight", "Clearcoat"):
        if k in p.inputs:
            p.inputs[k].default_value = coat; break
    if sss and "Subsurface Weight" in p.inputs:
        p.inputs["Subsurface Weight"].default_value = sss
        p.inputs["Subsurface Radius"].default_value = (0.4, 0.6, 1.0)
    if emit and "Emission Color" in p.inputs:
        p.inputs["Emission Color"].default_value = (*emit[0], 1)
        p.inputs["Emission Strength"].default_value = emit[1]
    return m

M_PASTEL = mat("pastel", (0.40, 0.70, 1.0), 0.35, 0.5, 0.15)
M_VIOLET = mat("violet", (0.16, 0.12, 0.95), 0.25, 0.8)
M_GOLF = mat("golf", (0.42, 0.45, 1.0), 0.45, 0.3, 0.1)
M_TEAL = mat("teal", (0.35, 0.75, 0.95), 0.3, 0.6, emit=((0.2, 0.6, 0.9), 0.15))
M_CROSS = mat("cross", (0.30, 0.42, 1.0), 0.28, 0.7, emit=((0.1, 0.2, 0.8), 0.2))
M_DARK = mat("dark", (0.10, 0.18, 0.45), 0.3, 0.6)


def trail_mat():
    m = bpy.data.materials.new("trail"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    pw = nt.nodes.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 1.8
    mul = nt.nodes.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = 0.75
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (0.75, 0.85, 1.0, 1); em.inputs[1].default_value = 1.2
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], pw.inputs[0]); nt.links.new(pw.outputs[0], mul.inputs[0])
    nt.links.new(mul.outputs[0], mix.inputs[0])
    nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    try:
        m.surface_render_method = "BLENDED"
    except Exception:
        m.blend_method = "BLEND"
    return m

M_TRAIL = trail_mat()


# ---------- geometry ----------
def link(o, m):
    o.data.materials.append(m)
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def icosphere(name, subdiv):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=1.0)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); return o


def displace(o, fn):
    me = o.data
    v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", v); v = v.reshape(-1, 3)
    n = v / np.linalg.norm(v, axis=1, keepdims=True)
    r = fn(n)
    me.vertices.foreach_set("co", (n * r[:, None]).ravel()); me.update()


def sphere(name, m):
    return link(icosphere(name, 5), m)


def ribbed(name):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=192, v_segments=96, radius=1.0)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    displace(o, lambda n: 1.0 + 0.035 * np.cos(np.arctan2(n[:, 1], n[:, 0]) * 26) * np.sqrt(np.clip(1 - n[:, 2] ** 2, 0, 1)))
    return link(o, M_VIOLET)


def bump_field(n, centres, width, amp):
    c = centres / np.linalg.norm(centres, axis=1, keepdims=True)
    d = np.clip(n @ c.T, -1, 1)
    ang = np.arccos(d)
    return amp * np.exp(-(ang / width) ** 2).sum(axis=1)


def ico_verts(subdiv):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=subdiv, radius=1.0)
    c = np.array([v.co[:] for v in bm.verts]); bm.free(); return c


def golf(name):
    o = icosphere(name, 6)
    cen = ico_verts(3)
    displace(o, lambda n: 1.0 - np.clip(bump_field(n, cen, 0.04, 0.03), 0, 0.03))
    return link(o, M_GOLF)


def spiky(name, m=M_PASTEL):
    o = icosphere(name, 5)
    cen = ico_verts(2)
    displace(o, lambda n: 0.9 + bump_field(n, cen, 0.15, 0.1))
    return link(o, m)


def torus(name):
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.42, major_segments=96, minor_segments=48)
    o = bpy.context.active_object; o.name = name
    return link(o, M_PASTEL)


def cross(name):
    parts = []
    for rot in ((0, math.pi / 2, 0), (math.pi / 2, 0, 0)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.3, depth=1.9, rotation=rot)
        o = bpy.context.active_object
        m = o.modifiers.new("bev", "BEVEL"); m.width = 0.12; m.segments = 6; m.limit_method = "ANGLE"
        bpy.ops.object.modifier_apply(modifier="bev")
        parts.append(o)
    for x in parts:
        x.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join(); o = bpy.context.active_object; o.name = name
    o.data.materials.append(M_CROSS)
    try:
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40))
    except Exception:
        bpy.ops.object.shade_smooth()
    return o


def trail(name):
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.0, radius2=1.0, depth=1.0)
    o = bpy.context.active_object; o.name = name
    for v in o.data.vertices:
        v.co.z -= 0.5  # head (wide end) at the origin, tail along -Z
    o.data.materials.append(M_TRAIL)
    return o


# ---------- motion ----------
# keys: (t, x, y, scale); scale 0 = hidden. Smooth (ease in-out) between keys, plus a slow float.
def smooth(a):
    return a * a * (3 - 2 * a)


def at(keys, t):
    if t <= keys[0][0]:
        return keys[0][1:]
    for k0, k1 in zip(keys, keys[1:]):
        if t <= k1[0]:
            a = smooth((t - k0[0]) / max(1e-6, k1[0] - k0[0]))
            return tuple(p + (q - p) * a for p, q in zip(k0[1:], k1[1:]))
    return keys[-1][1:]


SHAPES = []  # (object, base radius, keys, rot0, rot_rate, float phase)


def add(o, r, keys, rot0=(0.4, 0.3, 0), rate=(0.25, 0.35, 0.1), ph=0.0):
    SHAPES.append((o, r, keys, rot0, rate, ph))

# phase 1: "Say goodbye"  (0 to 1.35 s)
add(sphere("vsphere", M_VIOLET), 1.05, [(0, 2.5, 7.4, 1), (1.15, 2.3, 7.6, 1), (1.45, 2.8, 9.8, 1)], ph=0.3)
add(spiky("spiky_s"), 0.5, [(0, -3.0, 5.3, 1), (1.15, -3.1, 5.6, 1), (1.45, -3.8, 9.4, 1)], rate=(0.6, 0.4, 0.3), ph=1.1)
add(sphere("teal_s", M_DARK), 0.3, [(0, 3.7, 2.4, 1), (1.15, 3.6, 2.7, 1), (1.45, 5.2, 3.6, 1)], ph=2.0)
add(torus("torus"), 1.15, [(0, -3.3, -3.1, 1), (1.15, -3.1, -2.9, 1), (1.45, -6.6, -2.6, 1), (1.5, -6.6, -2.6, 0),
                          (3.12, 6.6, -1.2, 0), (3.17, 6.6, -1.2, 1), (3.6, 4.4, -1.5, 1), (3.97, 4.25, -1.6, 1)],
    rot0=(1.0, 0.5, 0.2), rate=(0.35, 0.5, 0.15), ph=0.7)
add(ribbed("ribbed"), 1.6, [(0, 2.6, -5.6, 1), (1.15, 2.4, -5.35, 1), (1.45, 4.2, -9.8, 1), (1.5, 4.2, -9.8, 0),
                           (3.1, 0.7, -10.2, 0), (3.15, 0.7, -10.2, 1), (3.6, 0.7, -7.25, 1), (3.97, 0.65, -6.95, 1)],
    rot0=(1.45, 0.25, 0.7), rate=(0.1, 0.25, 0.12), ph=1.6)
add(golf("golf_s"), 0.62, [(0, 0.8, -6.3, 1), (1.15, 0.95, -6.05, 1), (1.45, 1.6, -9.9, 1)], rate=(0.5, 0.3, 0.2), ph=2.4)

# phase 2: the two pills  (1.35 to 3.1 s)
add(golf("golf_b"), 1.0, [(1.2, 6.0, 6.8, 1), (1.65, 2.9, 3.7, 1), (2.9, 2.75, 3.95, 1), (3.25, 5.8, 6.5, 1)], rate=(0.4, 0.3, 0.2), ph=0.2)
add(spiky("spiky_b"), 1.3, [(1.2, -4.2, -10.2, 1), (1.65, -3.1, -5.8, 1), (2.9, -3.3, -5.5, 1), (3.35, -3.5, -3.1, 1), (3.97, -3.55, -2.75, 1)],
    rate=(0.3, 0.45, 0.2), ph=0.9)
add(cross("cross"), 1.15, [(1.25, 6.2, -1.6, 1), (1.7, 3.55, -2.45, 1), (2.9, 3.4, -2.3, 1), (3.35, 2.0, 6.7, 1), (3.97, 1.8, 6.3, 1)],
    rot0=(0.35, 0.4, 0.3), rate=(0.12, 0.15, 0.7), ph=1.3)
add(sphere("dark_m", M_DARK), 0.35, [(2.8, -0.6, -9, 1), (3.3, -0.9, -4.2, 1), (3.97, -1.0, -3.9, 1)], ph=0.4)

# cyan pellets with trails: (t0, t1, start, end)
PELLETS = [(0.7, 1.42, (3.2, 9.3), (-0.3, 3.4)),
           (2.0, 2.72, (5.3, 6.9), (1.5, 2.6)),
           (3.02, 3.72, (-0.2, 9.2), (-1.5, 1.6))]
PEL = []
for i, p in enumerate(PELLETS):
    PEL.append((sphere(f"pel{i}", M_TEAL), trail(f"trail{i}"), p))


def pellet_at(p, t):
    t0, t1, s, e = p
    if t < t0 or t > t1 + 0.15:
        return None
    a = min(1, (t - t0) / (t1 - t0))
    ease = 1 - (1 - a) ** 3  # fast in, settles
    x = s[0] + (e[0] - s[0]) * ease; y = s[1] + (e[1] - s[1]) * ease
    sp = 3 * (1 - a) ** 2  # relative speed
    fade = 1.0 if t <= t1 else max(0, 1 - (t - t1) / 0.15)
    return x, y, sp, fade, (e[0] - s[0], e[1] - s[1])


def pose(f):
    t = f / FPS
    for o, r, keys, rot0, rate, ph in SHAPES:
        x, y, s = at(keys, t)
        x += 0.08 * math.sin(t * 1.7 + ph * 3); y += 0.12 * math.sin(t * 1.3 + ph * 5)
        o.location = (x, y, 0)
        sc_ = max(s, 0) * r
        o.scale = (sc_, sc_, sc_) if s > 0.001 else (0, 0, 0)
        o.rotation_euler = Euler([a + b * t for a, b in zip(rot0, rate)])
        o.hide_render = s <= 0.001
    for ball, tr, p in PEL:
        st = pellet_at(p, t)
        if st is None:
            ball.hide_render = tr.hide_render = True; continue
        x, y, sp, fade, d = st
        ball.hide_render = tr.hide_render = False
        rr = 0.22 * fade
        ball.location = (x, y, 0); ball.scale = (rr, rr, rr)
        tr.location = (x, y, 0)
        tr.rotation_euler = Vector((d[0], d[1], 0)).to_track_quat("Z", "Y").to_euler()
        ln = max(0.01, (1.3 + 1.8 * min(1, sp)) * fade)
        tr.scale = (rr * 0.95, rr * 0.95, ln)


def frames(spec):
    out = []
    for part in spec.split(","):
        if "-" in part:
            a, b = part.split("-"); out += list(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return out


import os
os.makedirs(OUT, exist_ok=True)
for f in frames(FR):
    if f > LAST:
        continue
    sc.frame_set(0)
    pose(f)
    sc.render.filepath = os.path.join(OUT, f"{f:04d}.png")
    bpy.ops.render.render(write_still=True)
    print("frame", f, flush=True)
