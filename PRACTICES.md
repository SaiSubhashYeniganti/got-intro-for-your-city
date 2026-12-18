# Good practices for a city intro

## Requirements

- Wait for human agreement on places, visual direction, the moving look test, storyboard, rough cut and major scenes. Offer batch review after two approved scenes. Record the decision, version and requested changes in REVIEW.md. Never infer agreement from silence.
- Keep all tests at preview resolution. Show the entire cut with sound and titles. Only the user's explicit approval of that version permits high-resolution work. Revisit affected approvals after changes.
- Ground landmarks in references. Record sources and estimates. Keep custom landmark models separate from background blocks and credit the map. Never invent a review or claim an unverified height.

## Guidelines to adapt

### Let the city choose its colours

Collect at least two references per option, ideally one street-level view and one close material study. Include current photos, a historic source where useful and local perspectives. Show images or direct links, explain what each contributes, and give the user a choice of three distinct treatments. Use the same landmark and camera angle for fair comparison. Include a daylight cue, a surface, a palette with swatches and a potential drawback for each.

Hyderabad's pearl gave the eye a moving point to follow. Blackened metal and fine silver lines came from Bidri craft. Equally bright highlights across stone and metal can make both look plastic. Limit the brightest reflection to the object the eye should follow.

For a garden district, try greens, terracotta, granite and painted iron. Echo the curve of an arched window in the lettering. Try filtered light on textured stone and sharper reflections on glazing. If the palette could move unchanged to another city, revisit the references.

### Storyboard the connections

A storyboard shows a sequence of framed views. An animatic plays those frames or simple geometry to sound. Start with a map and storyboard before investing in the full animatic. Give each stop an arrival, a recognisable hold and a departure.

| Shot | What starts it | What the viewer follows | Cut check |
| --- | --- | --- | --- |
| Hyderabad bridge | First cable pulls taut | 26 attacks draw 52 cables in pairs | Last diagonal meets the next skyline at the same angle |
| Harbour | A mooring line tightens | A crane swings toward a clock tower | Match the boom to the minute hand |

These are examples to adapt. Trace each handoff on the map. When compressing distance, reveal the route on the miniature or use a deliberate visual match. Avoid implying an invented railway connection. At a scale change, compare the tracked object's screen position, size, velocity, light direction and horizon on both sides. Watch the join muted, then with the score.

### Blender lessons

- Block the camera first. Start at a fixed focal length. If a move feels rushed, separate the descent, tilt and zoom. Check that the whole roofline, steps and mechanism remain visible on a phone.
- Use linked meshes for repeated parts and batch distant buildings. Separate editable collections for architecture, moving pieces, terrain, type, cameras and lights. Save the random seed. Test missing files from a clean checkout.
- Give the mechanism a visible driver. Opposing gears rotate in opposite directions in inverse proportion to tooth count. A rolling wheel travels radius times rotation in radians. Keep the bearing housing stationary. Inspect clearances at contact, mid-travel, lock and shutter endpoints. Check for apparent backward motion at playback speed.
- If a gear's first contact disappears in shadow, try a soft bounce. Inspect shadow detail before increasing global exposure. Check glass at oblique angles, leaf silhouettes and wood grain orientation. Compare Cycles denoising in motion, especially around cables.
- At 24 fps and 48 kHz, each frame spans 2,000 audio sample frames. Keep accents and animation on one clock. Listen to the encoded AAC in mono and on phone speakers. Shape local-script lettering in whole words and review spelling with a fluent reader where possible.

### Six suggested review roles

Start with one agent doing a single pass over the relevant questions. For a larger project, optionally split these six roles across independent reviewers. Record who actually reviewed what.

| Role | Question |
| --- | --- |
| Local geography and architecture | Can I recognise the place with its label hidden? |
| Materials and lighting | Where does an artificial reflection distract from the subject? |
| Mechanical motion | Can I trace the force through the moving parts? |
| Camera and continuity | Where do I lose the object or sense of direction? |
| Music and sound | Does the crescendo survive mono playback and the final encode? |
| Language and mobile readability | Is every sign correct and readable before the camera leaves? |

When using a team, ask for independent notes before sharing others' findings. Identify a frame, a visible or audible problem, a proposed change and a retest. Human viewers make the creative decisions.

## Map recipe

Get a local [OpenStreetMap](https://www.openstreetmap.org/) building extract. For a small area, zoom to a neighbourhood in [Overpass Turbo](https://overpass-turbo.eu/), run the query below and export GeoJSON. Use a regional extract and a local converter for large areas. Record the source, bounds, retrieval date and attribution. Keep the underlying extract local.

```
[out:json][timeout:25];
way["building"]({{bbox}});
out geom;
```

Example for a crop around Charminar, after putting the exported file under local/hyd. Replace the centre with longitude then latitude for your city.

```sh
python3 miniatures.py local/hyd/buildings.geojson local/hyd/blocks.json --center 78.4747 17.3616 --radius 1500 --cell 104 --clear 0 0 100
```

The starter uses closed Polygon outer rings and a local flat projection. It omits holes, MultiPolygons and unusual height formats. Prefer positive height in metres, otherwise estimate three metres per tagged floor. With neither tag, use an area-based estimate of two, four or seven floors. Inspect the source field. Rank candidates by equivalent floors × footprint area in square metres raised to 0.353. Keep one winner per grid cell and orient it along its longest edge. This adapts Hyderabad's floor-based ranking to use metric heights. It does not reproduce the original count.

The 104 m grid is a starting point. Compare denser and sparser crops. Repeat --clear with east, north and radius in metres to reserve landmark centres. Before final placement check actual extents against shoreline polygons, major roads, travel paths and landmark silhouettes. The helper only clears centres inside circles. Apply site-specific masks separately. Preserve observed heights and positions in the input even if you exaggerate the relief for readability.

Inside the local build_city function, after creating a material, load the helper copied by film.py init. Adjust scale and base for the model. Use a separate terrain pass for elevation.

```python
import runpy
blocks = json.loads(Path('blocks.json').read_text(encoding='utf-8'))['blocks']
runpy.run_path('miniatures.py')['add_blocks'](blocks, slate, scale=.001, base=0)
```

Include Map © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) with the film and preserve the data source and licence notes.
