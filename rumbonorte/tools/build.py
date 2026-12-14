#!/usr/bin/env python3
"""Genera la web de Rumbo Norte Multiservicios en rumbonorte/site.

Uso:  python3 rumbonorte/tools/build.py
Para cambiar dominio, correo, teléfono o tarifas, toca solo el bloque CONFIG y vuelve a ejecutar.
"""
import pathlib, hashlib, json, html as _h

# ============================== CONFIG ==============================
MARCA = "Rumbo Norte Multiservicios"
LEMA = "Mantenimiento con buen rumbo"
DOMINIO = "https://rumbonortemultiservicios.com"
EMAIL = "rumbonortemultiservicios@gmail.com"
TELEFONO = "619 915 818"   # Julián 14/12: su móvil, como en el folleto
TITULAR = "Perito Moreno 360 S.L."
CIF = "B-21797493"
DOMICILIO = "Urbanización Las Dalias 9, 39100 Santa Cruz de Bezana (Cantabria)"
GRUPO_URL = "https://www.peritomoreno360.com"
HORA = "20 €"
DESPLAZAMIENTO = "20 €"
PREVENTIVO = "49 €"
API = "https://flightdirector.peritomoreno360.com/api/web-contacto"   # envía el formulario al Gmail de Rumbo Norte
# ====================================================================

WA = "https://wa.me/34" + TELEFONO.replace(" ", "") if TELEFONO else ""
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
FONTS = "https://fonts.googleapis.com/css2?family=Noto+Sans:wght@300;400;500&display=swap"
e = _h.escape

def ver(rel):
    return hashlib.md5((OUT / rel).read_bytes()).hexdigest()[:10]

def ico(path):
    return f'<span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true">{path}</svg></span>'

ICO = {
    "casa": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "llave": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>',
    "rayo": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    "gota": '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>',
    "rodillo": '<rect x="3" y="4" width="15" height="6" rx="1.5"/><path d="M18 7h3v5h-9v3"/><path d="M12 15v6"/>',
    "sierra": '<path d="M3 17l11-11 4 4-11 11H3z"/><path d="M14 6l2-2 4 4-2 2"/>',
    "brillo": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6"/>',
    "nieve": '<path d="M12 2v20M4 7l16 10M20 7L4 17"/>',
    "candado": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
}

def cabecera(activa=""):
    return f'''<header class="cab"><div class="wrap">
<a class="marca" href="/" aria-label="{e(MARCA)}, inicio"><img src="/assets/img/timon.png" alt="" width="40" height="40"><span><b>RUMBO NORTE</b><small>MULTISERVICIOS</small></span></a>
<button class="menu-btn" aria-label="Menú" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
<nav class="nav" id="nav"><a href="/#servicios">Servicios</a><a href="/#clientes">Para quién</a><a href="/#como">Cómo trabajamos</a><a href="/#tarifas">Tarifas</a><a class="btn btn-azul" href="/#presupuesto">Pide presupuesto</a></nav>
</div></header>'''

def pie():
    tel = f'<li><a href="tel:+34{TELEFONO.replace(" ","")}">{e(TELEFONO)}</a></li>' if TELEFONO else ""
    return f'''<footer class="pie"><div class="wrap">
<div><b>RUMBO NORTE MULTISERVICIOS</b><p class="lema">{e(LEMA)}</p><p style="margin-top:14px">Mantenimiento y reparaciones para viviendas, comunidades, locales y empresas en Santander y Madrid.</p></div>
<div><b>Contacto</b><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li>{tel}<li>Santander · Madrid</li></ul></div>
<div><b>Legal</b><ul><li><a href="/aviso-legal">Aviso legal</a></li><li><a href="/privacidad">Privacidad</a></li><li><a href="{GRUPO_URL}" rel="noopener">Grupo Perito Moreno 360</a></li></ul></div>
<div class="bajo"><span>© 2026 {e(TITULAR)} · {e(MARCA)}</span><span>Precios sin IVA</span></div>
</div></footer>'''

