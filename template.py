"""Edit build_city and camera keys in the local copy. Units are miniature centimetres."""
import json
import math
import runpy
import sys
from pathlib import Path
import bpy
from mathutils import Vector

folder, first, last, mode = sys.argv[sys.argv.index('--')+1:]
folder = Path(folder)
city = json.loads(Path('city.json').read_text())['city']
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.name = city
cues = {}
if Path('cues.csv').exists():
    read_cues = runpy.run_path('cues.py')['read_cues']
    for name, frame, sample, action in read_cues('cues.csv'):
        scene.timeline_markers.new(name, frame=frame)
        cues[name] = frame
scene.frame_start, scene.frame_end = 1, 1440
scene.render.fps = 24
scene.render.engine = 'CYCLES'
scene.render.resolution_percentage = 100
scene.render.resolution_x, scene.render.resolution_y = (1920,1080) if mode=='final' else (640,360)
scene.cycles.samples = 64 if mode=='final' else 3
scene.cycles.use_denoising = True
scene.render.image_settings.file_format = 'PNG'
scene.world = bpy.data.worlds.new('Ambient sky')
scene.world.color = (.12,.16,.22)

def surface(name, rgb, metal, roughness):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    shader = m.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value = (*rgb,1)
    shader.inputs['Metallic'].default_value = metal
    shader.inputs['Roughness'].default_value = roughness
    return m

brass = surface('Aged brass', (.54,.26,.068), .78, .37)
slate = surface('Slate', (.018,.043,.05), .12, .58)

def gear(name, teeth, center, phase, turns):
    # A single closed annular mesh with alternating shoulders and tips.
    verts, faces = [], []
    radius = teeth / 10
    for i in range(teeth):
        for offset, delta in [(-.5,-.1),(-.31,-.1),(-.18,.09),(.18,.09),(.31,-.1)]:
            a = math.tau*(i+offset)/teeth
            for r,z in [(radius*.55,0),(radius+delta,0),(radius+delta,.24),(radius*.55,.24)]:
                verts.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(0,len(verts),4):
        j = (i+4)%len(verts)
        for k in range(4):
            n = (k+1)%4
            faces.append((i+k,j+k,j+n,i+n))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts,[],faces)
    mesh.flip_normals()
    obj = bpy.data.objects.new(name,mesh)
    scene.collection.objects.link(obj)
    obj.location = center
    mesh.materials.append(brass)
    bevel = obj.modifiers.new('Edge highlights','BEVEL')
    bevel.width, bevel.segments = .018, 2
    for frame in range(1,1441):
        obj.rotation_euler.z = phase + math.tau*turns*(frame-1)/1440
        obj.keyframe_insert('rotation_euler',index=2,frame=frame)
    return obj

def camera_key(frame, eye, focus, lens):
    cam.location = eye
    cam.rotation_euler = (Vector(focus)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
    cam.data.lens = lens
    cam.keyframe_insert('location',frame=frame)
    cam.keyframe_insert('rotation_euler',frame=frame)
    cam.data.keyframe_insert('lens',frame=frame)

def build_city():
    # Calibration only. Replace this function with researched landmarks and timed motion.
    if mode == 'final':
        raise RuntimeError('Replace the calibration scene before final export.')
    bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=12,depth=.6,location=(0,0,-.3))
    bpy.context.object.data.materials.append(slate)
    gear('Driver',24,(-1.6,0,.01),0,4)
    gear('Follower',16,(2.4,0,.01),math.pi/16,-6)
    camera_key(1,(2,-10,9),(0,0,0),46)
    camera_key(721,(-4,-9,7),(0,0,0),42)
    camera_key(1440,(2,-10,9),(0,0,0),46)

for eye, power, colour in [((-5,-4,9),1600,(1,.84,.67)),((3,6,6),1050,(.62,.8,1))]:
    bpy.ops.object.light_add(type='AREA', location=eye)
    lamp = bpy.context.object
    lamp.rotation_euler = (-Vector(eye)).to_track_quat('-Z','Y').to_euler()
    lamp.data.energy, lamp.data.color, lamp.data.size = power, colour, 6
bpy.ops.object.camera_add()
cam = scene.camera = bpy.context.object
build_city()
scene.frame_set(int(first))
bpy.ops.wm.save_as_mainfile(filepath=str(folder/'scene.blend'))
for frame in range(int(first),int(last)+1):
    scene.frame_set(frame)
    scene.render.filepath = str(folder/f'{frame:04d}.png')
    bpy.ops.render.render(write_still=True)
