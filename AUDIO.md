# Game of Thrones theme

The default music reference is **[Main Title by Ramin Djawadi](https://music.apple.com/us/song/1440799057)** from *Game of Thrones (Music From the HBO Series)*. The link is for listening. The recording is not included, downloaded or licensed by this project.

## Without a music file

Start with the map and the first visual tests. The preview runner uses silence when audio is missing. It labels those previews as silent and gives them no final approval ID. Choose the music before locking the edit.

## With an authorised recording

Give your agent a local audio file you have permission to use and agree on the starting point. For a passage starting 12 seconds into a file with at least 72 seconds of audio, run this from the checkout.

```sh
python3 film.py music local/mumbai "/path/to/authorised-track.wav" --start 12
```

The command converts one minute to stereo 48 kHz PCM mix.wav using FFmpeg. It refuses to overwrite a mix or accept a short passage. Keep the source file outside the checkout. For another selection, move the old mix to a safe location first. You can also supply a different cleared recording.

Map accents in the chosen passage to frames. The Hyderabad bridge example shows the method. Its cue times do not automatically match your recording. Listen for abrupt cuts and prepare a smooth ending before presenting the complete preview.

For a partial preview, excerpt.wav overrides mix.wav. Use exactly 2,000 stereo sample frames per video frame. Full previews use mix.wav. After adding or changing music, show the complete cut with sound for approval.

## Sync the Game of Thrones theme to your city

1. **Choose the passage by ear.** Listen to the exact authorised recording. Compare two starts with the user. Pick a strong first pulse and a phrase that resolves near the end. If a hard cut interrupts the last phrase, change the start or prepare an agreed ending in an audio editor. The import command trims without adding a fade.
2. **Mark mix time.** Open the exported mix.wav in a waveform editor. Set zero at its first sample. Tap through the opening pulse, the main melodic entrance, a change in intensity and the last strong arrival. Zoom in and place each marker at the attack. If you marked the source instead, subtract the import offset once. A source accent at 15.25 seconds with a 12-second offset lands at 3.25 seconds in the mix.
3. **Give each accent a job.** A low pulse can engage the mechanism, the first clear melody can reveal the landmark, and repeated accents can lock a series of parts. Use longer phrases for camera travel. Give the strongest late accent to the skyline. Hold the image through the decay instead of cutting on every beat.
4. **Use actual timings.** Record decimal seconds from your mix in the project's cues.csv. These made-up values show the format only. Replace them with your own observations.

```csv
seconds,cue,action
0.500,drive,First gear engages
3.250,lock,Arch meets its stop
5.125,reveal,Camera clears the tower
```

From the repository root, run `python3 cues.py local/mumbai`. It prints one-based Blender frames and zero-based audio samples. At 24 fps each frame spans 2,000 sample frames at 48 kHz. The lock at 3.25 seconds lands at sample 156000 and Blender frame 79. The helper rounds to the nearest frame start, breaking ties forward and clipping to frame 1440. The older bridge CSV uses zero-based frame offsets. Use its seconds column to avoid a one-frame shift.

The new project template loads these markers on the next build. Inside build_city, bind the mechanism to the marker. For example, with a correctly positioned hinge object called hinge and the example cue names above, use this pattern.

```python
hit = cues['lock']
hinge.rotation_euler.x = math.radians(70)
hinge.keyframe_insert('rotation_euler', index=0, frame=max(1, hit-12))
hinge.rotation_euler.x = 0
hinge.keyframe_insert('rotation_euler', index=0, frame=hit)
```

The movement starts before the sound. The contact lands on it. The markers are timing references. The agent still authors the keyframes. For an existing project, copy cues.py into it and integrate the marker block from template.py before build_city. Keep your existing scene code.

**Check the encoded result.** Remove any stale excerpt.wav from the active folder. Run `python3 film.py preview local/mumbai --frames 55 103` after replacing the calibration scene. Watch the MP4 at normal speed and step through contact. The runner adds sound to the MP4 separately from the Blender scene. Check early, middle and late contacts. A constant offset suggests a start-time mismatch. Growing drift suggests the wrong recording, playback rate or frame rate. Re-mark the actual mix after any trim or tempo change. Ask for approval of the full preview with the final audio.

## Compose your own score

Choose `python3 film.py init "Mumbai" local/mumbai --music compose` for a new project. This selects a writing brief. No composition service or generator is required. Work in a sequencer or DAW with instruments and samples you can use. Ask the user to approve a short sketch against the moving look test before orchestrating the whole minute.

Try a 24-bar sketch in 4/4 at 96 BPM. Each beat lasts 15 frames and each bar 60 frames. This example grid is for your own music only.

| Bars | Blender frames | Musical direction | Picture |
| --- | --- | --- | --- |
| 1–4 | 1–240 | Establish a low pulse and a new three- or four-note motif | First contact and opening reveal |
| 5–10 | 241–600 | Answer the motif in a local instrumental colour | Travel through the first neighbourhoods |
| 11–16 | 601–960 | Change the harmony and subdivide the rhythm | A chain of linked mechanisms |
| 17–22 | 961–1320 | Broaden the melody and add low brass or percussion | Open out to the skyline |
| 23–24 | 1321–1440 | Resolve the motif and leave room for the tail | Final lock and return to the opening |

Build intensity with register, orchestration and rhythmic density before reaching for volume. Give mechanical clicks their own space by thinning percussion at key contacts. Keep separate music and effects stems. Export a continuous 60-second stereo PCM16 WAV at 48 kHz as mix.wav with no count-in. Listen in mono and on headphones, check the ending for clipping or a truncated tail, then use the same cue and approval workflow above.

## Before sharing

Crediting the composer does not grant permission. The composition and recording can have separate rights. Check that your use with video and intended distribution are covered. If unsure, choose music cleared for your use. The MIT license in this repository covers code and documentation only.

[U.S. Copyright Office guidance on musical works and recordings](https://copyright.gov/engage/musicians/)
