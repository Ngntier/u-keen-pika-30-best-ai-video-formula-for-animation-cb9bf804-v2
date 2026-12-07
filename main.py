"""Best AI Video Formula for Animation — Milo the Orange Cat & the Rain Lantern (v2).

Writes the formula to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only, deterministic: two runs write identical bytes.
"""

import os

ENTRY = (
    "FORMULA: Milo the Orange Cat & the Rain Lantern. 9:16, 1080x1920, 24fps, "
    "Pixar 3D, warm light.\n"
    "TEMPLATE: '[STYLE] [CHARACTER] [ACTION] [SETTING] [LIGHT] [MOTION] "
    "--seed 424242 --ref milo-ref.png'.\n"
    "CHARACTER LOCK: small orange tabby, big green eyes, blue knitted scarf. "
    "Ref: Midjourney v7, seed 424242, --iw 2; paste ref + sheet into EVERY "
    "scene prompt.\n"
    "WORKFLOW: 1) sheet+ref 2) boards 3) gen S1-S3, Runway Gen-4 Turbo, seed "
    "424242, motion 5/10 4) QC vs ref 5) mix.\n"
    "SOUND LOCK: ElevenLabs v3, Milo 'Warm Kitten' (stab.55 sim.80 sty.30), same voice "
    "ID; rain -18dB, piano 72bpm, meow on cue only; mix -14 LUFS.\n"
    "QUALITY LOCK: 24fps, Pixar 3D, 3200K key, motion 5/10; reject scarf/eye "
    "drift.\n"
    "SCENES: S1 'Milo walks alone in rain, lantern unlit, slow dolly'. S2 "
    "'lantern ignites gold, rain turns to sparkles, close-up on eyes'. S3 "
    "'Milo shares light with friends under one umbrella, wide shot'.\n"
    "CARRY: end each scene on a still; feed it + ref as first frame of the "
    "next; re-check sheet each render."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
