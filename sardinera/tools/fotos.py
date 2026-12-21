#!/usr/bin/env python3
"""Añade fotos nuevas a la galería y al carrusel de La Sardinera.

Uso:  python3 sardinera/tools/fotos.py /mnt/project-files/marketing/fotos-apertura-maj/retocadas
      python3 sardinera/tools/build.py

Cada JPG de la carpeta (sardinera_maj_NN.jpg) se guarda en site/assets/img/galeria como
sardinera-maj-NN.jpg (URL directa), su miniatura WebP en galeria/min y una versión con mucha
más luz para el carrusel en galeria/car (Julián, 21/12). Las que ya están no se tocan.
"""
import sys, pathlib
from PIL import Image, ImageOps, ImageEnhance

DEST = pathlib.Path(__file__).resolve().parent.parent / "site/assets/img/galeria"
LUZ = [min(255, round(255 * ((i / 255) ** 0.62))) for i in range(256)]  # levanta sombras y medios sin quemar blancos

def miniatura(im):
    t = im.copy(); t.thumbnail((780, 780) if im.width > im.height else (520, 780))
    return t

def main(src):
    for d in ("min", "car"):
        (DEST / d).mkdir(parents=True, exist_ok=True)
    nuevas = 0
    for f in sorted(pathlib.Path(src).glob("*.jp*g")):
        b = f.stem.replace("_", "-").lower()
        if not (DEST / f"{b}.jpg").exists():
            im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
            im.thumbnail((1600, 1600))
            im.save(DEST / f"{b}.jpg", quality=84, optimize=True, progressive=True)
            miniatura(im).save(DEST / "min" / f"{b}.webp", quality=78, method=6)
            nuevas += 1
            print("nueva:", b)
        if not (DEST / "car" / f"{b}.webp").exists():
            t = miniatura(Image.open(DEST / f"{b}.jpg").convert("RGB")).point(LUZ * 3)
            ImageEnhance.Color(t).enhance(1.05).save(DEST / "car" / f"{b}.webp", quality=80, method=6)
    print(f"{nuevas} fotos nuevas")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/mnt/project-files/marketing/fotos-apertura-maj/retocadas")
