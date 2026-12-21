#!/usr/bin/env python3
"""Añade fotos nuevas a la galería y al carrusel de La Sardinera.

Uso:  python3 sardinera/tools/fotos.py /mnt/project-files/marketing/fotos-apertura-maj/retocadas
      python3 sardinera/tools/build.py

Cada JPG de la carpeta (sardinera_maj_NN.jpg) se guarda en site/assets/img/galeria como
sardinera-maj-NN.jpg (URL directa) y su miniatura WebP en galeria/min. Las que ya están no se tocan.
"""
import sys, pathlib
from PIL import Image, ImageOps

DEST = pathlib.Path(__file__).resolve().parent.parent / "site/assets/img/galeria"

def main(src):
    (DEST / "min").mkdir(parents=True, exist_ok=True)
    nuevas = 0
    for f in sorted(pathlib.Path(src).glob("*.jp*g")):
        b = f.stem.replace("_", "-").lower()
        if (DEST / f"{b}.jpg").exists():
            continue
        im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
        im.thumbnail((1600, 1600))
        im.save(DEST / f"{b}.jpg", quality=84, optimize=True, progressive=True)
        t = im.copy(); t.thumbnail((780, 780) if im.width > im.height else (520, 780))
        t.save(DEST / "min" / f"{b}.webp", quality=78, method=6)
        nuevas += 1
        print("nueva:", b)
    print(f"{nuevas} fotos nuevas")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/mnt/project-files/marketing/fotos-apertura-maj/retocadas")
