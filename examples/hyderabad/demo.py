"""Build a self-contained Charminar study in a fresh background Blender process."""
from pathlib import Path
from math import pi, cos, sin
import runpy
import sys
import tempfile
import os
import bpy
import numpy as np
from mathutils import Vector

if not bpy.app.background or '--' not in sys.argv:
    raise RuntimeError('Launch via python3 film.py demo')
target = Path(sys.argv[sys.argv.index('--')+1]).resolve()
target.mkdir(parents=True, exist_ok=False)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.render.resolution_x, scene.render.resolution_y = 640, 360
scene.render.resolution_percentage = 100
scene.cycles.samples = 6
scene.cycles.use_denoising = True
scene.frame_start, scene.frame_end, scene.render.fps = 1, 144, 24
scene.world = bpy.data.worlds.new('Evening')
scene.world.use_nodes = True
scene.world.node_tree.nodes.get('Background').inputs[0].default_value = (.008,.023,.047,1)

def material(name, rgb, metal=0, rough=.4):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.diffuse_color = (*rgb,1)
    node = m.node_tree.nodes.get('Principled BSDF')
    node.inputs['Base Color'].default_value = m.diffuse_color
    node.inputs['Metallic'].default_value = metal
    node.inputs['Roughness'].default_value = rough
    return m

stone = material('Limestone',(.58,.41,.24))
ivory = material('Ivory',(.91,.78,.56))
gold = material('Brass',(.78,.37,.072),.8,.25)
copper = material('Copper',(.32,.105,.045),.7)
ink = material('Midnight',(.009,.024,.04),.18)
meshes = {}
script = Path(__file__).resolve().with_name('pearl_mesh.py')
with tempfile.TemporaryDirectory() as tmp:
    previous = Path.cwd()
    try:
        os.chdir(tmp)
        runpy.run_path(str(script),run_name='__main__')
        for p in Path('assets/maquette').glob('*.npz'):
            mesh = bpy.data.meshes.new(p.stem)
            with np.load(p) as data:
                mesh.from_pydata(data['v'].tolist(),[],data['tri'].tolist())
                for mat in (stone,ivory,gold,copper,ink,ivory,ivory,ink,gold,ivory):
                    mesh.materials.append(mat)
                mesh.polygons.foreach_set('material_index',data['m'].astype('int32'))
                mesh.polygons.foreach_set('use_smooth',data['s'].astype('bool'))
            mesh.update()
            meshes[p.stem] = mesh
    finally:
        os.chdir(previous)

def place(name,xyz=(0,0,0),angle=0,parent=None):
    obj = bpy.data.objects.new(name,meshes.get(name))
    scene.collection.objects.link(obj)
    obj.parent = parent
    obj.location = xyz
    obj.rotation_euler.z = angle
    return obj

def key(obj, field, axis, start, end, a, b):
    for frame,value in [(start,a),(end,b)]:
        getattr(obj,field)[axis] = value
        obj.keyframe_insert(field,index=axis,frame=frame)

bpy.ops.mesh.primitive_cylinder_add(vertices=128,radius=65,depth=2,location=(0,0,-1.72))
bpy.context.object.data.materials.append(ink)
place('plaza')
for radius in (20,20.45,30,43):
    bpy.ops.mesh.primitive_torus_add(major_segments=160,major_radius=radius,minor_radius=.06,location=(0,0,-.7))
    bpy.context.object.data.materials.append(gold)
for i in range(4):
    angle = i*pi/2
    offset = [3,9,6,0][i]
    root = place('Quarter',angle=angle)
    pivot = place('Hinge',(0,-10,0),parent=root)
    place('gate',(0,10,0),parent=pivot)
    key(pivot,'rotation_euler',0,1+offset,52+offset,pi/2,0)
    for j,part in enumerate(['gallery','parapet','chhatri']):
        obj = place(part,(0,-10 if j==2 else 0,0),parent=root)
        key(obj,'location',2,44+9*j+offset,78+10*j+offset,-[16,20,24][j],0)
    stack = place('Minaret',(10,-10,0),parent=root)
    for j,part in enumerate(['pier','double_balcony','shaft0','shaft1','cupola']):
        obj = place(part,parent=stack)
        start = 1+offset+17*j
        for frame in range(1,145):
            depth = 0
            for k,h in enumerate([10.82,4.9,8.76,6.72,7.1][:j+1]):
                u = min(1,max(0,(frame-1-offset-17*k)/43))
                depth += h*(1-u*u*(3-2*u))
            obj.location.z = -depth
            obj.keyframe_insert('location',index=2,frame=frame)
        key(obj,'rotation_euler',2,start,start+43,(-1)**j*.62,0)
key(place('vault'),'location',2,28,88,-24,0)

for eye,power,color in [((-32,-38,56),51000,(1,.79,.57)),((30,12,41),43000,(.54,.76,1)),((0,0,8),600,(1,.44,.12))]:
    bpy.ops.object.light_add(type='AREA',location=eye)
    lamp = bpy.context.object
    lamp.data.energy, lamp.data.color, lamp.data.size = power,color,6 if eye[2]<10 else 27
    lamp.rotation_euler = (Vector((0,0,16))-Vector(eye)).to_track_quat('-Z','Y').to_euler()

bpy.ops.object.camera_add()
cam = scene.camera = bpy.context.object
cam.data.lens = 42
for frame in range(1,145):
    t = (frame-1)/143
    u = t*t*(3-2*t)
    a = -.34+u*.91
    r = 77+29*u
    cam.location = (r*sin(a),-r*cos(a),60-9*u)
    cam.rotation_euler = (Vector((0,0,17*u))-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.keyframe_insert('location',frame=frame)
    cam.keyframe_insert('rotation_euler',frame=frame)
scene.frame_set(144)
scene.render.filepath = '//frames/'
bpy.ops.wm.save_as_mainfile(filepath=str(target/'Charminar.blend'))
scene.render.filepath = str(target/'preview.png')
bpy.ops.render.render(write_still=True)
