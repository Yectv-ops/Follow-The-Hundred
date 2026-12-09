"""Hero renders for Follow The Hundred (CLAUDE.md section 4).

    python hero.py intro  <out_dir>   # ~6 s: a $100 bill flies in and slices into five pieces
    python hero.py sting  <out_dir>   # ~2.5 s: five slices snap together into the $100 bar (logo sting)

Runs with the `bpy` wheel (pip install bpy) or `blender -b -P hero.py -- intro out/`.
Writes PNG frames; pipeline/render_hero.sh turns them into MP4. Titles are NOT baked in:
Remotion draws text on top, so wording stays editable.
"""
import math
import os
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (0.906, 0.863, 0.776, 1)  # #F4EFE3 in linear-ish terms, tuned by eye
SLICES = [(0.055, 0.361, 0.227), (0.184, 0.459, 0.314), (0.498, 0.690, 0.561), (0.749, 0.851, 0.776), (0.886, 0.722, 0.294)]
SAMPLES = int(os.environ.get("HERO_SAMPLES", "16"))
SCALE = int(os.environ.get("HERO_SCALE", "100"))  # resolution percentage


def srgb_to_lin(c):
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


def reset(frames):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = SAMPLES
    sc.cycles.use_denoising = True
    sc.cycles.denoiser = "OPENIMAGEDENOISE"
    sc.cycles.use_adaptive_sampling = True
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.resolution_percentage = SCALE
    sc.render.fps = 30
    sc.frame_start, sc.frame_end = 1, frames
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.render.film_transparent = True  # composited onto exact brand cream by render_hero.sh
    sc.view_settings.view_transform = "Standard"
    world = bpy.data.worlds.new("w")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (*srgb_to_lin((0.957, 0.937, 0.890)), 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.8
    sc.world = world
    return sc


def camera(sc, loc=(0, -15, 1.6), target=(0, 0, 0.6)):
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.lens = 50
    sc.collection.objects.link(cam)
    cam.location = loc
    t = bpy.data.objects.new("target", None)
    sc.collection.objects.link(t)
    t.location = target
    c = cam.constraints.new("TRACK_TO")
    c.target = t
    sc.camera = cam
    return cam


def lights(sc):
    for name, loc, energy, size in [("key", (4, -5, 7), 350, 4), ("fill", (-6, -3, 3), 90, 6)]:
        l = bpy.data.objects.new(name, bpy.data.lights.new(name, "AREA"))
        l.data.energy, l.data.size = energy, size
        l.location = loc
        l.rotation_euler = (math.radians(45), 0, math.radians(30 if name == "key" else -60))
        sc.collection.objects.link(l)
    # floor that catches soft shadows, same colour as the background
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, -1.2))
    floor = bpy.context.active_object
    floor.is_shadow_catcher = True


