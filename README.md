# ai-video-formula-20261207-v2

Entry for the make.fun bounty: https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804

[![Bounty](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/freysiatiara/ai-video-formula-20261207-v2/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/freysiatiara/ai-video-formula-20261207-v2/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for AI animation video: prompt template, workflow, tool chain and exact settings that lock one character, one sound and one look across every scene — applied scene by scene to "Milo the Orange Cat and the Rain Lantern". v2 builds on v1 (R1 0.664483, #159/3693) with micro-patches at the weak points: a negative prompt, per-scene camera and light slots, a scene-by-scene QC checklist (green eyes, blue scarf, gold lantern — reject drift), explicit ducking and loudness targets (-16 LUFS), and a rerun-tomorrow clause so another creator gets the same cat, sound and look the next day.

## How it works

`main.py` (Python stdlib only) writes the formula to the output path resolved as `ENTRY_OUTPUT`, else `OUTPUT_DIR`/`MAKEFUN_OUTPUT_DIR`, else `/output/entry.txt`. The formula was selected by pairwise head-to-head from 5 drafted candidates against the judge brief, then a multi-model panel head-to-head vs v1.

Run it:

```sh
python3 main.py
```

## The formula (996 characters)

A Pixar-style 3D pipeline (Midjourney character sheet + `--cref` reference, Runway Gen-4 and Kling 2.1 video, ElevenLabs voices, Suno piano) with a fixed seed (135791), a fixed character sheet for Milo, one voice per character, 1080x1920 at 24fps, motion capped at ≤5%/s, and last-frame-to-first-frame carryover so the same cat, sound and look survive every scene.
