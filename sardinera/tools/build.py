#!/usr/bin/env python3
"""Genera la web de La Sardinera en sardinera/site a partir de sardinera/src/pages.

Uso:  python3 sardinera/tools/build.py

Misma idea que la web de Bestial: el contenido de cada página está en src/pages y aquí se le pone
cabecera, pie, carta y datos para Google. Para cambiar dominio, teléfono, horario o datos legales,
toca solo el bloque CONFIG y vuelve a ejecutar.
"""
import json, pathlib, re, hashlib, html as _html
from carta import CARTA, plato
import sys as _sys
_sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from analitica import cabeza as _ga_cabeza, aviso as _ga_aviso
GA_ID = "G-F2ELQEZQJK"   # Google Analytics 4 (Marketing 14/12/2026), con aviso de cookies

# ============================== CONFIG ==============================
MARCA = "La Sardinera"
LEMA = "Del norte a la mesa"
DOMINIO = "https://lasardinera.com"     # dominio de la web (genera canonical y sitemap)
EMAIL = "info@lasardinera.com"          # correo de contacto público
TELEFONO = "672 70 37 05"                         # teléfono público del local (vacío = no se enseña; nada de móviles personales)
INSTAGRAM = "https://www.instagram.com/la.sardinera/"
GRUPO_URL = "https://www.peritomoreno360.com"
# Titular de la web y de la marca, y quien vende y cobra los pedidos online: siempre Perito Moreno 360 (Julián, 25/11).
TITULAR = "Perito Moreno 360 S.L."
CIF = "B-21797493"
DOMICILIO = "Urbanización Las Dalias 9, 39100 Santa Cruz de Bezana (Cantabria)"
# Pedidos online: los recibe y cobra Flight Director (TPV virtual Redsys) y entran en el KDS del local.
# Los precios, el envío, el mínimo y los códigos postales los vuelve a comprobar el servidor (lib/pedidos-web.ts):
# si cambias algo aquí, cámbialo también allí.
PEDIDOS_API = "https://flightdirector.peritomoreno360.com"
PEDIDOS_ONLINE = True                   # /pedir: para recoger en Majadahonda, pago con el TPV virtual de siempre
DOMICILIO_ON = False                    # a domicilio, cuando haya flota externa (cámbialo también en lib/pedidos-web.ts)
ENVIO = 2.50
MINIMO_DOMICILIO = 15.0
CPS = ["28220", "28221", "28222"]
APERTURA = "2026-12-10"                 # día de apertura (para Google)
APERTURA_TXT = "10 de diciembre"
# Aviso de la franja roja de arriba (vacío = sin franja).
AVISO = ""  # Inauguración del 18/12 ya pasada: sin barra de aviso (Julián, 21/12)
MAPS_URL = ""                           # enlace de la ficha de Google Maps (vacío = búsqueda por dirección)
# Horario por días para Google y para la web. Vacío = «Horario muy pronto».
# Formato: [("Mo","Su","08:00","23:00")] (días de schema.org: Mo Tu We Th Fr Sa Su)
# Julián (22/12/2026): el horario oficial es el de la ficha de Google, abriendo a las 9:30.
HORARIO = [("Mo", "Th", "09:30", "22:00"), ("Fr", "Sa", "09:30", "23:30"), ("Su", "Su", "09:30", "23:00")]
LOCAL = {
    "nombre": "Majadahonda",
    "slug": "majadahonda",
    "calle": "Avenida de los Reyes Católicos, 8",
    "cp": "28220",
    "localidad": "Majadahonda",
    "zona": "Majadahonda",
    "texto": ("Nuestra primera Sardinera en Madrid, en la avenida de los Reyes Católicos. Barra de pinchos con la tortilla "
              "de Santander, gildas, conservas del Cantábrico y caña bien tirada, del desayuno a la cena, con terraza. "
              "También para llevar: tortillas enteras por encargo."),
}
PRECIO = "€€"
# ====================================================================

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
SRC = ROOT / "src" / "pages"
FONTS = "https://fonts.googleapis.com/css2?family=Noto+Sans:wght@300;400;500&display=swap"
DIAS = {"Mo": "lunes", "Tu": "martes", "We": "miércoles", "Th": "jueves", "Fr": "viernes", "Sa": "sábado", "Su": "domingo"}
ORDEN = list(DIAS)
DAYS_EN = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()

e = _html.escape

def eur(x):
    return f"{x:.2f}".replace(".", ",") + " €"

