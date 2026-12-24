#!/usr/bin/env python3
"""
Forge Blender Cleanup Pipeline
==============================
Cleans a raw GLB (e.g. from TripoSR / Colab neural image-to-3D) into
game-ready assets, headless, on CPU.

Usage:
    blender -b --python tools/blender_cleanup.py -- input.glb output_dir [options]

Options:
    --quad-remesh        Quadriflow quad remesh each mesh (Smart-Mesh style
                         quad topology). Slower; can fail on non-manifold
                         meshes (those are kept as-is and reported).
    --target-size N      Normalize longest dimension to N metres (default 2.0)
    --samples N          Cycles preview samples (default 32)
    --resolution N       Preview PNG size, square (default 720)
    --no-render          Skip the studio preview render

Outputs in output_dir:
    model_lod0.glb       Cleaned full-detail model
    model_lod1.glb       Decimated ~50%
    model_lod2.glb       Decimated ~25%
    preview.png          Studio render (Cycles CPU)
    quality_report.json  Triangles before/after, draw calls, materials, UVs,
                         warnings and honest limitations

Pipeline: import -> stats -> center/scale normalize (bottom on ground) ->
remove doubles -> recalc normals -> optional quad remesh -> Smart UV
(only where safe: no image textures to destroy, or UVs missing) ->
material check -> LOD exports -> studio render -> report.
"""
import bpy
import bmesh
import json
import math
import os
import sys
import time
from mathutils import Vector, Matrix

# ---------------------------------------------------------------- args
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if len(argv) < 2:
    print(__doc__)
    sys.exit(2)
INPUT = os.path.abspath(argv[0])
OUTDIR = os.path.abspath(argv[1])
QUAD_REMESH = "--quad-remesh" in argv
NO_RENDER = "--no-render" in argv


def opt(name, default, cast=float):
    if name in argv:
        return cast(argv[argv.index(name) + 1])
    return default


TARGET_SIZE = opt("--target-size", 2.0)
SAMPLES = opt("--samples", 32, int)
RESOLUTION = opt("--resolution", 720, int)
os.makedirs(OUTDIR, exist_ok=True)
t_start = time.time()
warnings = []

# ---------------------------------------------------------------- scene
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=INPUT)


def mesh_objects():
    return [o for o in bpy.context.scene.objects if o.type == "MESH"]


def evaluated_stats():
    """Triangles/verts/draw-calls from the evaluated depsgraph (modifiers in)."""
    dg = bpy.context.evaluated_depsgraph_get()
    tris = verts = draws = 0
    for o in mesh_objects():
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        me.calc_loop_triangles()
        tris += len(me.loop_triangles)
        verts += len(me.vertices)
        draws += max(1, len([s for s in o.material_slots if s.material]))
        ev.to_mesh_clear()
    return {"triangles": tris, "vertices": verts, "meshObjects": len(mesh_objects()),
            "drawCallsApprox": draws}


def world_bounds():
    mn = Vector((1e18, 1e18, 1e18))
    mx = Vector((-1e18, -1e18, -1e18))
    for o in mesh_objects():
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c)
            mn = Vector(map(min, mn, w))
            mx = Vector(map(max, mx, w))
    return mn, mx


before = evaluated_stats()
mn, mx = world_bounds()
before["boundsSize"] = [round(v, 4) for v in (mx - mn)]
print(f"[forge] before: {before}")

# ------------------------------------------------- center / scale normalize
size = mx - mn
longest = max(size.x, size.y, size.z) or 1.0
scale = TARGET_SIZE / longest
center = (mn + mx) / 2
# center X/Y on origin, bottom (min Z) on ground, uniform scale
M = (Matrix.Scale(scale, 4)
     @ Matrix.Translation(Vector((-center.x, -center.y, -mn.z))))
for o in bpy.context.scene.objects:
    if o.parent is None:
        o.matrix_world = M @ o.matrix_world
bpy.context.view_layer.update()
mn, mx = world_bounds()
print(f"[forge] normalized: size={[round(v,3) for v in (mx-mn)]} scale={scale:.6f}")

