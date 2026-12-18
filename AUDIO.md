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

## Before sharing

Crediting the composer does not grant permission. The composition and recording can have separate rights. Check that your use with video and intended distribution are covered. If unsure, choose music cleared for your use. The MIT license in this repository covers code and documentation only.

[U.S. Copyright Office guidance on musical works and recordings](https://copyright.gov/engage/musicians/)