def ver(rel):
    return hashlib.md5((OUT / rel).read_bytes()).hexdigest()[:10]

def dir_completa():
    return f'{LOCAL["calle"]}, {LOCAL["cp"]} {LOCAL["localidad"]}'

def maps_q():
    return (dir_completa() + ", Madrid").replace(" ", "+")

def tel_href():
    return "tel:+34" + TELEFONO.replace(" ", "") if TELEFONO else (f"mailto:{EMAIL}" if EMAIL else INSTAGRAM)

def maps_url():
    return MAPS_URL or f"https://www.google.com/maps/search/?api=1&query={maps_q()}"

def contacto_href():
    return f"mailto:{EMAIL}" if EMAIL else tel_href()

def contacto_txt():
    if EMAIL and TELEFONO:
        return f'<a href="mailto:{EMAIL}">{EMAIL}</a> o llámanos al <a href="{tel_href()}">{e(TELEFONO)}</a>'
    return f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else f'el teléfono <a href="{tel_href()}">{e(TELEFONO)}</a>'

def horario_txt():
    if not HORARIO:
        return f"Abrimos el {APERTURA_TXT}. Horario muy pronto."
    out = []
    for a, b, h1, h2 in HORARIO:
        dias = DIAS[a] if a == b else f"{DIAS[a]} {'y' if ORDEN.index(b) - ORDEN.index(a) == 1 else 'a'} {DIAS[b]}"
        dias = "todos los días" if (a, b) == ("Mo", "Su") else dias
        out.append(f"{dias.capitalize()}, de {h1} a {h2}")
    return " · ".join(out)

ICON = {
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "ig": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/>',
}
def svg(name, size=20):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>'

def brand(dark=True):
    return f'<img src="/assets/img/logo-{"azul" if dark else "blanco"}.png" alt="{e(MARCA)}" width="173" height="30">'

def header(active):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    top = f'<div class="topbar">{e(AVISO)} <a href="/locales/{LOCAL["slug"]}">Dónde estamos →</a></div>\n' if AVISO else ""
    accion = ('<a class="btn btn-blue" href="/pedir">Pide online</a>' if PEDIDOS_ONLINE else
              f'<a class="btn btn-red" href="{maps_url()}" target="_blank" rel="noopener">{svg("pin", 18)} Cómo llegar</a>')
    ig = f'<a class="nav-ig" href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram">{svg("ig", 22)}</a>' if INSTAGRAM else ""
    return top + f'''
<header class="site-header">
<div class="wrap">
<a class="brand" href="/" aria-label="{e(MARCA)}, inicio">{brand()}</a>
<button class="nav-toggle" type="button" aria-label="Abrir menú" aria-expanded="false" aria-controls="menu">{svg("menu", 28)}</button>
<nav class="nav" id="menu" aria-label="Principal">
{a("/carta", "Carta", "carta")}
{a("/locales", "Locales", "local")}
{a("/encargos", "Encargos", "encargos")}
{a("/nosotros", "Del norte", "nosotros")}
<div class="nav-actions">{ig}{accion}</div>
</nav>
</div>
</header>'''

def footer():
    ig = f'<a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram de {e(MARCA)}">{svg("ig")}</a>' if INSTAGRAM else ""
    return f'''<footer class="site-footer">
<div class="wrap">
<div class="foot-top">
<div class="foot-brand">
<a href="/" aria-label="Inicio">{brand(False)}</a>
<p class="lema">{e(LEMA)}</p>
<p>{e(dir_completa())}<br>{e(horario_txt())}{f'<br><a href="{tel_href()}">{e(TELEFONO)}</a>' if TELEFONO else ""}</p>
<div class="social">{ig}</div>
</div>
<div class="foot-cols">
<div><b>Comer</b>{'<a href="/pedir">Pide online</a>' if PEDIDOS_ONLINE else ""}<a href="/carta">Carta</a><a href="{maps_url()}" target="_blank" rel="noopener">Google Maps</a><a href="/locales">Locales</a><a href="/locales/{LOCAL["slug"]}">Majadahonda</a><a href="/encargos">Para llevar y encargos</a></div>
<div><b>{e(MARCA)}</b><a href="/nosotros">Del norte</a><a href="/galeria">Fotos</a><a href="{contacto_href()}">Contacto</a></div>
<div><b>Legal</b><a href="/aviso-legal">Aviso legal</a>{'<a href="/condiciones-contratacion">Condiciones de venta</a>' if PEDIDOS_ONLINE else ""}<a href="/privacidad">Privacidad</a><a href="/cookies">Cookies</a></div>
</div>
</div>
<div class="foot-grupo" style="margin-top:14px;font-size:13px;opacity:.85">Grupo Perito Moreno 360: <a href="https://www.bestialburritosytacos.com/">Bestial Burritos &amp; Tacos</a> · <a href="https://rumbonortemultiservicios.com/">Rumbo Norte</a> · <a href="https://www.peritomoreno360.com/">Perito Moreno 360</a></div>
<div class="foot-bottom"><span>© <span data-year>2026</span> {e(MARCA)} · {e(TITULAR)} · {CIF}</span><a href="{GRUPO_URL}" target="_blank" rel="noopener">Una marca de Perito Moreno 360</a></div>
</div>
</footer>'''

