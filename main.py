#!/usr/bin/env python3
"""Write one reusable same-face AI image formula to /output/entry.txt.

The text is fixed, so every run is byte-identical. An optional first
argument overrides the output path for local testing.
"""
import os
import sys

ENTRY = """FACE+LOOK verbatim; vary slots.
FACE Mara,38: long-oval,high cheekbones; wide-set grey-green almond eyes,gap1.1 eye-widths; straight thick brows,R up; long narrow nose; thin-upper/full-lower lip,L corner up; olive skin,pores,3 moles diagonal L cheek; centre-part black jaw-bob,straight hairline.
LOOK matte gouache,grain,ink contour; palette bone#EDE3D0/rust#B44A2B/teal#24565A/ochre#D9A441; 3200K soft key 45° upper-L,6500K rim rear-R,3:1 contrast,shadows lower-R.
TEMPLATE [FACE]+[LOOK][POSE=¾,gaze camera][WARDROBE=rust coat][CAMERA=50mm waist-up eye-level][SCENE=backdrop]; neg face/mole/brow/hair change,6th finger,text. Face-ref sheet front/¾/profile,fixed seed; new person=swap FACE.
SCENES lock held: 1 rain tram stop,rust coat; 2 snow lighthouse,teal parka; 3 stage,ochre suit,bow: all 3 L moles,R brow up,jaw-bob,key upper-L.
CHECK all-pass/reroll-1-slot: eye gap/shape,brows,moles=3L,nose/lip/hairline; key L,rim R,shadow lower-R; no palette creep; grain,matte skin; 5 fingers."""


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
