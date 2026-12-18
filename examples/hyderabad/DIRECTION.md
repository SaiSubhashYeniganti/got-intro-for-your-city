# Hyderabad example brief

Use this example only for Hyderabad. For another city, start with the [general prompt](../../PROMPT.md).


This reusable brief combines creative decisions from the [Hyderabad film](https://x.com/saiyeniganti/status/2132312326116385243) with suggested practices for new projects. The checkpoints below apply to the new project. It was written retrospectively.

## Copy from here

Direct and build a 60-second cinematic portrait of Hyderabad in Blender. Make someone who grew up here recognise home before the first place name appears. Someone who has never visited should feel the scale of the city and want to see it for themselves.

### Find the city

Research the landmarks from several angles. Check the silhouettes, proportions, approach roads, shorelines and skyline against photographs and maps. Record sources and permissions as you work. Use OpenStreetMap footprints and elevation data to establish geography. Where heights are missing, mark your estimates in the project notes. Model the landmarks individually. Simplify the background enough to keep each landmark legible.

Choose views of Kokapet that favour completed towers. Keep recognisable residential silhouettes and omit individual apartment names. Let buses, cars, pedestrians and changing window lights establish scale without drawing attention away from the architecture.

For OpenStreetMap background miniatures, rank nearby candidates by height and footprint area. Start with one winner per roughly 104 m square. Prefer mapped heights, flag estimates and preserve the longest-edge orientation. Check roads, water and landmark clearances. Adjust density to the city. Follow the map recipe in PRACTICES.md when available.

### Give the film a visual identity

Open close enough to see Charminar reflected in a pearl. Let its four minarets resolve as the camera moves. Build a miniature mechanical city with dark Bidri-inspired inlay, aged wood, fine silver lines and restrained brass. Reserve the strongest highlight for the pearl. Stone, water, glass and metal should respond differently to the same light. Inspect a moving shot for plastic-looking reflections.

Stay inside the 3D world throughout. Use photographs as reference. Keep software names, crew credits and explanatory overlays out of the picture. Place names should be short and readable on a phone.

### Choreograph one journey

Plan the route and musical accents together before detailed modelling. Start at Charminar, open out onto the map, cross Hussain Sagar past the Buddha, Prasads and the Secretariat, then travel west through Durgam Cheruvu, Cyber Towers, the Financial District and Kokapet. Return to the pearl so the ending can flow into the opening.

For every handoff between places, identify what the viewer is following. Carry a road, reflection, moving object or architectural curve across the cut. Match screen direction and speed. Give each landmark a moment when its silhouette is clear. Avoid a succession of identical upward reveals. Show the drive engaging, the structure moving and the mechanism settling under weight.

Use Blender’s Python API to build editable scenes. Separate the city data, landmark geometry, mechanical rigs, camera paths, materials and musical cues so a change to one shot does not require rebuilding the film.

### Make the music drive the picture

Use [Ramin Djawadi’s Main Title](https://music.apple.com/us/song/1440799057) as the default reference. The listening link and credit grant no permission to reuse music. Use only a local recording cleared for the intended use. Follow AUDIO.md when available. If the file is missing, continue with silent visual previews. If the user chooses to compose instead, follow the optional 24-bar guide in AUDIO.md and agree on a new motif and short musical sketch first. For either choice, mark accents from the actual mix in cues.csv and align contact keyframes with the resulting Blender markers. Verify the beginning, middle and end in the encoded preview before full-cut approval.

Give the score and animation a shared cue sheet. At Durgam Cheruvu, draw the 52 bridge stays into tension in pairs across 26 musical attacks. Let the viewer hear the pattern and then anticipate the next cable. Use mechanical clicks, distant traffic and water sparingly. Check that the score stays powerful and clear on phone speakers without clipping.

### Pause for human review at each phase

For fewer interruptions, offer to present the look test and storyboard together, then the rough cut and first scene together. Get agreement to group them first. Record decisions for each item separately. Always keep final preview approval explicit.

Show the user a labelled version at each checkpoint. Explain what changed and ask for approval or revisions. Wait for their explicit approval before advancing. If they request changes, revise and show the updated version again. Silence and agent reviews do not count as user approval.

1. **Places.** Research the city online first. Check current photos, maps and local names. Propose a shortlist of landmarks and alternatives with a mapped route and a reason for each. Ask the user what to add, remove or prioritise. Agree on the stops before choosing the look.
2. **Visual references.** Present multiple distinct treatments for the same place before modelling. Aim for three options with two linked visual references each. Explain how local craft, architecture, climate or vegetation inspired the colour swatches, material finishes, scale and light. Recommend one and let the user choose or combine them.
3. **Moving look test.** Once the user chooses, make a short low-resolution Blender demo, typically 5–9 seconds. Include a recognisable landmark, visible mechanism, camera move, music cue and a glimpse of the transition. Ask specifically about colours, reflections, speed and local identity. Revise until approved.
4. **Storyboard.** Share a thumbnail sequence with frame ranges, camera arrows, mechanical actions, musical cues and the object connecting each pair of places. Trace the route on the map. Agree on it before building the full moving edit.
5. **Motion and pacing.** Show a rough, low-resolution edit with sound. Review the camera path, transitions, landmark order and musical build.
6. **Major scenes.** Show each major scene at low resolution with its entrance, exit and sound. Ask the user what feels right and what needs changing. Apply their feedback and get explicit approval before starting the next major scene.

   After the user approves the first two major scenes, summarise the creative decisions you’ll carry forward and ask, “Would you like me to apply this feedback to all remaining scenes and show you the complete low-resolution cut, or keep reviewing one scene at a time?”

   Continue scene by scene unless the user explicitly chooses to proceed in a batch. Batch approval covers only the remaining low-resolution scene previews. Always pause for the full-cut review below.
7. **Full low-resolution cut.** Show the entire film with titles, effects and the intended mix. Ask the user to approve this specific version for high-resolution rendering. Until they explicitly agree, keep every render at preview resolution, including stills and test shots. If the creative edit changes, submit a revised low-resolution cut for approval.
8. **Final master.** After rendering, show the finished film to the user for a final picture and sound review before release.

### Review with one agent or a team

1. One agent can check local accuracy, lighting, mechanical motion, camera continuity, sound and mobile lettering in a single pass. Six independent specialists are an optional way to divide those questions. Report only the reviews actually performed.
2. Ask for the exact frame or musical cue where the illusion breaks, what the viewer notices and one proposed fix. For local recognition, hide labels. For camera continuity, mute the film. For the crescendo, listen without picture. Then watch the complete film uninterrupted.
3. Compare revisions against the earlier pass. Keep a short record of the creative decision, the problem it solved and the test that confirmed it. Prioritise fixes that change what the audience sees or feels.

### Deliver

Only after the user approves the full low-resolution cut, render 1,440 frames at 24 fps in 1920 × 1080 or higher. Deliver an editable Blender project, source scripts, asset manifest, permitted audio stems, high-quality master and social MP4. Include map attribution and asset credits with the release. Check missing textures, duplicate or dropped frames, title legibility, audio sync and the loop on a phone and a large screen. Test the documented build in a clean folder and flag any missing dependencies.