NOINDEX = {"404", "pedido"}

def page(name, body, title, desc, active):
    path = "" if name == "index" else name
    canon = f'<link rel="canonical" href="{DOMINIO}/{path}">\n<meta property="og:url" content="{DOMINIO}/{path}">\n<meta property="og:image" content="{DOMINIO}/assets/img/og.jpg">\n' if DOMINIO else ""
    robots = '<meta name="robots" content="noindex">\n' if name in NOINDEX else ""
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
{_ga_cabeza(GA_ID)}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{canon}<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="{e(MARCA)}">
<meta name="twitter:card" content="summary_large_image">
{robots}<meta name="theme-color" content="#0D4765">
<link rel="icon" href="/assets/img/favicon.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/assets/css/sardinera.css?v={ver("assets/css/sardinera.css")}">
{ld_script(jsonld(name))}</head>
<body>
<a class="sr" href="#main">Saltar al contenido</a>
{header(active)}
<main id="main">
{body}
</main>
{footer()}
{_ga_aviso("/cookies")}
<script src="/assets/js/sardinera.js?v={ver("assets/js/sardinera.js")}" defer></script>
</body>
</html>
'''

# ---------- carta ----------
def items():
    for sid, title, sub, gs in CARTA:
        for g, its in gs:
            for n, d, ref in its:
                yield sid, n, d, ref

# Fotos reales de plato (inauguración de Majadahonda, 21/12): nombre en la web -> foto de /assets/img/galeria.
FOTO_PLATO = {"Tortilla con cebolla": "sardinera-maj-54", "Sardinero": "sardinera-maj-59"}

REGMA_NOTA = '<div class="regma-nota"><img src="/assets/img/regma/regma-logo.png" alt="Regma" width="71" height="22" loading="lazy"><span>Helado natural Regma, hecho en Cantabria desde 1933</span></div>'


def foto_plato(n):
    f = FOTO_PLATO.get(n)
    return (f'<img class="th" src="/assets/img/galeria/min/{f}.webp" alt="{e(n)}" width="120" height="120" loading="lazy">' if f else "")

def carta_html(shop=False):
    out = []
    for sid, title, sub, grupos in CARTA:
        gs = []
        for gname, its in grupos:
            rows = []
            for n, d, ref in its:
                sala, pid, dom = plato(ref)
                if shop and not pid:
                    continue
                attrs = f' data-id="{pid}" data-sala="{sala:.2f}" data-dom="{"" if dom is None else f"{dom:.2f}"}"' if shop else ""
                btn = f'<button class="add" type="button" aria-label="Añadir {e(n)}">+</button>' if shop else ""
                only = '<em class="only">Solo para recoger</em>' if shop and DOMICILIO_ON and dom is None else ""
                rows.append(f'<li{attrs}>{foto_plato(n)}<div><h4>{e(n)}</h4>{f"<p>{e(d)}</p>" if d else ""}{only}</div><span class="p">{eur(sala)}</span>{btn}</li>')
            if not rows:
                continue
            h = f'<h3>{e(gname)}</h3>' if gname else ""
            if gname and gname.strip().lower() == "helados" and not shop:   # franja de Regma (29/12/2026); igual en sardinera.js
                h += REGMA_NOTA
            gs.append(f'<div class="grp">{h}<ul>{"".join(rows)}</ul></div>')
        if not gs:
            continue
        s_ = f'<p class="sub">{e(sub)}</p>' if sub else ""
        out.append(f'<section id="{"p-" if shop else ""}{sid}" class="menu-sec"><div class="menu-head"><h2 class="display">{e(title)}</h2>{s_}</div><div class="grps">{"".join(gs)}</div></section>')
    return "\n".join(out)

def subnav(shop=False):
    secs = [(sid, t) for sid, t, _, gs in CARTA if not shop or any(plato(r)[1] for _, its in gs for _, _, r in its)]
    return '<nav class="subnav" aria-label="Secciones de la carta"><div class="wrap">' + "".join(
        f'<a href="#{"p-" if shop else ""}{sid}">{e(t)}</a>' for sid, t in secs) + '</div></nav>'

def destacados():
    """Lo más nuestro, para la portada (nombres de la web)."""
    want = ["Tortilla con cebolla", "Gilda de anchoa", "Sardinera", "Ración de anchoas", "Ventresca con mantequilla", "Coca de sardinas con queso feta", "Vermut rojo Bendito"]
    idx = {n: plato(r)[0] for _, n, _, r in items()}
    return "".join(f'<li><span>{e(n)}</span><i></i><b>{eur(idx[n])}</b></li>' for n in want if n in idx)

def galeria_html():
    """Todas las fotos retocadas de la inauguración: miniatura WebP y enlace a la foto grande en JPG (URL directa)."""
    fotos = sorted(p.stem for p in (OUT / "assets/img/galeria").glob("*.jpg"))
    try:
        from PIL import Image
        tam = {f: Image.open(OUT / f"assets/img/galeria/min/{f}.webp").size for f in fotos}
    except Exception:
        tam = {}
    return "\n".join(f'<a class="gal-item" href="/assets/img/galeria/{f}.jpg" target="_blank" rel="noopener">'
                     f'<img src="/assets/img/galeria/min/{f}.webp" alt="{e(MARCA)} Majadahonda, foto {f[-2:]}" '
                     f'width="{tam.get(f, (520, 780))[0]}" height="{tam.get(f, (520, 780))[1]}" loading="lazy" decoding="async"></a>' for f in fotos)

LEMAS_FOTO = ["¡Pincho!", "Del norte a la mesa", "Poco hecha", "Otra caña", "Majadahonda", "Gilda time", "¡Que no falte!", "Recién cortada"]

def carrusel_html(arriba=False):
    """Carrusel tipo polaroid con todas las fotos de assets/img/galeria (para añadir fotos: tools/fotos.py y build)."""
    fotos = sorted(p.stem for p in (OUT / "assets/img/galeria").glob("*.jpg"))
    try:
        from PIL import Image
        tam = {f: Image.open(OUT / f"assets/img/galeria/car/{f}.webp").size for f in fotos}
    except Exception:
        tam = {}
    giros = [-4, 3, -2, 5, -3, 2, -5, 4]
    pols = []
    for i, f in enumerate(fotos):
        w, h = tam.get(f, (520, 780))
        pols.append(f'<figure class="pola" style="--r:{giros[i % len(giros)]}deg">'
                    f'<img src="/assets/img/galeria/car/{f}.webp" alt="{e(MARCA)} Majadahonda, foto {f[-2:]}" width="{w}" height="{h}" {' fetchpriority="high"' if arriba and i < 2 else (' loading="lazy"' if not arriba or i >= 6 else '')} decoding="async" draggable="false">'
                    f'<figcaption>{e(LEMAS_FOTO[i % len(LEMAS_FOTO)])}</figcaption></figure>')
    return (f'<div class="carrusel{" grande" if arriba else ""}" data-carrusel role="region" aria-label="Fotos de La Sardinera Majadahonda" tabindex="0">'
            '<div class="car-pista">' + "".join(pols) + '</div></div>')

def config_js():
    cfg = {"api": PEDIDOS_API, "marca": "sardinera", "online": PEDIDOS_ONLINE, "domicilio": DOMICILIO_ON,
           "envio": ENVIO, "minimo": MINIMO_DOMICILIO, "cps": CPS}
    return '<script>window.SARDINERA=' + json.dumps(cfg) + ';</script>'

# ---------- datos estructurados (schema.org) ----------
def url(p=""):
    return f"{DOMINIO}/{p}"

def org():
    o = {"@type": "Organization", "@id": url("#marca"), "name": MARCA, "url": url(), "logo": url("assets/img/icon-512.png"),
         "slogan": LEMA, "parentOrganization": {"@type": "Organization", "name": "Perito Moreno 360", "url": GRUPO_URL}}
    if INSTAGRAM:
        o["sameAs"] = [INSTAGRAM]
    return o

def restaurante():
    r = {"@type": "Restaurant", "@id": url(f'locales/{LOCAL["slug"]}#local'), "name": f'{MARCA} {LOCAL["nombre"]}',
         "url": url(f'locales/{LOCAL["slug"]}'), "image": [url("assets/img/og.jpg"), url("assets/img/maj/01-fachada.jpg"), url("assets/img/maj/02-barra.jpg"), url("assets/img/maj/03-tortilla-entera.jpg")],
         "servesCuisine": ["Española", "Tapas", "Cántabra"], "priceRange": PRECIO,
         "address": {"@type": "PostalAddress", "streetAddress": LOCAL["calle"], "postalCode": LOCAL["cp"],
                     "addressLocality": LOCAL["localidad"], "addressRegion": "Comunidad de Madrid", "addressCountry": "ES"},
         "areaServed": LOCAL["zona"], "hasMenu": url("carta"), "acceptsReservations": False, "brand": {"@id": url("#marca")},
         "foundingDate": APERTURA, "hasMap": maps_url()}
    if TELEFONO:
        r["telephone"] = "+34 " + TELEFONO
    if EMAIL:
        r["email"] = EMAIL
    if HORARIO:
        r["openingHoursSpecification"] = [{"@type": "OpeningHoursSpecification",
            "dayOfWeek": [f"https://schema.org/{d}" for d in DAYS_EN[ORDEN.index(a):ORDEN.index(b) + 1]],
            "opens": h1, "closes": h2} for a, b, h1, h2 in HORARIO]
    return r

def carta_ld():
    secs = [{"@type": "MenuSection", "name": t, "hasMenuItem": [
        {"@type": "MenuItem", "name": n, **({"description": d} if d else {}),
         "offers": {"@type": "Offer", "price": f"{plato(r)[0]:.2f}", "priceCurrency": "EUR"}} for _, its in gs for n, d, r in its]}
        for _, t, _, gs in CARTA]
    return {"@type": "Menu", "@id": url("carta#menu"), "name": f"Carta de {MARCA}", "url": url("carta"), "inLanguage": "es", "hasMenuSection": secs}

def migas(*pares):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)} for i, (n, p) in enumerate(pares)]}

def jsonld(name):
    g = []
    if name == "index":
        g = [{"@type": "WebSite", "@id": url("#web"), "name": MARCA, "url": url(), "inLanguage": "es"}, org(), restaurante()]
    elif name == "carta":
        g = [carta_ld(), migas(("Inicio", ""), ("Carta", "carta"))]
    elif name == f'locales/{LOCAL["slug"]}':
        g = [restaurante(), migas(("Inicio", ""), (LOCAL["nombre"], name))]
    elif name in ("encargos", "nosotros", "galeria", "locales"):
        g = [migas(("Inicio", ""), (PAGES[name][0].split(" · ")[0], name))]
    return {"@context": "https://schema.org", "@graph": g} if g else None

def ld_script(obj):
    if not obj:
        return ""
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + '</script>\n'

def tokens(s):
    rep = {
        "MARCA": e(MARCA), "LEMA": e(LEMA), "TELEFONO": e(TELEFONO), "TEL_HREF": tel_href(),
        "CONTACTO_HREF": contacto_href(), "CONTACTO": contacto_txt(),
        "TITULAR": e(TITULAR), "CIF": CIF, "DOMICILIO": e(DOMICILIO), "GRUPO_URL": GRUPO_URL,
        "CARTA": carta_html(), "SUBNAV": subnav(), "DESTACADOS": destacados(),
        "CARTA_SHOP": carta_html(True), "GALERIA": galeria_html(), "CARRUSEL": carrusel_html(), "CARRUSEL_TOP": carrusel_html(True), "SUBNAV_SHOP": subnav(True), "CONFIG_JS": config_js(),
        "ENVIO": eur(ENVIO), "MINIMO": eur(MINIMO_DOMICILIO), "CPS": ", ".join(CPS), "EMAIL": EMAIL,
        "DIRECCION": e(dir_completa()), "MAPS_Q": maps_q(), "HORARIO": e(horario_txt()),
        "APERTURA_TXT": APERTURA_TXT, "LOCAL_TEXTO": e(LOCAL["texto"]), "LOCAL_SLUG": LOCAL["slug"],
        "DOMINIO_O_WEB": DOMINIO.replace("https://", "") if DOMINIO else "esta web", "INSTAGRAM": INSTAGRAM,
        "MAPS_URL": maps_url(), "AVISO_CORTO": "Inauguración 18/12" if AVISO else "Abierto todos los días",
        "ENCARGO_TXT": (f'Llámanos al <a href="{tel_href()}">{e(TELEFONO)}</a>' if TELEFONO else
                        f'Pásate por la barra, escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a> o por <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a>'),
    }
    return re.sub(r"\{\{([A-Z_]+)\}\}", lambda mo: rep[mo.group(1)], s)

PAGES = {
    # nombre (= ruta; el fichero es src/pages/<nombre>.html, con «locales/x» como «local-x»): (título, descripción, activo)
    "index": (f"{MARCA} Majadahonda · Tortilla de Santander y gildas",
              f"{MARCA}: un poco de norte en Majadahonda. Pinchos de tortilla de Santander, gildas, anchoas y conservas del Cantábrico, vermut y caña. Abierto todos los días desde las 9:30 en Reyes Católicos 8.", "home"),
    "carta": (f"Carta · {MARCA} Majadahonda", "La carta de La Sardinera: tortilla de Santander, gildas, anchoas, conservas del Cantábrico, raciones, desayunos, vermut y vinos, con precios.", "carta"),
    f'locales/{LOCAL["slug"]}': (f"Bar de pinchos y tortilla en Majadahonda · {MARCA}",
              f"{MARCA} Majadahonda, en {LOCAL['calle']}: pinchos de tortilla, gildas, conservas y raciones del norte. Dirección, horario y cómo llegar.", "local"),
    "locales": (f"Locales · {MARCA}", f"Los locales de {MARCA}: Majadahonda (Reyes Católicos 8, abierto todos los días, para llevar y pedidos online) y, muy pronto, San Germán 11 en Madrid.", "local"),
    "encargos": (f"Tortilla entera para llevar en Majadahonda · {MARCA}", "Encarga tu tortilla entera de cebolla, con bonito y mayonesa o con jamón y queso y recógela en La Sardinera Majadahonda. También pinchos y conservas para llevar.", "encargos"),
    "nosotros": (f"Del norte a la mesa · {MARCA}", "Qué es La Sardinera: la barra de pinchos de Santander, con tortilla poco hecha, gildas y conservas del Cantábrico.", "nosotros"),
    "galeria": (f"Fotos · {MARCA} Majadahonda", f"Fotos de {MARCA} en Majadahonda: la barra, la tortilla, los pinchos y la sala.", "galeria"),
    "pedir": (f"Pide online tortilla y pinchos · {MARCA} Majadahonda",
              f"Pide online a {MARCA}: tortilla de Santander, gildas, conservas y raciones para recoger en Majadahonda. Pago seguro con tarjeta o Bizum.", "pedir"),
    "pedido": (f"Tu pedido · {MARCA}", "Estado de tu pedido.", ""),
    "condiciones-contratacion": (f"Condiciones de venta online · {MARCA}", "Condiciones de los pedidos online: precios, pago, entrega y cancelaciones.", ""),
    "aviso-legal": (f"Aviso legal · {MARCA}", "Aviso legal.", ""),
    "privacidad": (f"Privacidad · {MARCA}", "Política de privacidad.", ""),
    "cookies": (f"Cookies · {MARCA}", "Política de cookies.", ""),
    "404": (f"Página no encontrada · {MARCA}", "Esta página no existe.", ""),
}

def main():
    for name, (title, desc, active) in PAGES.items():
        if not PEDIDOS_ONLINE and name in ("pedir", "pedido", "condiciones-contratacion"):
            (OUT / f"{name}.html").unlink(missing_ok=True)
            continue
        src = SRC / (name.replace("locales/", "local-") + ".html")
        body = tokens(src.read_text())
        dest = OUT / f"{name}.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page(name, body, title, desc, active))
    pub = ("index", "carta", *(("pedir",) if PEDIDOS_ONLINE else ()), "locales", f'locales/{LOCAL["slug"]}', "galeria", "encargos", "nosotros")
    if DOMINIO:
        urls = "".join(f"<url><loc>{DOMINIO}/{'' if n == 'index' else n}</loc></url>" for n in pub)
        (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
        (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n")
    else:
        (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n")
        sm = OUT / "sitemap.xml"
        if sm.exists():
            sm.unlink()
    print(f"ok · {len(PAGES)} páginas · {sum(len(i) for *_, gs in CARTA for _, i in gs)} platos · dominio {DOMINIO or '(sin dominio)'}")

if __name__ == "__main__":
    main()
