"""
Builds the artwork for the folding carton on the home page:
public/images/carton-<name>.webp, from the soap carton print PDFs in extracted/.

    pip install "Pillow>=11.3" pymupdf
    python scripts/build_carton.py

All five cartons share one net. Each panel is cropped just inside its fold lines,
so the red keylines disappear. Panel positions match section 5 of css/styles.css.
"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "extracted" / "Bombae"
OUT = ROOT / "public" / "images"

# name -> (file, x offset, y offset) of its net compared with the coffee one, in points
CARTONS = {
    "coffee": ("Coffee cinnamon _NEW KLD/Coffee cinnamon .pdf", 0, 0),
    "rose": ("Rose lavender bathing bar _NEW KLD/Rose lavender bathing bar .pdf", 14.7, 38.8),
    "coconut": ("coconut milk moisturising bar _Folder/coconut milk moisturising bar .pdf", 0, 0),
    "kojic": ("kokic turmeric brightening bar/kokic turmeric brightening bar .pdf", 0, 0),
    "wine": ("wine bathing bar NEW KLD/wine bathing bar NEW KLD .pdf", 79.1, 5.6),
}
PANELS = [
    (58.2, 196.4, 129.1, 380.7), (129.1, 196.4, 313.4, 380.7), (313.4, 196.4, 384.2, 380.7),
    (384.2, 196.4, 568.5, 380.7), (129.1, 380.7, 313.4, 451.5), (129.1, 451.5, 313.4, 494.1),
    (384.2, 125.5, 568.5, 196.4), (384.2, 83.0, 568.5, 125.5),
]
X0, Y0, X1, Y1 = 58.2, 83.0, 568.5, 494.1
SCALE, RENDER, INSET = 3.2, 6, 1.0


def build(name: str) -> str:
    file, dx, dy = CARTONS[name]
    px = pymupdf.open(SRC / file)[0].get_pixmap(matrix=pymupdf.Matrix(RENDER, RENDER), alpha=False)
    sheet = Image.frombytes("RGB", (px.width, px.height), px.samples)
    out = Image.new("RGB", (round((X1 - X0) * SCALE), round((Y1 - Y0) * SCALE)), (130, 76, 157))
    for a, b, c, d in PANELS:
        box = (a + dx + INSET, b + dy + INSET, c + dx - INSET, d + dy - INSET)
        panel = sheet.crop([round(v * RENDER) for v in box])
        x0, y0, x1, y1 = (round(v * SCALE) for v in (a - X0, b - Y0, c - X0, d - Y0))
        out.paste(panel.resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))
    # Blank the "14mm x 15mm" note inside the white price box on the back.
    w, h = out.size
    pixels = out.load()
    for y in range(int(h * .47), int(h * .63)):
        for x in range(int(w * .875), int(w * .975)):
            r, _, b = pixels[x, y]
            if r > 190 and r - b > 18:
                pixels[x, y] = (255, 255, 255)
    target = OUT / f"carton-{name}.webp"
    out.save(target, "WEBP", quality=82, method=6)
    return target.name


if __name__ == "__main__":
    with ProcessPoolExecutor(5) as pool:
        print(", ".join(pool.map(build, CARTONS)))
