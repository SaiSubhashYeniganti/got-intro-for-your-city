"""Draw a city-scale, north-up route from user-reviewable points. No network calls."""
from html import escape
import json
from math import cos, radians
from pathlib import Path
import sys

def draw(project):
    city = json.loads((project/'city.json').read_text(encoding='utf-8'))['city']
    stops = json.loads((project/'stops.json').read_text(encoding='utf-8'))
    if not 2 <= len(stops) <= 12:
        raise ValueError('Supply 2–12 stops in travel order.')
    points = []
    for stop in stops:
        lon,lat = float(stop['lon']),float(stop['lat'])
        if not (-180<=lon<=180 and -90<lat<90):
            raise ValueError('Check coordinates')
        points.append((lon,-lat))
    factor = cos(radians(points[0][1]))
    xs = [((x-points[0][0]+180)%360-180)*factor for x,y in points]
    ys = [y for x,y in points]
    scale = 490/max(max(xs)-min(xs),max(ys)-min(ys),1e-9)
    coords = [(300+(x-(max(xs)+min(xs))/2)*scale,300+(y-(max(ys)+min(ys))/2)*scale) for x,y in zip(xs,ys)]
    line = ' '.join(f'{x:.2f},{y:.2f}' for x,y in coords)
    pins, legend = [], []
    for i,((x,y),stop) in enumerate(zip(coords,stops),1):
        label = escape(str(stop['name']))
        pins.append(f'<g transform="translate({x},{y})"><title>{label}</title><circle r="16" fill="#ffd291" stroke="#112a32" stroke-width="2"/><text text-anchor="middle" y="6" fill="#112a32">{i}</text></g>')
        legend.append(f'<li><a href="https://www.openstreetmap.org/?mlat={float(stop["lat"])}&amp;mlon={float(stop["lon"])}#map=16/{float(stop["lat"])}/{float(stop["lon"])}">{label}</a><p>{escape(str(stop.get("handoff","")))}</p></li>')
    html = f"""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>{escape(city)} · Route</title><style>
body{{background:#10252e;color:#f7efdc;font:17px system-ui;margin:5vw auto;padding:0 5vw;max-width:1100px}}
h1{{font:3rem Georgia}}a{{color:#ffd291}}p{{color:#bcd5d7;font-size:.95rem;margin:.3rem 0 1rem}}
main{{display:grid;grid-template-columns:55% 1fr;gap:2rem;align-items:center}}
svg{{background:#16343c;width:100%;border-radius:1rem}}@media(max-width:700px){{main{{display:block}}}}
</style><h1>{escape(city)}</h1><p>Proposed camera path · North up · Straight lines between stops. Open a place to check the map.</p>
<main><svg viewBox="0 0 600 600" role="img" aria-label="Numbered route"><polyline points="{line}" fill="none" stroke="#e4af73" stroke-width="3" stroke-dasharray="8 6"/>{''.join(pins)}</svg><ol>{''.join(legend)}</ol></main>
<p>Which stops would you keep, replace or reorder?</p>"""
    out = project/'route.html'
    out.write_text(html,encoding='utf-8')
    return out

if __name__=='__main__':
    print(draw(Path(sys.argv[1])))
