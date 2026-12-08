#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula - make.fun entry.

Writes the Milo animation formula (a prompt template, a workflow, a tool
chain with settings, and a scene-by-scene application to Milo the Orange
Cat and the Rain Lantern) to /output/entry.txt. The formula locks the
character design, the sound design and the look across all six scenes, so
an animation model can follow it shot by shot without drift.

Pure Python standard library only; no third-party packages, no network.
The output is deterministic: the same formula text on every run.
"""

import hashlib
import os
import sys

FORMULA = (
    "MILO FORMULA\n"
    "CHARACTER LOCK (repeat verbatim each scene): Milo, small orange "
    "tabby, round face, amber eyes, white chest, short tail, dark tip; "
    "same proportions, coat, gait every shot.\n"
    "SOUND LOCK: soft piano + rain -18 dB every scene; lantern hum "
    "120 Hz, warm, constant; no voiceover, only purrs and pawsteps.\n"
    "TEMPLATE: [LOCK] + [SCENE: action + place] + [LIGHT: warm lantern "
    "glow vs cool rain] + [CAMERA: 35mm, eye-level, slow dolly-in] + "
    "[STYLE: soft 3D, amber palette, 5% grain].\n"
    "WORKFLOW: 1 board 6 scenes; 2 keyframes Midjourney v6 (--ar 16:9, "
    "seed 4417 locked); 3 animate Runway Gen-4 (24 fps, motion 5, fixed "
    "camera); 4 upscale Topaz 4K; 5 mix (rain -18 dB, hum -24 dB); "
    "6 grade (teal shadows, amber highlights, Lantern Warm LUT).\n"
    "SCENES: 1 rainy street, Milo shakes off rain; 2 alley, lantern "
    "flickers on; 3 Milo follows the glow; 4 lantern lights the bridge; "
    "5 Milo curls under it; 6 dawn, lantern dims, Milo sleeps.\n"
    "CHECK: re-read LOCK each scene; if cat, rain or hum drifts, "
    "regenerate."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000


def validate(formula: str) -> str | None:
    """Return an error message when the formula breaks the gate."""
    if not 1 <= len(formula) <= MAX_CHARS:
        return f"formula is {len(formula)} characters, must be 1-{MAX_CHARS}"
    if formula != formula.strip() or not formula.strip():
        return "formula must not be only whitespace"
    return None


def main() -> int:
    error = validate(FORMULA)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(FORMULA)

    digest = hashlib.sha256(FORMULA.encode("utf-8")).hexdigest()
    print(f"Wrote {len(FORMULA)} characters to {OUTPUT_PATH}")
    print(f"sha256: {digest}")
    print(FORMULA)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