def pagina(slug, titulo, desc, cuerpo, schema=None):
    url = DOMINIO + ("/" if slug == "index" else "/" + slug)
    ld = f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>' if schema else ""
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{e(MARCA)}"><meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{DOMINIO}/assets/img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1C2B52"><link rel="icon" type="image/png" href="/assets/img/favicon.png"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/assets/css/rumbonorte.css?v={ver('assets/css/rumbonorte.css')}">{ld}
</head><body>
{cabecera()}
<main>{cuerpo}</main>
{pie()}
<script src="/assets/js/rumbonorte.js?v={ver('assets/js/rumbonorte.js')}" defer></script>
</body></html>
'''

SERVICIOS = [
    ("casa", "Mantenimiento general", "Viviendas, comunidades y locales a punto todo el año, con revisiones y un contacto fijo."),
    ("llave", "Reparaciones y trabajos puntuales", "Ese arreglo que llevas semanas aplazando: lo valoramos y lo hacemos."),
    ("rayo", "Electricidad", "Puntos de luz, enchufes, cuadros, averías y cambio a LED."),
    ("gota", "Fontanería", "Fugas, grifos, sanitarios, desatascos y calentadores."),
    ("rodillo", "Pintura y acabados", "Paredes, techos, repasos y remates, con el espacio abierto o cerrado."),
    ("sierra", "Carpintería y montaje de mobiliario", "Puertas, estanterías, ajustes a medida y montaje de muebles."),
    ("brillo", "Limpieza y acondicionamiento", "Limpiezas a fondo, fin de obra y puesta a punto de espacios."),
    ("nieve", "Climatización y frío", "Aire acondicionado, extracción y cámaras frigoríficas."),
    ("candado", "Cerrajería", "Apertura y cambio de cerraduras, bombines y amaestramientos."),
]
CLIENTES = [
    ("Viviendas", "Arreglos, reformas pequeñas y mantenimiento para que tu casa esté siempre bien."),
    ("Comunidades de vecinos", "Portales, escaleras, garajes y zonas comunes, con un contacto fijo para el administrador."),
    ("Oficinas", "Luz, enchufes, climatización, puertas y pequeños arreglos sin parar el trabajo."),
    ("Comercios y locales", "Escaparates, iluminación, aseos, mobiliario y cerraduras, listos para abrir cada día."),
    ("Restaurantes y hostelería", "Cocinas, cámaras, extracción y sala. Lo que hacemos a diario en nuestros propios locales."),
    ("Naves y almacenes", "Iluminación, puertas, cuadros eléctricos y reparaciones en espacios grandes."),
]
PASOS = [
    ("Nos cuentas", "Por teléfono, WhatsApp, correo o con el formulario. Si puedes, mándanos una foto de lo que pasa."),
    ("Diagnóstico", "Vamos a verlo y solo cobramos el desplazamiento. Precio cerrado antes de empezar."),
    ("Lo arreglamos", "Cuando mejor te venga, también fuera del horario de apertura."),
    ("Parte con fotos", "Te enviamos qué se ha hecho, con fotos del antes y el después, y la factura."),
]

def inicio():
    serv = "".join(f'<div class="tarjeta">{ico(ICO[i])}<h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, t, d in SERVICIOS)
    cli = "".join(f'<div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in CLIENTES)
    pasos = "".join(f'<li><b>{e(t)}</b><span>{e(d)}</span></li>' for t, d in PASOS)
    opts = "".join(f"<option>{e(t)}</option>" for _, t, _ in SERVICIOS) + "<option>Plan de mantenimiento preventivo</option><option>Otro</option>"
    tel = f' o al <a href="tel:+34{TELEFONO.replace(" ","")}">{e(TELEFONO)}</a>' if TELEFONO else ""
    datos_tel = (f'<div><span class="eyebrow">Teléfono y WhatsApp</span><br><a href="tel:+34{TELEFONO.replace(" ","")}">{e(TELEFONO)}</a> · '
                 f'<a href="https://wa.me/34{TELEFONO.replace(" ","")}" rel="noopener">WhatsApp</a></div>') if TELEFONO else ""
    cuerpo = f'''
<section class="hero"><div class="wrap">
<div><span class="eyebrow">Santander · Madrid</span>
<h1>Mantenimiento con <em>buen rumbo</em>.</h1>
<p class="lead">Mantenimiento y reparaciones para viviendas, comunidades, locales y empresas. Electricidad, fontanería, pintura, carpintería y todo lo que haga falta, con un solo contacto y tarifas claras.</p>
<div class="btns"><a class="btn btn-azul" href="#presupuesto">Pide presupuesto</a><a class="btn btn-linea" href="#servicios">Ver servicios</a></div>
<div class="zonas"><span>Mano de obra {HORA}/h</span><span>Desplazamiento {DESPLAZAMIENTO}</span><span>Diagnóstico: solo el desplazamiento</span></div></div>
<div class="hero-img"><img src="/assets/img/santander.jpg" alt="Grúa de piedra del puerto de Santander al atardecer" width="1340" height="420" fetchpriority="high"></div>
</div></section>

