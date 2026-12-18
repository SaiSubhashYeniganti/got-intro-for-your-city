"""Select background miniatures from local OSM GeoJSON or compressed Hyderabad rows."""
import argparse
import gzip
import json
from math import atan2, cos, floor, hypot, isfinite, radians, sin, sqrt
from pathlib import Path

def records(path):
    if path.name.endswith('.jsonl.gz'):
        with gzip.open(path, 'rt', encoding='utf-8') as stream:
            for line in stream:
                yield json.loads(line)
        return
    data = json.loads(path.read_text(encoding='utf-8'))
    if data.get('type') != 'FeatureCollection':
        raise ValueError('Expected a GeoJSON FeatureCollection')
    for i, f in enumerate(data['features']):
        g, p = f.get('geometry') or {}, f.get('properties') or {}
        if g.get('type') == 'Polygon':
            yield f.get('id', p.get('@id', i)), p.get('tags', p), g['coordinates'][0]

def positive(value):
    try:
        n = float(str(value).strip().lower().removesuffix('m'))
        return n if isfinite(n) and n > 0 else 0
    except ValueError:
        return 0

def select(rows, lon, lat, radius=12500, cell=104, clear=()):
    """Distances in metres. East is X and north is Y. Clear circles are x,y,r."""
    if not (-180 <= lon <= 180 and -90 < lat < 90 and radius > 0 and cell > 0):
        raise ValueError('Invalid centre, radius or cell size')
    scale = 111195*cos(radians(lat))
    winners = {}
    for uid, tags, ring in rows:
        if tags.get('building') in (None,'','no','construction','proposed','ruins','roof'):
            continue
        if len(ring)<4 or ring[0][:2]!=ring[-1][:2]:
            continue
        pts = [((p[0]-lon)*scale,(p[1]-lat)*111195) for p in ring]
        edges = [(b[0]-a[0],b[1]-a[1]) for a,b in zip(pts,pts[1:])]
        area = abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(pts,pts[1:])))/2
        if not isfinite(area) or area < 4:
            continue
        x,y = (sum(v)/len(edges) for v in zip(*pts[:-1]))
        if hypot(x,y)>radius or any(hypot(x-cx,y-cy)<=r for cx,cy,r in clear):
            continue
        height, levels = positive(tags.get('height')), positive(tags.get('building:levels'))
        if height:
            source = 'height'
        elif levels:
            height, source = 3*levels, 'levels'
        else:
            height, source = (6 if area<208 else 12 if area<554 else 21), 'area estimate'
        if height<=12 and area<=381:
            continue
        score = height/3 * area**.353
        key = floor(x/cell),floor(y/cell)
        if key in winners and winners[key]['score'] >= score:
            continue
        dx,dy = max(edges,key=lambda e:hypot(*e))
        winners[key] = dict(id=uid,x=x,y=y,area=area,height=height,source=source,
                            yaw=atan2(dy,dx),score=score)
    return [winners[k] for k in sorted(winners)]

def add_blocks(rows, material, scale=.001, base=0):
    """Batch oriented, stylised cuboids into one mesh in the active Blender scene."""
    import bpy
    verts, faces = [], []
    for b in rows:
        a = b['yaw']
        c,s = cos(a),sin(a)
        w = sqrt(b['area']*1.4)/2
        n = len(verts)
        for z in (0,b['height']):
            for dx,dy in ((-w,-w/1.4),(w,-w/1.4),(w,w/1.4),(-w,w/1.4)):
                verts.append(((b['x']+c*dx-s*dy)*scale,(b['y']+s*dx+c*dy)*scale,base+z*scale))
        for face in ((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):
            faces.append(tuple(n+i for i in face))
    mesh = bpy.data.meshes.new('OSM relief')
    mesh.from_pydata(verts,[],faces)
    mesh.materials.append(material)
    obj = bpy.data.objects.new('Background miniatures',mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--center',required=True,nargs=2,type=float,metavar=('LON','LAT'))
    parser.add_argument('--radius',type=float,default=12500)
    parser.add_argument('--cell',type=float,default=104)
    parser.add_argument('--clear',type=float,nargs=3,action='append',default=[],metavar=('X','Y','R'))
    opt = parser.parse_args()
    rows = select(records(opt.input),*opt.center,opt.radius,opt.cell,opt.clear)
    if not rows:
        parser.error('No eligible buildings. Check coordinates, coverage and filters.')
    with opt.output.open('x',encoding='utf-8') as stream:
        json.dump(dict(center=opt.center,credit='© OpenStreetMap contributors https://www.openstreetmap.org/copyright',blocks=rows),stream,allow_nan=False)
    print(len(rows),'miniatures selected')
