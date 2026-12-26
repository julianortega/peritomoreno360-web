#!/usr/bin/env python3
"""Pone <lastmod> (AAAA-MM-DD) en cada URL de los 4 sitemaps con la fecha del último commit
que tocó el HTML de esa página. Uso: python3 tools/lastmod.py  (luego commit). No cambia URLs.
"""
import os, re, subprocess, sys
from urllib.parse import urlparse

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITIOS = ["site", "bestial/site", "sardinera/site", "rumbonorte/site"]

def fecha_git(ruta):
    r = subprocess.run(["git", "log", "-1", "--format=%cs", "--", ruta], cwd=RAIZ, capture_output=True, text=True)
    return r.stdout.strip() or None

def fichero(site, url):
    p = urlparse(url).path.strip("/")
    for c in ([f"{p}.html", f"{p}/index.html"] if p else ["index.html"]):
        f = os.path.join(site, c)
        if os.path.isfile(os.path.join(RAIZ, f)): return f
    return None

def procesar(site):
    sm = os.path.join(RAIZ, site, "sitemap.xml")
    t = open(sm, encoding="utf-8").read()
    faltan = []
    def una(m):
        bloque = m.group(0)
        loc = re.search(r"<loc>([^<]+)</loc>", bloque).group(1)
        f = fichero(site, loc)
        d = fecha_git(f) if f else None
        if not d: faltan.append(loc); return bloque
        if "<lastmod>" in bloque: return re.sub(r"<lastmod>[^<]*</lastmod>", f"<lastmod>{d}</lastmod>", bloque)
        return bloque.replace("</loc>", f"</loc><lastmod>{d}</lastmod>", 1)
    nuevo = re.sub(r"<url>.*?</url>", una, t, flags=re.S)
    if nuevo != t: open(sm, "w", encoding="utf-8").write(nuevo)
    print(f"{site}: {len(re.findall('<url>', t))} URL" + (f", sin fichero: {faltan}" if faltan else ""))
    return not faltan

ok = all([procesar(s) for s in SITIOS])
sys.exit(0 if ok else 1)
