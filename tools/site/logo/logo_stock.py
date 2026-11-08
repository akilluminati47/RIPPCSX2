"""RIPPCSX2's mark, at PCSX2's icon's own angle and framing (logo_stock.py, 11/08): PCSX2's own emblem (its five blocks, read off PCSX2's app icon and squared to their grid, one unit = one
strip) standing in a pool of blood, seen from the icon's own angle, for Ripto's link. Blender 5.1, Cycles, transparent.
blender -b --python emblem_blood.py -- <out.png> [size samples]"""
import math
import random
import sys

import bpy
import bmesh
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:]
OUT = argv[0]
SIZE, SAMPLES = (int(argv[1]), int(argv[2])) if len(argv) > 2 else (1024, 192)
CHECK = 'check' in argv  # the blocks alone, flat white, to lay over the stock icon's mask
random.seed(1666)

import json
import os
HERE = os.path.dirname(os.path.abspath(__file__))
SHAPES = json.load(open(os.path.join(HERE, 'emblem_shapes.json')))
CAM = json.load(open(os.path.join(HERE, 'cam_fit_joint.json')))  # PCSX2's icon's own camera, fitted to its silhouette
COLORS = json.load(open(os.path.join(HERE, 'colors.json')))      # each piece's top and side, read off the icon
POOL = json.load(open(os.path.join(HERE, 'pool.json')))          # make_pool.py: the floor the blocks stand on
LIFT = json.load(open(os.path.join(HERE, 'top_lift.json')))      # each top's own colour glowing a little, so its brightest channel measures as the icon's (the hue never moves)
TALL = CAM['height']  # the blocks' height, one strip being 1, as the icon's sides show (fitted)
FOOT = 0.05           # how far each block goes down into the blood

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene


def srgb(c):
    return tuple(((v / 255) ** 2.2) for v in c) + (1.0,)


