# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/toirant/u-jackxyz72-lock-the-character-lock-the-look-5384e976-repo/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/toirant/u-jackxyz72-lock-the-character-lock-the-look-5384e976-repo/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A reusable AI-video formula that keeps an original animated character
recognizable in every shot, with a steady voice, clean sound and a polished
finish — held to the bounty's 1,000-character limit.

`main.py` writes the formula to `/output/entry.txt`. It covers, in five
numbered steps: a reference sheet with verbatim identity anchors (face, hair,
outfit, palette, proportions); a scene/shot prompt template with camera,
lighting, style and a negative prompt; continuity rules (seed, reference
weight, LoRA/adapter, wardrobe/props/background, last-frame starts); sound
(locked voice preset, dialogue-first lip-sync, ambience/music/SFX levels,
loudness); and finish plus troubleshooting (deflicker, interpolation, upscale,
export settings, drift/voice/flicker fixes).

Run it the way the grader does:

```sh
python3 -P -s main.py
```

Set `OUTPUT_DIR` to validate locally without writing to `/output`.