<section class="sec alt" id="servicios"><div class="wrap">
<div class="sec-cab"><span class="eyebrow">Servicios</span><h2>Un equipo para todo.</h2><p class="lead">Nuestros técnicos cubren los oficios del día a día. Si algo necesita un especialista, lo coordinamos nosotros y tú sigues teniendo un solo contacto.</p></div>
<div class="rejilla">{serv}</div>
</div></section>

<section class="sec" id="nosotros"><div class="wrap dos" style="align-items:center;gap:56px">
<div><span class="eyebrow">Quiénes somos</span><h2 style="margin:12px 0 20px">Con el carácter del norte.</h2>
<p class="lead" style="margin-bottom:18px">Seriedad, compromiso y trabajo bien hecho. Rumbo Norte nace de mantener nuestros propios restaurantes: sabemos lo que cuesta una avería en mitad del servicio.</p>
<p class="muted" style="margin-bottom:14px">Trabajamos con equipos propios y colaboradores de confianza, para dar un servicio eficaz, cercano y bien organizado en Santander y en Madrid.</p>
<p class="muted">Cuidamos las instalaciones antes de que fallen y respondemos rápido cuando algo se rompe. Y siempre con el precio por delante, antes de tocar nada.</p></div>
<div class="hero-img" style="aspect-ratio:4/3"><img src="/assets/img/acabados.jpg" alt="Barra con azulejo azul, zócalo pintado y suelo de madera en un local que mantenemos" loading="lazy" width="1200" height="750"></div>
</div></section>

<section class="sec alt" id="clientes"><div class="wrap">
<div class="sec-cab"><span class="eyebrow">Para quién trabajamos</span><h2>Cualquier espacio, cualquier avería.</h2></div>
<div class="lista-cli">{cli}</div>
</div></section>

<section class="sec" id="como"><div class="wrap">
<div class="sec-cab"><span class="eyebrow">Cómo trabajamos</span><h2>Sin sorpresas.</h2></div>
<ol class="pasos">{pasos}</ol>
<div class="dos" style="margin-top:64px">
<div class="tarjeta" style="background:var(--hueso);border:0"><h3 style="margin-top:0">Mantenimiento preventivo</h3><p>Revisiones periódicas de las instalaciones para anticiparnos a las averías y alargar la vida de los equipos.</p></div>
<div class="tarjeta" style="background:var(--hueso);border:0"><h3 style="margin-top:0">Mantenimiento correctivo</h3><p>Atendemos averías e incidencias con rapidez para que todo vuelva a funcionar cuanto antes.</p></div>
</div>
</div></section>

<div class="banda"><img src="/assets/img/santander.jpg" alt="" loading="lazy" width="1340" height="420"><div class="cita"><div class="wrap"><p>Tarifas claras y sin sorpresas. Precio cerrado antes de empezar.</p></div></div></div>

<section class="sec alt" id="tarifas"><div class="wrap">
<div class="sec-cab"><span class="eyebrow">Tarifas</span><h2>Claras desde el principio.</h2></div>
<div class="tarifas">
<div class="precio dest"><small>Mano de obra</small><strong>{HORA}</strong><span>por hora*</span></div>
<div class="precio"><small>Desplazamiento</small><strong>{DESPLAZAMIENTO}</strong><span>por visita*</span></div>
<div class="precio"><small>Diagnóstico</small><strong>{DESPLAZAMIENTO}</strong><span>solo se factura el desplazamiento</span></div>
<div class="precio"><small>Plan preventivo</small><strong>{PREVENTIVO}</strong><span>desde, al mes por local</span></div>
</div>
<p class="nota">*Precios sin IVA (21 % no incluido). Materiales aparte, siempre con presupuesto previo.</p>
</div></section>

