"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality (v2).

Writes the winning formula (selected by pairwise head-to-head from 5
drafted candidates, then a multi-model panel vs v1) to the output path
resolved as: env ENTRY_OUTPUT, else OUTPUT_DIR / MAKEFUN_OUTPUT_DIR,
else /output/entry.txt. Stdlib only. Deterministic. No extra output
written into the file.
"""

import os

ENTRY = (
    "Milo the Orange Cat & the Rain Lantern. "
    'TEMPLATE: "Pixar 3D, 9:16, 24fps, seed 135791 | Milo [sheet] '
    '| [ACTION] | LIGHT [warm gold] | CAM [move] | NEG: no extra limbs". '
    'CHAR LOCK: sheet="Milo, orange tabby, big green eyes, '
    'blue knitted scarf"; seed 135791; ref milo_ref.png '
    "(Midjourney --cref) frame 1 Runway+Kling, all scenes. "
    "WORKFLOW: 1) Midjourney sheet. 2) Runway S1+S3, motion 5. "
    '3) Kling S2 sparkle morph. 4) ElevenLabs: Milo "Kitten-Warm", narrator '
    '"Brian", friends "Poppy"/"Finn". 5) Suno piano 70BPM. '
    "SOUND: rain -20dB, piano -14dB, meow -8dB, swell +4dB S3; "
    "duck music -6dB under voices; -16 LUFS. "
    "QUALITY: 1080x1920, 24fps, Pixar 3D, motion \u22645%/s. "
    'SCENES: S1 "walks alone in rain, lantern unlit, push"; '
    'S2 "lantern lights gold, rain to sparkles, orbit, warm gold"; '
    'S3 "shares light with friends, one umbrella". '
    "QC: eyes green, scarf blue, lantern gold \u2014 reject drift. "
    "CARRYOVER: last frame = next first frame; seed+sheet verbatim; "
    "same LUT/stems; rerun tomorrow: same seed/sheet/refs."
)


def resolve_output_path():
    """Resolve the output path without ever defaulting to cwd-relative."""
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    # Read-back self-check: the gate requires UTF-8 text of 1-1000
    # characters, not only whitespace. Fail loudly instead of shipping
    # an invalid entry; this never alters the entry text itself.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("self-check failed: written text differs from ENTRY")
    if not 1 <= len(written) <= 1000 or not written.strip():
        raise SystemExit("self-check failed: entry outside 1-1000 char gate")
    # Exact-length guard: v2 entry is pinned at 996 chars; any drift
    # means the entry text itself changed, which must never happen here.
    if len(written) != 996:
        raise SystemExit("self-check failed: entry length must be 996 chars")


if __name__ == "__main__":
    main()