# ------------------------------------------------- remove doubles + normals
doubles_removed = 0
for o in mesh_objects():
    me = o.data
    bm = bmesh.new()
    bm.from_mesh(me)
    n0 = len(bm.verts)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0001)
    doubles_removed += n0 - len(bm.verts)
    # drop loose verts/edges (common neural-mesh junk)
    loose = [v for v in bm.verts if not v.link_faces]
    if loose:
        bmesh.ops.delete(bm, geom=loose, context='VERTS')
    if bm.faces:
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    me.update()
print(f"[forge] remove_doubles merged {doubles_removed} verts; normals recalculated")

# ------------------------------------------------- optional quad remesh
remeshed, remesh_failed = 0, []
if QUAD_REMESH:
    for o in mesh_objects():
        bpy.ops.object.select_all(action='DESELECT')
        o.select_set(True)
        bpy.context.view_layer.objects.active = o
        tris = len(o.data.polygons)
        if tris < 50:
            continue
        try:
            bpy.ops.object.quadriflow_remesh(
                mode='FACES', target_faces=max(100, tris // 2),
                use_preserve_sharp=True, smooth_normals=True)
            remeshed += 1
        except Exception as e:  # non-manifold etc: keep original
            remesh_failed.append(f"{o.name}: {e}")
    if remesh_failed:
        warnings.append(f"quad remesh failed on {len(remesh_failed)} meshes "
                        f"(kept originals): {remesh_failed[:5]}")
    print(f"[forge] quad remesh: {remeshed} ok, {len(remesh_failed)} failed")

# ------------------------------------------------- material check
materials = {}
has_image_textures = False
for mat in bpy.data.materials:
    nodes = []
    if mat.use_nodes:
        for n in mat.node_tree.nodes:
            nodes.append(n.type)
            if n.type == 'TEX_IMAGE' and n.image:
                has_image_textures = True
    materials[mat.name] = {"nodes": nodes, "hasPrincipled": 'BSDF_PRINCIPLED' in nodes}
no_material = [o.name for o in mesh_objects()
               if not any(s.material for s in o.material_slots)]
if no_material:
    warnings.append(f"{len(no_material)} objects have no material: {no_material[:5]}")
print(f"[forge] materials: {len(materials)}, image textures: {has_image_textures}")

# ------------------------------------------------- Smart UV unwrap
uv_done, uv_skipped = 0, 0
for o in mesh_objects():
    has_uv = bool(o.data.uv_layers)
    if has_uv and has_image_textures:
        uv_skipped += 1  # never destroy UVs that textures depend on
        continue
    bpy.ops.object.select_all(action='DESELECT')
    o.select_set(True)
    bpy.context.view_layer.objects.active = o
    try:
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_all(action='SELECT')
        bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=0.003)
        bpy.ops.object.mode_set(mode='OBJECT')
        uv_done += 1
    except Exception as e:
        warnings.append(f"Smart UV failed on {o.name}: {e}")
        try:
            bpy.ops.object.mode_set(mode='OBJECT')
        except Exception:
            pass
print(f"[forge] Smart UV: {uv_done} unwrapped, {uv_skipped} kept (textured)")

# ------------------------------------------------- LOD exports (decimate)
def export_glb(path):
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB',
                              export_apply=True)
    return os.path.getsize(path)


lods = {}
path0 = os.path.join(OUTDIR, "model_lod0.glb")
lods["lod0"] = {"file": "model_lod0.glb", "bytes": export_glb(path0),
                **evaluated_stats()}

decimators = []
for o in mesh_objects():
    if len(o.data.polygons) >= 100:
        m = o.modifiers.new("ForgeDecimate", 'DECIMATE')
        m.use_collapse_triangulate = True
        decimators.append(m)

for name, ratio in (("lod1", 0.5), ("lod2", 0.25)):
    for m in decimators:
        m.ratio = ratio
    bpy.context.view_layer.update()
    stats = evaluated_stats()
    path = os.path.join(OUTDIR, f"model_{name}.glb")
    lods[name] = {"file": f"model_{name}.glb", "decimateRatio": ratio,
                  "bytes": export_glb(path), **stats}
    print(f"[forge] {name}: {stats['triangles']} tris")

for o in mesh_objects():
    for m in list(o.modifiers):
        if m.name == "ForgeDecimate":
            o.modifiers.remove(m)

