"""One reusable AI image formula locking face, style and light, under 1000 chars."""

import os
from pathlib import Path

MAX_CHARS = 1000

TEXT = (
    "FACE LOCK [never edit]: Mara Vale, 34, oval face, wide-set hazel eyes, "
    "straight dark brows, small bump on nose bridge, full lower lip, faint "
    "mole on left cheek, centre-parted black bob to jaw.\n"
    "STYLE+LIGHT LOCK: matte gouache, visible dry-brush grain, palette "
    "ink-blue/ochre/bone; soft window key light camera-left, warm rim light "
    "camera-right, low contrast, 3200K warmth.\n"
    "TEMPLATE: [FACE LOCK] + [STYLE+LIGHT LOCK], wearing "
    "[WARDROBE=ochre coat], [POSE=three-quarter, chin level], "
    "[CAMERA=50mm, eye-level, waist-up], in [SCENE]; same likeness, "
    "no beautify, no age change.\n"
    "SCENES: 1) Mara, ochre coat, rainy tram stop. 2) Same Mara, grey suit, "
    "boardroom window. 3) Same Mara, red swim cap, pool edge — mole, bob and "
    "nose bump unchanged in all three.\n"
    "CHECK: mole left cheek; eye spacing and brows; nose bump; bob length; "
    "gouache grain and palette; key left, rim right. Reject if the face "
    "slims, age shifts, or light flips."
)

assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
