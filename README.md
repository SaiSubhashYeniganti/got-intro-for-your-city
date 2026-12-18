# Create a Game of Thrones–inspired intro for your own city

[![Charminar in the Hyderabad film](examples/hyderabad/cover.webp)](https://x.com/saiyeniganti/status/2132312326116385243)

**[Watch my Hyderabad film and the making-of on X](https://x.com/saiyeniganti/status/2132312326116385243)** · [Use the prompt](PROMPT.md) · [Read my Hyderabad brief](examples/hyderabad/DIRECTION.md)

**What you get** · A guided workflow, an editable Charminar study and a gear template for a new city. The full Hyderabad film project is outside this starter. Your coding agent builds each new landmark.

## Give your AI agent one instruction

> Use https://github.com/SaiSubhashYeniganti/got-intro-for-your-city to create a Game of Thrones–inspired intro for Mumbai. Follow AGENTS.md and show me the plan first.

Replace Mumbai with your city. Use a coding agent with web research, filesystem and terminal access. It needs Python 3.9+, Blender 5.x and FFmpeg with libx264 for rendering. An agent reading this page should **[start here](AGENTS.md)**, run the tools and take the project through human review.

The first response should be a proposed flight path with landmarks and an invitation to change the route. You can [see how the agent is briefed](AGENTS.md). The agent needs to research and model your city, so expect a conversation and multiple previews.

## Try a working example

With Blender 5.x and Python installed, run this from the checkout. No separate Python packages, music or downloads are needed for this example.

```sh
python3 film.py demo
```

Open `local/charminar/Charminar.blend` and press Space to play the six-second assembly. Inspect the hinges, linked meshes and camera keys. A low-resolution still is saved alongside it. This simplified study uses geometry from the film. You can choose a new output folder with `python3 film.py demo local/second-study`.

## Behind the Hyderabad film

I asked GPT-6.3 Astra to imagine Hyderabad as the opening of a fantasy epic. Look for the pearl at both ends of the film.

Astra gathered 63 reference photos and 22 clips, wrote the code and drove Blender. I gave feedback on the transitions. The map drew on 727,586 OpenStreetMap building records to create over 5,000 miniatures. Blender rendered the film on my MacBook without a video generation model.

The Hyderabad cut on X uses **[Main Title by Ramin Djawadi](https://music.apple.com/us/song/1440799057)**. This is the default musical reference. [How to add music and check permissions](AUDIO.md). The recording is not included. Composer credit alone does not give permission to use the track.

## Time the music to the city

- **Game of Thrones theme (default).** [Mark musical accents and sync the animation](AUDIO.md#sync-the-game-of-thrones-theme-to-your-city) using your authorised recording. The cue helper adds Blender timeline markers.
- **Your own score.** [Try a 24-bar composition plan](AUDIO.md#compose-your-own-score) with a local motif, mechanical accents and a rising finale. Start with `python3 film.py init "Mumbai" local/mumbai --music compose`.

## How your city takes shape

First, choose the landmarks together using the numbered route sketch. The agent fills in stops.json and runs `python3 route.py local/mumbai` to create a local HTML file with links to OpenStreetMap. Compare several visual treatments drawn from local references and review a short moving look test. Approve the [storyboard](STORYBOARD.md), rough cut and each major scene. The [good practices guide](PRACTICES.md) includes filmmaking tips, six suggested review roles and a [working OpenStreetMap miniature selector](PRACTICES.md#map-recipe). After two scenes you can let the agent work through the rest together. Only approve a full-resolution render after watching the complete low-resolution cut.

You can start with silent visual previews. For the full cut, supply a recording you have permission to use. The agent times the edit to that exact passage.

## Time and cost

A full Cycles render can take hours. Hardware, samples and scene complexity matter. Time a few representative preview frames first and check disk space before committing to a full cut. Coding agents use tokens or plan allowances. One agent can handle the review checklist. Extra agents and repeat renders can increase usage. Paid rendering services are optional.

## What runs locally

The project runner creates a city workspace, renders an editable Blender scene and combines it with a stereo mix. The template starts with two interlocking gears for checking the setup. The coding agent authors the geography, architecture, camera moves and music for each city. A city name alone in the terminal produces a brief, not a finished movie.

```sh
python3 film.py doctor
python3 film.py init "Mumbai" local/mumbai
python3 film.py preview local/mumbai --frames 1 12
```

See [the agent workflow](AGENTS.md) for preview and approval commands. Set BLENDER and FFMPEG environment variables if the executables are outside your PATH. On Windows, use `py -3` for Python. For a brief alone, run `python3 city.py "New York"` or [copy the prompt](PROMPT.md).

## Explore Hyderabad

The [Charminar geometry script](examples/hyderabad/pearl_mesh.py) builds the pieces of the miniature used in the film. In a Python environment with NumPy installed, run these commands from the repository root.

```sh
python3 examples/hyderabad/pearl_mesh.py
python3 examples/hyderabad/cables.py
```

The first command writes component meshes under `assets/maquette/` and replaces existing files of the same names. In each NumPy archive, `v` contains vertex positions, `tri` contains triangle indices, `m` identifies materials and `s` controls smooth shading. The pieces are designed for instancing. For example, one minaret stack is used at four corners. The demo above uses Blender’s bundled NumPy to assemble those parts.

The second command prints the Durgam Cheruvu bridge cue sheet as CSV. Two banks alternate, with two cables per attack. The seconds column keeps the musical timing while the frame column rounds each cue to the nearest frame at 24 fps. Use the same pattern for windows, roof segments or other repeating details in your city.

This starter includes selected Blender code and a reusable brief. The original Hyderabad film assets and recordings stay outside this release.

## Credits

Map © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). This is an independent fan project. The series’ footage, models and music are not included.


## License

The code and accompanying documentation are available under the [MIT License](LICENSE). The cover image, external recordings, map data and third-party references are outside this grant.