def principled(name, color, rough, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = color
    b.inputs['Roughness'].default_value = rough
    b.inputs['Coat Weight'].default_value = coat
    return m, b


# blood
blood, bb = principled('blood', (0.085, 0.0, 0.002, 1), 0.05, 1.0)
bb.inputs['Coat Roughness'].default_value = 0.02
bb.inputs['Subsurface Weight'].default_value = 0.15
bb.inputs['Subsurface Radius'].default_value = (0.6, 0.05, 0.02)
nt = blood.node_tree
tc = nt.nodes.new('ShaderNodeTexCoord')
nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 0.6; nz.inputs['Detail'].default_value = 2.0
bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.05
nt.links.new(tc.outputs['Object'], nz.inputs['Vector']); nt.links.new(nz.outputs['Fac'], bump.inputs['Height'])
nt.links.new(bump.outputs['Normal'], bb.inputs['Normal']); nt.links.new(bump.outputs['Normal'], bb.inputs['Coat Normal'])


def wet_mix(name, base_node_color, rough, coat=0.35, splash=0.0):
    """A block material: its colour, blood wicked up from the pool and running down from the top edges."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    dry = n['Principled BSDF']
    dry.inputs['Base Color'].default_value = base_node_color
    dry.inputs['Roughness'].default_value = rough
    dry.inputs['Coat Weight'].default_value = coat
    wet = n.new('ShaderNodeBsdfPrincipled')
    wet.inputs['Base Color'].default_value = (0.17, 0.0, 0.004, 1)
    wet.inputs['Roughness'].default_value = 0.07
    wet.inputs['Coat Weight'].default_value = 0.9
    tco = n.new('ShaderNodeTexCoord')
    sep = n.new('ShaderNodeSeparateXYZ')
    gpos = n.new('ShaderNodeNewGeometry')
    l.new(gpos.outputs['Position'], sep.inputs['Vector'])  # 11/08: world height (each block's origin is at its middle)
    # wicked up: under a ragged line a little above the pool
    wn = n.new('ShaderNodeTexNoise'); wn.inputs['Scale'].default_value = 1.4
    l.new(tco.outputs['Object'], wn.inputs['Vector'])
    wh = n.new('ShaderNodeMath'); wh.operation = 'MULTIPLY_ADD'; wh.inputs[1].default_value = 0.07; wh.inputs[2].default_value = 0.03  # a thin wet line at the blood
    l.new(wn.outputs['Fac'], wh.inputs[0])
    wick = n.new('ShaderNodeMath'); wick.operation = 'LESS_THAN'
    l.new(sep.outputs['Z'], wick.inputs[0]); l.new(wh.outputs[0], wick.inputs[1])
    # runs: narrow columns along x and y, each its own length down from the top
    dn = n.new('ShaderNodeTexNoise'); dn.inputs['Scale'].default_value = 7.0; dn.inputs['Detail'].default_value = 0.0
    mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.0, 1.0, 0.0)
    l.new(tco.outputs['Object'], mp.inputs['Vector']); l.new(mp.outputs['Vector'], dn.inputs['Vector'])
    dl = n.new('ShaderNodeMapRange')
    dl.inputs['From Min'].default_value = 0.68; dl.inputs['From Max'].default_value = 0.8
    dl.inputs['To Min'].default_value = 0.0; dl.inputs['To Max'].default_value = TALL * 0.5
    l.new(dn.outputs['Fac'], dl.inputs['Value'])
    ft = n.new('ShaderNodeMath'); ft.operation = 'SUBTRACT'; ft.inputs[0].default_value = TALL
    l.new(sep.outputs['Z'], ft.inputs[1])
    run = n.new('ShaderNodeMath'); run.operation = 'LESS_THAN'
    l.new(ft.outputs[0], run.inputs[0]); l.new(dl.outputs['Result'], run.inputs[1])
    # a run only on the sides, never across the whole top: top faces keep their colour but for a few pools
    nrm = n.new('ShaderNodeSeparateXYZ')
    geo = n.new('ShaderNodeNewGeometry')
    l.new(geo.outputs['Normal'], nrm.inputs['Vector'])
    side = n.new('ShaderNodeMath'); side.operation = 'LESS_THAN'; side.inputs[1].default_value = 0.6
    l.new(nrm.outputs['Z'], side.inputs[0])
    run_side = n.new('ShaderNodeMath'); run_side.operation = 'MULTIPLY'
    l.new(run.outputs[0], run_side.inputs[0]); l.new(side.outputs[0], run_side.inputs[1])
    # a few splashes on the tops
    sp = n.new('ShaderNodeTexVoronoi'); sp.inputs['Scale'].default_value = 0.55
    l.new(tco.outputs['Object'], sp.inputs['Vector'])
    spl = n.new('ShaderNodeMath'); spl.operation = 'LESS_THAN'; spl.inputs[1].default_value = splash  # 11/08: none on the tops
    l.new(sp.outputs['Distance'], spl.inputs[0])
    m1 = n.new('ShaderNodeMath'); m1.operation = 'MAXIMUM'
    l.new(wick.outputs[0], m1.inputs[0]); l.new(run_side.outputs[0], m1.inputs[1])
    m2 = n.new('ShaderNodeMath'); m2.operation = 'MAXIMUM'
    l.new(m1.outputs[0], m2.inputs[0]); l.new(spl.outputs[0], m2.inputs[1])
    mix = n.new('ShaderNodeMixShader')
    l.new(m2.outputs[0], mix.inputs['Fac'])
    l.new(dry.outputs['BSDF'], mix.inputs[1]); l.new(wet.outputs['BSDF'], mix.inputs[2])
    l.new(mix.outputs['Shader'], n['Material Output'].inputs['Surface'])
    return m


def extrude(name, rings, top_mat, side_mat, tall, bevel=0.06):
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '2D'
    cu.fill_mode = 'BOTH'
    cu.extrude = (tall + FOOT) / 2 - bevel
    cu.bevel_depth = bevel
    cu.bevel_resolution = 3
    cu.offset = -bevel
    for pts in rings:
        sp = cu.splines.new('POLY')
        sp.points.add(len(pts) - 1)
        for q, (x, y) in zip(sp.points, pts):
            q.co = (x, y, 0, 1)
        sp.use_cyclic_u = True
    ob = bpy.data.objects.new(name, cu)
    ob.location.z = (tall - FOOT) / 2  # top at the fitted height, foot a little under the blood
    sc.collection.objects.link(ob)
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    bpy.ops.object.convert(target='MESH')
    ob = bpy.context.object
    ob.data.materials.append(top_mat)
    ob.data.materials.append(side_mat)
    for f in ob.data.polygons:
        f.material_index = 0 if f.normal.z > 0.75 else 1
        f.use_smooth = f.normal.z <= 0.75
    ob.select_set(False)
    return ob


flat = None
if CHECK:
    flat = bpy.data.materials.new('flat')
for piece in SHAPES:
    ox, oy = CAM['offsets'][piece['name']]
    rings = [[(x + ox, y + oy) for x, y in ring] for ring in piece['rings']]
    c = COLORS[piece['name']]
    top = flat or wet_mix('top_' + piece['name'], srgb(c['top']), 0.3)
    if not CHECK:
        dry = top.node_tree.nodes['Principled BSDF']
        dry.inputs['Emission Color'].default_value = srgb(c['top'])
        dry.inputs['Emission Strength'].default_value = LIFT[piece['name']]
    side = flat or wet_mix('side_' + piece['name'], srgb([min(255, v * 1.6) for v in c['side']]), 0.55, coat=0.05)  # solid, matte: the icon's dark sides
    extrude(piece['name'], rings, top, side, TALL)


# ---------------------------------------------------------------- the pool, wider than the mark, and spatter
def blob(cx, cy, rx, ry, wobble, n=128, seed=0):
    rnd = random.Random(seed)
    k = [(rnd.uniform(0.5, 1.0) * wobble, rnd.uniform(0, 6.28), f) for f in (3, 4, 5, 7, 9, 13)]
    return [(cx + rx * (1 + sum(w * math.sin(f * 2 * math.pi * i / n + p) for w, p, f in k) / len(k)) * math.cos(2 * math.pi * i / n),
             cy + ry * (1 + sum(w * math.sin(f * 2 * math.pi * i / n + p) for w, p, f in k) / len(k)) * math.sin(2 * math.pi * i / n)) for i in range(n)]


def puddle(name, pts, depth, bevel):
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '2D'; cu.fill_mode = 'BOTH'
    cu.extrude = max(0.0, depth / 2 - bevel); cu.bevel_depth = bevel; cu.bevel_resolution = 4
    sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for q, (x, y) in zip(sp.points, pts):
        q.co = (x, y, 0, 1)
    sp.use_cyclic_u = True; sp.use_smooth = True
    ob = bpy.data.objects.new(name, cu)
    sc.collection.objects.link(ob)
    ob.data.materials.append(blood)
    return ob


if not CHECK:
    puddle('pool', [tuple(p) for p in POOL['pool']], 0.08, 0.035)
    for i, d in enumerate(POOL['drops']):
        puddle('drop%d' % i, [tuple(p) for p in d], 0.04, 0.016)

# ---------------------------------------------------------------- light, world, camera at the icon's angle
world = bpy.data.worlds.new('dark'); sc.world = world; world.use_nodes = True
world.node_tree.nodes['Background'].inputs['Color'].default_value = (0.006, 0.006, 0.009, 1)


def area(name, loc, energy, size, color, target=(0, 0, 0)):
    li = bpy.data.lights.new(name, 'AREA'); li.energy, li.size, li.color = energy, size, color
    ob = bpy.data.objects.new(name, li); ob.location = loc
    ob.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    sc.collection.objects.link(ob)


area('key', (-9, -6, 13), 2300, 7, (0.95, 0.96, 1.0))
area('rim', (11, 12, 1.1), 1300, 3.5, (1.0, 0.08, 0.05), target=(0, 0, 0.3))
area('fill', (10, -8, 5), 700, 6, (0.5, 0.58, 0.85))
area('strip', (-3, -14, 16), 420, 10, (0.9, 0.92, 1.0))

from mathutils import Quaternion
cam_d = bpy.data.cameras.new('cam'); cam_d.type = 'PERSP'
cam_d.sensor_fit = 'HORIZONTAL'; cam_d.sensor_width = 36.0
cam_d.lens = CAM['focal_px_at_512'] / 512.0 * 36.0
cam_d.clip_start, cam_d.clip_end = 0.1, 200.0
cam = bpy.data.objects.new('cam', cam_d)
az, el = math.radians(CAM['az']), math.radians(CAM['el'])
look = Vector(CAM['target'])
cam.location = look + CAM['dist'] * Vector((math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)))
q = (look - cam.location).to_track_quat('-Z', 'Y') @ Quaternion((0, 0, 1), math.radians(CAM['roll']))
cam.rotation_mode = 'QUATERNION'; cam.rotation_quaternion = q
sc.collection.objects.link(cam); sc.camera = cam

sc.render.engine = 'CYCLES'; sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True
if CHECK:
    sc.render.engine = 'BLENDER_WORKBENCH'
    sc.display.shading.light = 'FLAT'; sc.display.shading.color_type = 'SINGLE'; sc.display.shading.single_color = (1, 1, 1)
sc.render.film_transparent = True
sc.render.resolution_x = sc.render.resolution_y = SIZE
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
sc.view_settings.view_transform = 'Standard'
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print('RENDERED', OUT)