def bill_material(tex_path):
    m = bpy.data.materials.new("bill")
    m.use_nodes = True
    n = m.node_tree.nodes
    img = n.new("ShaderNodeTexImage")
    img.image = bpy.data.images.load(tex_path)
    bsdf = n["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = 0.65
    m.node_tree.links.new(img.outputs["Color"], bsdf.inputs["Base Color"])
    return m


def flat_material(rgb, name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*srgb_to_lin(rgb), 1)
    m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.5
    return m


def slice_mesh(name, u0, u1, W=6.2, H=2.64, T=0.012, nx=12, nz=8):
    """Part u0..u1 of the bill as a subdivided paper sheet (explicit UVs), thickened with Solidify."""
    x0, x1 = -W / 2 + u0 * W, -W / 2 + u1 * W
    cx = (x0 + x1) / 2
    verts, faces, uvs = [], [], []
    for j in range(nz + 1):
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx
            z = -H / 2 + H * j / nz
            verts.append((x - cx, 0, z))
    for j in range(nz):
        for i in range(nx):
            a = j * (nx + 1) + i
            faces.append((a, a + 1, a + nx + 2, a + nx + 1))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    uvl = me.uv_layers.new(name="UVMap")
    for poly in me.polygons:
        for li in poly.loop_indices:
            v = verts[me.loops[li].vertex_index]
            uvl.data[li].uv = ((v[0] + cx + W / 2) / W, (v[2] + H / 2) / H)
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    o.location = (cx, 0, 0)
    sol = o.modifiers.new("solid", "SOLIDIFY")
    sol.thickness = T
    sol.offset = 0
    # gentle paper wave, animated per slice in intro()
    bend = o.modifiers.new("bend", "SIMPLE_DEFORM")
    bend.deform_method = "BEND"
    bend.deform_axis = "Z"
    bend.angle = 0
    for p_ in me.polygons:
        p_.use_smooth = True
    return o


def key(o, frame, loc=None, rot=None):
    if loc is not None:
        o.location = loc
        o.keyframe_insert("location", frame=frame)
    if rot is not None:
        o.rotation_euler = rot
        o.keyframe_insert("rotation_euler", frame=frame)


def ease_all():
    for a in bpy.data.actions:
        for fc in getattr(a, "fcurves", []):
            for k in fc.keyframe_points:
                k.interpolation = "BEZIER"
                k.easing = "AUTO"
                k.handle_left_type = k.handle_right_type = "AUTO_CLAMPED"  # no overshoot


def intro(out):
    sc = reset(180)
    cam = camera(sc)
    sc.render.use_motion_blur = True
    sc.render.motion_blur_shutter = 0.5
    cam.data.dof.use_dof = True
    cam.data.dof.focus_object = bpy.data.objects["target"]
    cam.data.dof.aperture_fstop = 2.8
    key(cam, 1, (0.8, -16.5, 2.4))
    key(cam, 180, (-0.4, -13.2, 1.3))
    lights(sc)
    tex = os.path.join(out, "bill_texture.png")
    import make_bill_texture

    font = os.path.join(HERE, "..", "..", "..", "remotion", "public", "fonts", "jetbrains-mono-latin-700-normal.woff2")
    try:
        make_bill_texture.draw(tex, font)
    except OSError:
        make_bill_texture.draw(tex, "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf")
    mat = bill_material(tex)
    cuts = [0, 0.42, 0.64, 0.8, 0.92, 1.0]  # visual only, not data
    parts = []
    for i in range(5):
        o = slice_mesh(f"slice{i}", cuts[i], cuts[i + 1])
        o.data.materials.append(mat)
        parts.append(o)
    # an empty carries the whole bill for the fly-in
    rig = bpy.data.objects.new("rig", None)
    sc.collection.objects.link(rig)
    for o in parts:
        o.parent = rig
    key(rig, 1, (6, 8, 6), (math.radians(-70), math.radians(200), math.radians(40)))
    key(rig, 30, (1.2, 2, 2.2), (math.radians(-20), math.radians(60), math.radians(10)))
    key(rig, 55, (0, 0, 0.6), (math.radians(8), 0, 0))
    key(rig, 75, (0, 0, 0.6), (math.radians(4), 0, 0))
    key(rig, 180, (0, 0, 0.75), (math.radians(4), 0, math.radians(-4)))
    for i, o in enumerate(parts):
        b = o.modifiers["bend"]
        for fr, ang in [(1, 0.6), (20, -0.4), (40, 0.25), (55, 0.0), (80, 0.0), (110, (i - 2) * 0.12 + 0.15), (180, (i - 2) * 0.1 + 0.12)]:
            b.angle = ang
            b.keyframe_insert("angle", frame=fr)
        base = o.location.copy()
        key(o, 80 + i * 3, tuple(base), (0, 0, 0))
        spread = (i - 2) * 0.45
        key(o, 112 + i * 3, (base.x + spread, base.y - 0.1 * i, base.z + 0.18 * math.sin(i * 1.7)), (0, math.radians((i - 2) * 4), math.radians((i - 2) * 3)))
        key(o, 180, (base.x + spread * 1.15, base.y - 0.12 * i, base.z + 0.22 * math.sin(i * 1.7)), (0, math.radians((i - 2) * 5), math.radians((i - 2) * 4)))
    ease_all()
    render(sc, out)


def sting(out):
    sc = reset(75)
    cam = camera(sc, loc=(0, -12, 0.6), target=(0, 0, 0))
    sc.render.use_motion_blur = True
    cam.data.dof.use_dof = True
    cam.data.dof.focus_object = bpy.data.objects["target"]
    cam.data.dof.aperture_fstop = 4
    lights(sc)
    widths = [0.42, 0.22, 0.16, 0.12, 0.08]
    W, H = 6.0, 1.1
    x = -W / 2
    for i, w in enumerate(widths):
        bpy.ops.mesh.primitive_cube_add()
        o = bpy.context.active_object
        o.scale = (w * W / 2 - 0.015, 0.12, H / 2)
        o.data.materials.append(flat_material(SLICES[i], f"s{i}"))
        bpy.ops.object.modifier_add(type="BEVEL")
        o.modifiers["Bevel"].width = 0.03
        final = (x + w * W / 2, 0, 0)
        x += w * W
        start_frame = 1 + i * 6
        key(o, start_frame, (final[0], 0, 4 + i), (math.radians(90), 0, math.radians(30 * (i - 2))))
        key(o, start_frame + 22, final, (0, 0, 0))
        key(o, 75, final, (0, 0, 0))
    ease_all()
    render(sc, out)


def render(sc, out):
    sc.render.filepath = os.path.join(out, "frame_")
    frames = os.environ.get("HERO_FRAMES")  # e.g. "60" to test one frame
    if frames:
        sc.frame_set(int(frames))
        sc.render.filepath = os.path.join(out, f"test_{frames}.png")
        bpy.ops.render.render(write_still=True)
    else:
        bpy.ops.render.render(animation=True)


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else sys.argv[1:]
    sys.path.insert(0, HERE)
    what, out = argv[0], os.path.abspath(argv[1])
    os.makedirs(out, exist_ok=True)
    {"intro": intro, "sting": sting}[what](out)
