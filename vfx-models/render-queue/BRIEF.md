# Class move VFX: shared brief

Effects in 3D for the class moves of a Roblox ninja RPG ("Kurai: The Return"), rendered as moving clips for the owner to judge.

**Fresh slate.** Work strictly from (1) the owner's reference clips and (2) the move description in your task plus its line in `notes\classes\plans\class-<class>-draft.md`. Don't open or reuse earlier VFX attempts (`jutsufx\`, `vfx-textures\v2\`, `vfx-models\sculta\`, `progress\`, the Unreal project). Don't invent moves or styling these sources don't support.

## Quality bar
The owner wants "front page quality that can be promoted on Twitter", "not dramatic, but better quality". Earlier work was rejected for being small, flat, washed out, blocky, choppy and short on layers.
References: `C:\Users\matvo\Documents\Claude Game\vfx-textures\reference\owner-clips\` (overviews: `REF-SHEET.jpg`, `BigZinhere-sheet.jpg`; watch the clips named in your task in sequence with ffmpeg). What they share: a short anticipation, a 1-2 frame white flash on the hit, one big readable shape, several layers (core, body, secondary streaks, dust, ground ring or cracks, sparks), crisp stylised edges rather than soft photographic smoke, fast in and slow out, quick clean dissipation.
Match that style and beat its polish. Take qualities, not a shot-for-shot copy. No characters, symbols or designs from an existing anime.
The character stays a plain human-height figure in a simple pose that sells the move; the effect is the subject.

## Tools
- **Modelling: Sculta only.** `C:\Users\matvo\tools\sculta\bin\sculta.exe eval --scene --out x.glb --render x.png --view iso --size 900 file.sculta`. Docs: `sculta.exe spec`, then `spec --topic <name>` (deform, uv, ...). Read the topics you need; don't guess syntax. Pipe dialect: `rock = icosphere(1.3, subdiv=1) | scale(1.2,1,0.85) | cut(box(3,3,3, rot=(0,30,20)), at=(2.2,0.3,0.9)) | flat()`. Includes the figure, slash and ring shells, seals, shards.
- **Blender 5.3 headless** (`C:\Program Files\Blender Foundation\Blender 5.3\blender.exe -b --python script.py`) only for importing the .glb files, animation, shaders, particles, lighting, camera and rendering. ffmpeg and Python with Pillow are available. Make all textures yourself; download nothing.
- **Render queue (required).** The PC has a 4 GB GPU and 16 GB RAM, shared with three other agents. Run EVERY Blender command through the queue, in the background:
  `python "C:\Users\matvo\Documents\Claude Game\vfx-models\render-queue\gpu_run.py" <your-label> "<blender.exe>" -b --python script.py`
  It waits its turn, one job at a time. Keep each job under about 5 minutes (split long renders into frame ranges) so others get a turn. Plan, model in Sculta and write scripts while you wait. Use EEVEE, or something as light, over Cycles unless a shot truly needs it.

## Method
- Write only inside your own folder (named in your task). Don't touch Roblox Studio, Unreal or vault notes. Only stop processes you started.
- Get your FIRST move to finished quality before starting the second. Iterate at low resolution with few samples.
- Judge your own work each round: contact sheet through time plus a full-size peak frame, next to reference frames. List what the references still do better, fix it, repeat. Check motion in consecutive frames: weight, easing, no popping, nothing leaving frame.
- Staging: neutral ground plane, scale figure in frame, effect filling a good part of the frame, slight camera movement, 1280x720, 30 fps or more, about 2-4 s per move.
- Delete bulky caches and frame sequences when done.

## Deliver, per move
`<move>.mp4`, `<move>-peak.jpg` (best full-size frame), `<move>-sheet.jpg` (contact sheet). Final message, at most 10 lines: paths, what each effect is, what still falls short of the references, and what bringing it into Roblox would take.
