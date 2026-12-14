#!/usr/bin/env python3
"""Lock the Character, Lock the Look: write the reusable AI-video formula.

The grader runs this file and reads /output/entry.txt (1-1000 characters).
Locally, OUTPUT_DIR may point elsewhere for validation; the default is the
grader path. The formula itself is assembled from numbered steps so each
rule stays readable and editable.
"""

import os

# Each step is one dense, checkable rule. Together they cover the identity
# lock, the shot template, continuity, sound, finish, and troubleshooting.
STEPS = [
    "LOCK THE CHARACTER, LOCK THE LOOK",
    "1 SHEET: Sheet (front/side/back,6 expressions,4 poses), original character. Paste anchors verbatim every prompt:'Mina,9,round face,amber eyes,black bob+red clip,teal hoodie,mustard shorts,3-head proportions'.",
    "2 SHOT:'[anchors]+[one action]+[35mm eye-level push-in]+[soft window key]+[flat 2D,thick outline,#0F766E/#F59E0B]+[setting]'. Negative:'extra fingers,morphing face,outfit change,text'. One action/4-6s.",
    "3 CONTINUITY: Same seed+sheet ref (0.8-1.0; LoRA/adapter if offered) every shot; wardrobe/props/background fixed; start from prior last frame; match eyeline; cut on action.",
    "4 SOUND: Locked voice preset (age/pitch/accent,150wpm), all lines one session; dialogue first, lip-sync to final take. Ambience -28dB, music -22dB ducked, SFX on visible action, -14 LUFS.",
    "5 FINISH/FIX: Keep sheet-matching takes. Deflicker, 24fps interpolation, 2x upscale last; 1080x1920 H.264 12Mbps/AAC320k. Drift:raise ref,lower motion. Voice shift:re-render. Flicker:shorten.",
]


def build_entry() -> str:
    """Join the steps and enforce the 1-1000 character gate."""
    entry = "\n".join(STEPS)
    assert 1 <= len(entry) <= 1000, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be only whitespace"
    return entry


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry = build_entry()
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(f"wrote {len(entry)} characters to {path}")


if __name__ == "__main__":
    main()