<section class="sec contacto" id="presupuesto"><div class="wrap">
<div><span class="eyebrow">Presupuesto</span><h2 style="margin:12px 0 20px">Cuéntanos qué necesitas.</h2>
<p class="lead">Te respondemos con el precio antes de empezar. Escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a>{tel}.</p>
<div class="transp"><span class="eyebrow">Precios transparentes, siempre</span><div class="transp-fila"><div><strong>{HORA}</strong><small>mano de obra / hora*</small></div><div><strong>{DESPLAZAMIENTO}</strong><small>desplazamiento*</small></div></div><p>En el diagnóstico solo se cobra el desplazamiento.</p><p class="ast">*Precios sin IVA (21 % no incluido).</p></div>
<div class="datos">{datos_tel}<div><span class="eyebrow">Correo</span><br><a href="mailto:{EMAIL}">{EMAIL}</a></div><div><span class="eyebrow">Zonas</span><br>Santander y Madrid</div></div></div>
<form id="form-presupuesto" novalidate>
<div class="campos"><label>Nombre<input name="nombre" autocomplete="name" required></label><label>Teléfono o correo<input name="contacto" autocomplete="tel" inputmode="email" required placeholder="Para poder contestarte"></label></div>
<div class="campos"><label>Servicio (opcional)<select name="servicio"><option value="">Elige si quieres</option>{opts}</select></label><label>Zona (opcional)<select name="zona"><option value="">Elige si quieres</option><option>Madrid</option><option>Santander</option></select></label></div>
<label>¿Qué necesitas? (opcional)<textarea name="mensaje" placeholder="Cuéntanos el trabajo y cuándo te viene bien."></textarea></label>
<input class="trampa" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
<div><button class="btn btn-azul" type="submit">Pedir presupuesto</button></div>
<p class="aviso-form" id="aviso-form" role="status">Te contestamos lo antes posible. Al enviar aceptas la <a href="/privacidad">política de privacidad</a>.</p>
</form>
</div></section>'''
    schema = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": MARCA, "slogan": LEMA,
              "url": DOMINIO + "/", "email": EMAIL, "image": DOMINIO + "/assets/img/og.jpg", "logo": DOMINIO + "/assets/img/logo.png",
              "areaServed": [{"@type": "City", "name": "Santander"}, {"@type": "City", "name": "Madrid"}], "priceRange": "€€",
              "parentOrganization": {"@type": "Organization", "name": TITULAR, "url": GRUPO_URL}}
    if TELEFONO:
        schema["telephone"] = "+34" + TELEFONO.replace(" ", "")
    return pagina("index", f"{MARCA} · Mantenimiento y reparaciones en Santander y Madrid",
                  "Mantenimiento y reparaciones para viviendas, comunidades, locales y empresas en Santander y Madrid: electricidad, fontanería, pintura, carpintería y limpieza. Mano de obra 20 €/h.",
                  cuerpo, schema)

def legal(slug, titulo, html):
    return pagina(slug, f"{titulo} · {MARCA}", f"{titulo} de {MARCA}.", f'<section class="legal"><div class="wrap"><h1>{titulo}</h1>{html}</div></section>')

AVISO = f'''<p>En cumplimiento de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico (LSSI-CE), se informa de los datos del titular de este sitio web.</p>
<h2>Titular</h2><p>{TITULAR}, con CIF {CIF} y domicilio en {DOMICILIO}. Correo de contacto: <a href="mailto:{EMAIL}">{EMAIL}</a>. «Rumbo Norte Multiservicios» es una marca de {TITULAR}.</p>
<h2>Uso del sitio</h2><p>El acceso a esta web es gratuito y atribuye la condición de usuario, que se compromete a hacer un uso correcto de la misma conforme a la ley y a este aviso legal.</p>
<h2>Precios</h2><p>Los precios publicados son orientativos y no incluyen IVA. Cada trabajo se confirma con un presupuesto previo.</p>
<h2>Propiedad intelectual</h2><p>Los textos, imágenes, logotipos y diseño de esta web pertenecen a {TITULAR} o se usan con autorización. No se permite su reproducción sin permiso.</p>
<h2>Responsabilidad</h2><p>{TITULAR} no se hace responsable de los daños derivados de un uso indebido de la web ni de los contenidos de sitios de terceros enlazados.</p>
<h2>Ley aplicable</h2><p>Este aviso se rige por la legislación española.</p>'''

PRIVACIDAD = f'''<h2>Responsable</h2><p>{TITULAR} (CIF {CIF}), {DOMICILIO}. Contacto: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Qué datos tratamos y para qué</h2><p>Los datos que nos envías por correo, WhatsApp o a través del formulario (nombre, teléfono o correo y la descripción del trabajo) se usan solo para responder a tu solicitud, preparar el presupuesto y, si lo aceptas, prestar el servicio y facturarlo.</p>
<h2>Base legal</h2><p>Tu consentimiento al escribirnos y, si contratas, la ejecución del contrato y las obligaciones legales (fiscales y contables).</p>
<h2>Cuánto tiempo</h2><p>Mientras dure la relación y, después, durante los plazos que exige la ley.</p>
<h2>Destinatarios</h2><p>No cedemos tus datos a terceros salvo obligación legal o a los profesionales que colaboran en tu trabajo, solo con lo necesario para hacerlo.</p>
<h2>Tus derechos</h2><p>Puedes pedir acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a <a href="mailto:{EMAIL}">{EMAIL}</a>. Si no quedas conforme, puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p>
<h2>Cookies</h2><p>Esta web no usa cookies de seguimiento ni publicidad. Solo carga las fuentes tipográficas de Google Fonts.</p>'''

JS = r'''(function(){
var b=document.querySelector('.menu-btn'),n=document.getElementById('nav');
if(b&&n){b.addEventListener('click',function(){var a=n.classList.toggle('abierto');b.setAttribute('aria-expanded',a)});n.addEventListener('click',function(ev){if(ev.target.tagName==='A'){n.classList.remove('abierto');b.setAttribute('aria-expanded','false')}})}
var f=document.getElementById('form-presupuesto');if(!f)return;
var av=document.getElementById('aviso-form'),bt=f.querySelector('button[type=submit]');
function fallo(){av.innerHTML='No se ha podido enviar. Escríbenos'+(f.dataset.wa?' por <a href="'+f.dataset.wa+'" rel="noopener">WhatsApp</a> o':'')+' a <a href="mailto:rumbonortemultiservicios@gmail.com">rumbonortemultiservicios@gmail.com</a>.';bt.disabled=false;bt.textContent='Pedir presupuesto'}
f.addEventListener('submit',function(ev){ev.preventDefault();var d=new FormData(f);
var nombre=(d.get('nombre')||'').trim(),c=(d.get('contacto')||'').trim();
var ok=/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(c)||/^[+0-9 ().-]{6,}$/.test(c);
if(!nombre||!ok){av.textContent='Pon tu nombre y un teléfono o correo para contestarte.';return}
bt.disabled=true;bt.textContent='Enviando…';
fetch(f.dataset.api,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({sitio:'rumbonorte',nombre:nombre,contacto:c,servicio:d.get('servicio')||'',zona:d.get('zona')||'',mensaje:d.get('mensaje')||'',web:d.get('web')||''})})
.then(function(r){if(!r.ok)throw 0;f.reset();bt.textContent='Enviado';av.textContent='¡Recibido! Te contestamos muy pronto.';setTimeout(function(){bt.disabled=false;bt.textContent='Pedir presupuesto'},4000)})
.catch(fallo)});
})();
'''

def main():
    (OUT / "assets/js").mkdir(parents=True, exist_ok=True)
    (OUT / "assets/js/rumbonorte.js").write_text(JS)
    (OUT / "index.html").write_text(inicio().replace('id="form-presupuesto"', f'id="form-presupuesto" data-api="{API}" data-wa="{WA}"'))
    (OUT / "aviso-legal.html").write_text(legal("aviso-legal", "Aviso legal", AVISO))
    (OUT / "privacidad.html").write_text(legal("privacidad", "Política de privacidad", PRIVACIDAD))
    (OUT / "404.html").write_text(pagina("404", f"Página no encontrada · {MARCA}", "Página no encontrada.",
        '<section class="legal"><div class="wrap"><h1>Aquí no hay nada.</h1><p>La página que buscas no existe.</p><p style="margin-top:24px"><a class="btn btn-azul" href="/">Volver al inicio</a></p></div></section>'))
    urls = "".join(f"<url><loc>{DOMINIO}{u}</loc></url>" for u in ["/", "/aviso-legal", "/privacidad"])
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n")
    print("ok")

main()
