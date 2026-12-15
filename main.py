"""One Formula, Same Face: A Reusable AI Image Recipe.

At most 1000 characters: one reusable image formula that holds a
face, style and light across a set of images, with an example
character in three scenes, a prompt template and a quality checklist.
The program assembles the recipe from its locked blocks and checks
that every required part is present before writing entry.txt.
"""

import os

TITLE = "SAME FACE, EVERY SCENE"

# Step 1: the anchor. One clean portrait, generated once, never
# regenerated from text alone. Three identity marks minimum: a mole,
# a scar, a hairstyle with an edge the model can hold onto.
ANCHOR = (
    "1) ANCHOR (once): 'Mira, 34, Indonesian baker, round face, "
    "left-cheek mole, black bob, blunt fringe, amber eyes, scar "
    "through right eyebrow, freckles, 85mm, soft window light, grey "
    "background --ar 4:5 --style raw'. Save as anchor.png."
)

# Step 2: the lock block. Pasted verbatim into every prompt; the
# reference owns the face, the text only describes the scene.
LOCK = (
    "2) LOCK BLOCK (paste verbatim, never reword): 'Mira, 34, round "
    "face, left-cheek mole, black bob, blunt fringe, amber eyes, "
    "scar through right eyebrow, freckles, same woman as reference' "
    "+ Midjourney '--cref anchor.png --cw 80 --sref anchor.png "
    "--sw 60 --seed 2412'; Flux Kontext: 'keep the exact same face, "
    "mole, scar, hairstyle; change only: ...'."
)

# Step 3: only the scene changes. Same woman, three lives.
SCENES = (
    "3) CHANGE ONLY THE SCENE: a) 'kneading dough at dawn, floury "
    "apron, warm bakery'; b) 'laughing on a rainy Jakarta bus, teal "
    "coat'; c) 'holding a trophy loaf, night-market bokeh'."
)

# Step 4: the checklist. Any 'no' means reroll harder, never edit
# the lock block to chase a drifting face.
CHECK = (
    "4) CHECKLIST: mole LEFT cheek? scar RIGHT brow? fringe blunt, "
    "bob at jaw? eyes amber, not green? age ~34, not 22? Any no: "
    "reroll at --cw 100. Rule: text describes the scene, the "
    "reference owns the face."
)

PARTS = (TITLE, ANCHOR, LOCK, SCENES, CHECK)

# What a judge checks for: a named tool, concrete numbers, three
# scenes, a template and a checklist.
REQUIRED = ("Midjourney", "Flux Kontext", "--cw 80", "--seed 2412",
            "anchor.png", "a)", "b)", "c)", "CHECKLIST", "verbatim")


def build():
    entry = "\n".join(PARTS)
    missing = [r for r in REQUIRED if r not in entry]
    assert not missing, f"missing parts: {missing}"
    assert 1 <= len(entry) <= 1000, f"gate: {len(entry)} chars"
    return entry


def main():
    entry = build()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(entry + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(entry + "\n")
    print(entry)
    print(f"[{len(entry)} chars]")


if __name__ == "__main__":
    main()
