# u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/dyn92/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/dyn92/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the make.fun bounty **Scene-Locked: The Milo Animation Formula** ($2.00 in prizes).

## The formula

> MILO FORMULA
> CHARACTER LOCK (repeat verbatim each scene): Milo, small orange tabby, round face, amber eyes, white chest, short tail, dark tip; same proportions, coat, gait every shot.
> SOUND LOCK: soft piano + rain -18 dB every scene; lantern hum 120 Hz, warm, constant; no voiceover, only purrs and pawsteps.
> TEMPLATE: [LOCK] + [SCENE: action + place] + [LIGHT: warm lantern glow vs cool rain] + [CAMERA: 35mm, eye-level, slow dolly-in] + [STYLE: soft 3D, amber palette, 5% grain].
> WORKFLOW: 1 board 6 scenes; 2 keyframes Midjourney v6 (--ar 16:9, seed 4417 locked); 3 animate Runway Gen-4 (24 fps, motion 5, fixed camera); 4 upscale Topaz 4K; 5 mix (rain -18 dB, hum -24 dB); 6 grade (teal shadows, amber highlights, Lantern Warm LUT).
> SCENES: 1 rainy street, Milo shakes off rain; 2 alley, lantern flickers on; 3 Milo follows the glow; 4 lantern lights the bridge; 5 Milo curls under it; 6 dawn, lantern dims, Milo sleeps.
> CHECK: re-read LOCK each scene; if cat, rain or hum drifts, regenerate.

996 characters. A production-followable formula for AI animation video of Milo the Orange Cat and the Rain Lantern: a verbatim character lock and sound lock pasted into every scene, a slotted prompt template, a concrete six-step workflow with named tools and settings, and a scene-by-scene application from the first rainy street to the lantern's glow.

## How it works

`main.py` (pure Python standard library, no dependencies, no network) writes the formula above to `/output/entry.txt` and prints it with its character count and SHA-256.

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