# ------------------------------------------------- studio preview render
preview = None
if not NO_RENDER:
    scene = bpy.context.scene
    # ground shadow-catcher disc
    bpy.ops.mesh.primitive_circle_add(radius=TARGET_SIZE * 1.6,
                                      location=(0, 0, 0), fill_type='NGON')
    ground = bpy.context.active_object
    gmat = bpy.data.materials.new("ForgeGround")
    gmat.use_nodes = True
    gmat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.05, 0.06, 0.06, 1)
    gmat.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.9
    ground.data.materials.append(gmat)

    def add_light(name, typ, loc, energy, color=(1, 1, 1), size=3.0):
        ld = bpy.data.lights.new(name, typ)
        ld.energy = energy
        ld.color = color
        if typ == 'AREA':
            ld.size = size
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        scene.collection.objects.link(lo)
        lo.rotation_euler = (Vector((0, 0, TARGET_SIZE * 0.4)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        return lo

    d = TARGET_SIZE
    bmn, bmx = world_bounds()  # before ground disc is added? disc included; use height only
    look_z = max(0.05, (bmx.z - 0) * 0.45)
    add_light("Key", 'AREA', (d * 1.6, -d * 1.6, d * 2.2), 900, (1.0, 0.95, 0.88), d * 1.5)
    add_light("Fill", 'AREA', (-d * 1.8, -d * 0.8, d * 1.0), 300, (0.85, 0.92, 1.0), d * 2)
    add_light("Rim", 'AREA', (d * 0.4, d * 1.9, d * 1.8), 700, (0.6, 1.0, 0.75), d)

    world = bpy.data.worlds.new("ForgeWorld")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.02, 0.03, 0.03, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.6
    scene.world = world

    cam_data = bpy.data.cameras.new("ForgeCam")
    cam = bpy.data.objects.new("ForgeCam", cam_data)
    scene.collection.objects.link(cam)
    cam.location = (d * 1.35, -d * 1.55, look_z + d * 0.75)
    cam.rotation_euler = (Vector((0, 0, look_z)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    scene.camera = cam

    scene.render.engine = 'CYCLES'
    scene.cycles.samples = SAMPLES
    scene.cycles.use_denoising = True
    scene.cycles.device = 'CPU'
    scene.render.resolution_x = RESOLUTION
    scene.render.resolution_y = RESOLUTION
    scene.render.filepath = os.path.join(OUTDIR, "preview.png")
    bpy.ops.render.render(write_still=True)
    preview = "preview.png"
    print(f"[forge] preview rendered {RESOLUTION}x{RESOLUTION} @{SAMPLES} samples")

# ------------------------------------------------- quality report
report = {
    "input": INPUT,
    "blenderVersion": bpy.app.version_string,
    "quadRemesh": QUAD_REMESH,
    "targetSizeMetres": TARGET_SIZE,
    "before": before,
    "after": lods["lod0"],
    "lods": lods,
    "doublesRemoved": doubles_removed,
    "quadRemeshed": remeshed,
    "quadRemeshFailed": remesh_failed,
    "smartUvUnwrapped": uv_done,
    "smartUvKeptTextured": uv_skipped,
    "materials": materials,
    "hasImageTextures": has_image_textures,
    "objectsWithoutMaterial": no_material,
    "preview": preview,
    "warnings": warnings,
    "seconds": round(time.time() - t_start, 1),
    "limitations": [
        "Draw calls are approximated as mesh objects x material slots; "
        "joining meshes is not done (would merge materials/parts).",
        "Decimate LODs are collapse-based: silhouette can degrade on "
        "thin parts; inspect preview before shipping.",
        "Smart UV is skipped where image textures exist, to avoid "
        "destroying authored UVs; texture baking is not performed.",
        "Quad remesh (Quadriflow) needs manifold meshes and loses "
        "material/UV data on remeshed objects.",
        "No rigging, animation, retopology-by-hand or texture painting; "
        "neural-mesh artifacts (blobs, fused parts) are not fixed.",
    ],
}
with open(os.path.join(OUTDIR, "quality_report.json"), "w") as f:
    json.dump(report, f, indent=2)
print(f"[forge] done in {report['seconds']}s -> {OUTDIR}")
print(json.dumps({"beforeTris": before["triangles"],
                  "lod0Tris": lods["lod0"]["triangles"],
                  "lod1Tris": lods["lod1"]["triangles"],
                  "lod2Tris": lods["lod2"]["triangles"],
                  "warnings": len(warnings)}))
