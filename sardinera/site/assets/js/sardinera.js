// Web de La Sardinera: menú móvil, año del pie y sección activa en la carta.
(function () {
  var t = document.querySelector('.nav-toggle'), n = document.getElementById('menu');
  if (t && n) t.addEventListener('click', function () {
    var o = n.classList.toggle('open'); t.setAttribute('aria-expanded', o ? 'true' : 'false');
  });
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
  var links = document.querySelectorAll('.subnav a');
  if (links.length && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (!en.isIntersecting) return;
        links.forEach(function (a) {
          var on = a.getAttribute('href') === '#' + en.target.id;
          a.classList.toggle('on', on);
          if (on && a.scrollIntoView) a.parentNode.scrollTo({ left: a.offsetLeft - 16, behavior: 'smooth' });
        });
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    document.querySelectorAll('.menu-sec').forEach(function (s) { io.observe(s); });
  }
})();

// ---------- Página «Carta»: en vivo desde el TPV de Majadahonda (Julián, 23/12/2026) ----------
// Mismas categorías, orden, nombres y precios que el TPV, y lo agotado hoy marcado. Si Flight Director no responde,
// se queda la carta de la página (que es la que leen los buscadores).
// Foto de cada plato, la misma del TPV y el comandero (Julián, 29/12/2026: foto grande en la carta de pedidos).
// Las bebidas se ven enteras (botellas y latas), lo demás recortado.
// Fotos que en FD son de otro plato: mejor sin foto (29/12/2026): café americano y su descafeinado (sale con un bollo)
// y mejillones en oliva (la lata es de los picantes).
window.sardSinFoto = { 'e2c64914-fe47-4195-889b-58f33f0f2832': 1, '21a48f99-0024-4b48-af6b-9671363bc09e': 1, '2b5cbe2b-4ab8-45a1-aabf-b966f6221963': 1 };
window.sardFoto = function (p, cat, esc) {
  if (!p.foto || window.sardSinFoto[p.id]) return '';
  var beb = /cerveza|vino|refresco|bebida|copa|chupito/i.test(cat);
  return '<img class="th' + (beb ? ' bebida' : '') + '" src="' + esc(p.foto) + '" alt="' + esc(p.nombre) + '" width="640" height="480" loading="lazy" decoding="async" onerror="var l=this.parentNode;this.remove();if(l)l.classList.remove(\'foto\')">';
};
// Franja de Regma bajo «Helados» en la carta (29/12/2026), también cuando la carta se pinta desde Flight Director.
window.sardNotaGrupo = function (nombre) {
  return /^helados$/i.test(String(nombre || '').trim()) ? '<div class="regma-nota"><img src="/assets/img/regma/regma-logo.png" alt="Regma" width="71" height="22" loading="lazy"><span>Helado natural Regma, hecho en Cantabria desde 1933</span></div>' : '';
};
(function () {
  var C = window.SARDINERA, caja = document.querySelector('[data-carta]');
  if (!C || !caja || !window.fetch) return;
  var esc = function (t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var slug = function (t) { return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); };
  var eur = function (n) { return n.toFixed(2).replace('.', ',') + ' €'; };
  fetch(C.api + '/api/pedidos-web?marca=' + encodeURIComponent(C.marca)).then(function (r) { return r.ok ? r.json() : null; }).then(function (c) {
    if (!c || !c.categorias || !c.categorias.length) return;
    var fotos = {};
    caja.querySelectorAll('li').forEach(function (li) { var im = li.querySelector('img.th'), h = li.querySelector('h4'); if (im && h) fotos[h.textContent.trim().toLowerCase()] = im.outerHTML; });
    var html = '', nav = '';
    c.categorias.forEach(function (cat) {
      var id = slug(cat.nombre);
      nav += '<a href="#' + id + '">' + esc(cat.nombre) + '</a>';
      html += '<section id="' + id + '" class="menu-sec"><div class="menu-head"><h2 class="display">' + esc(cat.nombre) + '</h2></div><div class="grps">';
      cat.grupos.forEach(function (g) {
        html += '<div class="grp">' + (g.nombre ? '<h3>' + esc(g.nombre) + '</h3>' + window.sardNotaGrupo(g.nombre) : '') + '<ul>';
        g.productos.forEach(function (p) {
          var fo = window.sardFoto(p, cat.nombre, esc) || fotos[p.nombre.trim().toLowerCase()] || '';
          html += '<li class="' + (p.agotado ? 'off' : '') + (fo ? ' foto' : '') + '">' + fo + '<div><h4>' + esc(p.nombre) + '</h4>' +
            (p.descripcion ? '<p>' + esc(p.descripcion) + '</p>' : '') + (p.agotado ? '<p class="agotado"><b>Agotado hoy</b></p>' : '') + '</div><span class="p">' + eur(p.precio) + '</span></li>';
        });
        html += '</ul></div>';
      });
      html += '</div></section>';
    });
    caja.innerHTML = html;
    // Schema Menu (SEO, 28/12/2026): el mismo del TPV, sin lo agotado hoy. Si falla, queda el de la página.
    try {
      var ld = document.querySelector('script[type="application/ld+json"]'), dj = JSON.parse(ld.textContent);
      var menu = (dj['@graph'] || []).filter(function (x) { return x['@type'] === 'Menu'; })[0];
      if (menu) {
        menu.hasMenuSection = c.categorias.map(function (cat) {
          var items = [];
          cat.grupos.forEach(function (g) { g.productos.forEach(function (p) {
            if (p.agotado) return;
            var it = { '@type': 'MenuItem', name: p.nombre.trim() };
            if (p.descripcion) it.description = p.descripcion.trim();
            it.offers = { '@type': 'Offer', price: Number(p.precio).toFixed(2), priceCurrency: 'EUR' };
            items.push(it);
          }); });
          return { '@type': 'MenuSection', name: cat.nombre, hasMenuItem: items };
        }).filter(function (x) { return x.hasMenuItem.length; });
        ld.textContent = JSON.stringify(dj);
      }
    } catch (e) {}
    var sub = document.querySelector('nav.subnav > div');
    if (sub) {
      sub.innerHTML = nav;
      var links = sub.querySelectorAll('a');
      if ('IntersectionObserver' in window) {
        var io = new IntersectionObserver(function (es) {
          es.forEach(function (en) { if (en.isIntersecting) links.forEach(function (a) { a.classList.toggle('on', a.getAttribute('href') === '#' + en.target.id); }); });
        }, { rootMargin: '-40% 0px -55% 0px' });
        caja.querySelectorAll('.menu-sec').forEach(function (s) { io.observe(s); });
      }
    }
  }).catch(function () {});
})();

// ---------- Pide online: cesta, modo (domicilio / recoger) y pago ----------
(function () {
  var C = window.SARDINERA, shop = document.querySelector('[data-shop]');
  var eur = function (n) { return n.toFixed(2).replace('.', ',') + ' €'; };
  var get = function (k, d) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } };
  var put = function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };

  // Página de vuelta del pago
  var est = document.querySelector('[data-estado]');
  if (est) {
    var q = new URLSearchParams(location.search), r = q.get('r'), t = q.get('t');
    var cual = r === 'ok' ? 'ok' : r === 'espera' ? 'espera' : 'ko';
    est.querySelector('.estado-' + cual).hidden = false;
    if (cual === 'ok') put('sard_cesta', {});
    var re = est.querySelector('[data-retry]');
    if (re && t && /^[a-f0-9]{32}$/.test(t) && C) re.href = C.api + '/pedido-web/' + t;
    return;
  }
  if (!shop || !C) return;

  var items = {};
  function leerItems() {
    items = {};
    shop.querySelectorAll('li[data-id]').forEach(function (li) {
      items[li.dataset.id] = { li: li, name: li.querySelector('h4').textContent, sala: +li.dataset.sala, dom: li.dataset.dom === '' ? null : +li.dataset.dom };
    });
  }
  leerItems();
  var cesta = get('sard_cesta', {}), modo = C.domicilio ? get('sard_modo', 'domicilio') : 'recoger';
  Object.keys(cesta).forEach(function (id) { if (!items[id]) delete cesta[id]; });

  // La carta en vivo, la misma del TPV del local (Julián, 23/12/2026): categorías, orden, nombres y precios, y lo
  // agotado hoy sale agotado. Si Flight Director no responde, se queda la carta de la página.
  var esc = function (t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var slug = function (t) { return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); };
  function cartaEnVivo(c) {
    var fotos = {};
    shop.querySelectorAll('li[data-id]').forEach(function (li) { var im = li.querySelector('img.th'); if (im) fotos[li.dataset.id] = im.outerHTML; });
    var html = '', nav = '';
    c.categorias.forEach(function (cat) {
      var id = 'p-' + slug(cat.nombre);
      nav += '<a href="#' + id + '">' + esc(cat.nombre) + '</a>';
      html += '<section id="' + id + '" class="menu-sec"><div class="menu-head"><h2 class="display">' + esc(cat.nombre) + '</h2></div><div class="grps">';
      cat.grupos.forEach(function (g) {
        html += '<div class="grp">' + (g.nombre ? '<h3>' + esc(g.nombre) + '</h3>' : '') + '<ul>';
        g.productos.forEach(function (p) {
          var nota = p.agotado ? 'Agotado hoy' : !p.online ? 'Solo en el local' : '';
          var fo = window.sardFoto(p, cat.nombre, esc) || fotos[p.id] || '';
          html += '<li data-id="' + p.id + '" data-sala="' + p.precio.toFixed(2) + '" data-dom=""' + (p.agotado || !p.online ? ' data-no="1"' : '') + (fo ? ' class="foto"' : '') + '>' + fo +
            '<div><h4>' + esc(p.nombre) + '</h4>' + (p.descripcion ? '<p>' + esc(p.descripcion) + '</p>' : '') + (nota ? '<p class="agotado"><b>' + nota + '</b></p>' : '') + '</div>' +
            '<span class="p">' + eur(p.precio) + '</span>' + (p.agotado || !p.online ? '' : '<button class="add" type="button" aria-label="Añadir ' + esc(p.nombre) + '">+</button>') + '</li>';
        });
        html += '</ul></div>';
      });
      html += '</div></section>';
    });
    if (!html) return;
    shop.innerHTML = html;
    var sub = document.querySelector('nav.subnav > div'); if (sub) sub.innerHTML = nav;
    leerItems();
    Object.keys(items).forEach(function (id) { if (items[id].li.dataset.no) { items[id].no = true; items[id].li.classList.add('off'); } });
    Object.keys(cesta).forEach(function (id) { if (!items[id] || items[id].no) delete cesta[id]; });
    pinta();
  }
  fetch(C.api + '/api/pedidos-web?marca=' + encodeURIComponent(C.marca)).then(function (r) { return r.ok ? r.json() : null; })
    .then(function (c) { if (c && c.categorias) cartaEnVivo(c); }).catch(function () {});
  var precio = function (it) { return it.no ? null : modo === 'domicilio' ? it.dom : it.sala; };

  var $ = function (s) { return document.querySelectorAll(s); };
  var form = document.querySelector('[data-checkout]'), err = document.querySelector('[data-err]'), warn = document.querySelector('[data-warn]');

  // Horas: cada 15 min desde dentro de 30 min hasta las 23:00, hora de cierre (el local confirma si no llega).
  var sel = document.getElementById('p-hora');
  (function () {
    var d = new Date(Date.now() + 45 * 60000); d.setMinutes(Math.ceil(d.getMinutes() / 15) * 15, 0, 0);
    var fin = new Date(); fin.setHours(23, 0, 0, 0);
    for (; d <= fin; d = new Date(d.getTime() + 15 * 60000)) {
      var h = String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0');
      var o = document.createElement('option'); o.value = h; o.textContent = 'Hoy a las ' + h; sel.appendChild(o);
    }
  })();

  function pinta() {
    $('[data-mode]').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.mode === modo ? 'true' : 'false'); if (b.dataset.mode === 'domicilio' && !C.domicilio) b.hidden = true; });
    var info = document.querySelector('[data-mode-info]');
    if (info) info.textContent = modo === 'domicilio' ? 'Llevamos a ' + C.cps.join(', ') + ' · envío ' + eur(C.envio) + ' · pedido mínimo ' + eur(C.minimo) : 'Pide ahora y pasa a recogerlo por Av. de los Reyes Católicos, 8. Sin esperas.';
    $('[data-only="domicilio"]').forEach(function (el) { el.hidden = modo !== 'domicilio'; });
    var lines = document.querySelector('[data-lines]'), html = '', sub = 0, n = 0, fuera = [];
    Object.keys(items).forEach(function (id) {
      var it = items[id], p = precio(it), q = cesta[id] || 0;
      it.li.classList.toggle('off', p === null);
      it.li.querySelector('.p').textContent = eur(p === null ? it.sala : p);
      it.li.classList.toggle('in', q > 0);
      if (!q) return;
      if (p === null) { fuera.push(it.name); return; }
      sub += p * q; n += q;
      html += '<div class="line"><span class="q"><button type="button" data-menos="' + id + '" aria-label="Quitar uno">−</button><b>' + q + '</b><button type="button" data-mas="' + id + '" aria-label="Añadir uno">+</button></span><span class="nm">' + it.name + '</span><span class="pr">' + eur(p * q) + '</span></div>';
    });
    lines.innerHTML = html || '<p class="mut">Todavía no has añadido nada. ¡Empieza por un pincho de tortilla!</p>';
    var envio = modo === 'domicilio' && n ? C.envio : 0, total = sub + envio;
    document.querySelector('[data-subtotal]').textContent = eur(sub);
    document.querySelector('[data-ship-row]').hidden = modo !== 'domicilio';
    $('[data-total]').forEach(function (el) { el.textContent = eur(total); });
    var w = '';
    if (fuera.length) w = 'A domicilio no llevamos: ' + fuera.join(', ') + '. Se quedan en la cesta si eliges recoger.';
    else if (modo === 'domicilio' && n && sub < C.minimo) w = 'Te faltan ' + eur(C.minimo - sub) + ' para el pedido mínimo a domicilio.';
    warn.hidden = !w; warn.textContent = w;
    form.hidden = !n;
    var bar = document.querySelector('[data-cartbar]');
    bar.hidden = !n;
    document.querySelector('[data-bar-count]').textContent = n + (n === 1 ? ' producto' : ' productos');
    document.querySelector('[data-bar-total]').textContent = 'Ver pedido · ' + eur(total);
    put('sard_cesta', cesta); put('sard_modo', modo);
    return { sub: sub, n: n };
  }

  shop.addEventListener('click', function (ev) {
    var b = ev.target.closest('.add'); if (!b) return;
    var li = b.closest('li'), it = items[li.dataset.id];
    if (precio(it) === null) return;
    cesta[li.dataset.id] = (cesta[li.dataset.id] || 0) + 1;
    li.classList.remove('pop'); void li.offsetWidth; li.classList.add('pop');
    pinta();
  });
  document.querySelector('[data-lines]').addEventListener('click', function (ev) {
    var mas = ev.target.closest('[data-mas]'), menos = ev.target.closest('[data-menos]');
    if (mas) cesta[mas.dataset.mas] = Math.min(30, (cesta[mas.dataset.mas] || 0) + 1);
    if (menos) { var id = menos.dataset.menos; cesta[id] = (cesta[id] || 0) - 1; if (cesta[id] <= 0) delete cesta[id]; }
    pinta();
  });
  $('[data-mode]').forEach(function (b) { b.addEventListener('click', function () { modo = b.dataset.mode; pinta(); }); });

  var metodo = 'tarjeta';
  form.querySelectorAll('[data-pay]').forEach(function (b) { b.addEventListener('click', function () { metodo = b.dataset.pay; }); });
  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var f = new FormData(form), estado = pinta(), fallo = '';
    var lineas = Object.keys(cesta).filter(function (id) { return precio(items[id]) !== null; }).map(function (id) { return { id: id, cantidad: cesta[id] }; });
    if (!C.online) fallo = 'Los pedidos online empiezan muy pronto. Mientras, ven a vernos.';
    else if (!lineas.length) fallo = 'Tu pedido está vacío.';
    else if (!String(f.get('nombre')).trim()) fallo = 'Pon tu nombre.';
    else if (String(f.get('telefono')).replace(/\D/g, '').length < 9) fallo = 'Pon un teléfono para avisarte.';
    else if (modo === 'domicilio' && !String(f.get('direccion')).trim()) fallo = 'Falta la dirección de entrega.';
    else if (modo === 'domicilio' && C.cps.indexOf(String(f.get('cp')).trim()) < 0) fallo = 'De momento llevamos a ' + C.cps.join(', ') + '. Puedes elegir recoger.';
    else if (modo === 'domicilio' && estado.sub < C.minimo) fallo = 'El pedido mínimo a domicilio es de ' + eur(C.minimo) + '.';
    else if (!f.get('acepto')) fallo = 'Acepta las condiciones para seguir.';
    err.hidden = !fallo; err.textContent = fallo;
    if (fallo) return;
    var btns = form.querySelectorAll('[data-pay]'); btns.forEach(function (b) { b.disabled = true; });
    fetch(C.api + '/api/pedidos-web', {
      method: 'POST', headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ marca: C.marca, modo: modo, nombre: f.get('nombre'), telefono: f.get('telefono'), email: f.get('email'),
        direccion: f.get('direccion'), cp: f.get('cp'), hora: f.get('hora'), alergia: f.get('alergia'), nota: f.get('nota'), lineas: lineas })
    }).then(function (r) { return r.json(); }).then(function (d) {
      if (!d || !d.url) throw new Error((d && d.error) || 'No hemos podido hacer el pedido.');
      location.href = d.url + (metodo === 'bizum' ? '?metodo=bizum' : '');
    }).catch(function (e) {
      err.hidden = false; err.textContent = e.message && e.message !== 'Failed to fetch' ? e.message : 'No hemos podido conectar. Inténtalo otra vez.';
      btns.forEach(function (b) { b.disabled = false; });
    });
  });
  pinta();
})();

// ---------- Carrusel polaroid: pasa solo, se arrastra con el dedo o el ratón y se para al tocarlo ----------
(function () {
  document.querySelectorAll('[data-carrusel]').forEach(function (c) {
    var pista = c.querySelector('.car-pista'); if (!pista) return;
    var orig = Array.prototype.slice.call(pista.children);
    orig.forEach(function (n) { var k = n.cloneNode(true); k.setAttribute('aria-hidden', 'true'); k.tabIndex = -1; pista.appendChild(k); });
    var hoverReal = window.matchMedia && matchMedia('(hover: hover)').matches;
    var quieto = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    var vel = 0.045, pos = 0, ult = 0, parado = 0, visible = false, mitad = function () { return pista.scrollWidth / 2; };
    var pausa = function (ms) { parado = Date.now() + (ms || 2500); };
    function paso(t) {
      var dt = ult ? Math.min(t - ult, 50) : 16; ult = t;
      if (visible && !quieto && Date.now() > parado && !(hoverReal && c.matches(':hover'))) {
        pos += vel * dt;
        if (pos >= mitad()) pos -= mitad();
        c.scrollLeft = pos;
      } else { pos = c.scrollLeft; }
      requestAnimationFrame(paso);
    }
    c.addEventListener('scroll', function () {
      var m = mitad();
      if (c.scrollLeft >= m) c.scrollLeft -= m; else if (c.scrollLeft <= 0 && Date.now() < parado) c.scrollLeft += m;
    }, { passive: true });
    c.addEventListener('touchstart', function () { pausa(4000); }, { passive: true });
    c.addEventListener('wheel', function () { pausa(3000); }, { passive: true });
    c.addEventListener('focusin', function () { pausa(6000); });
    // Arrastrar con el ratón (en el móvil ya se arrastra con el dedo)
    var x0 = 0, s0 = 0, abajo = false, movido = false;
    c.addEventListener('mousedown', function (ev) { abajo = true; movido = false; x0 = ev.pageX; s0 = c.scrollLeft; c.classList.add('arrastrando'); pausa(60000); ev.preventDefault(); });
    window.addEventListener('mousemove', function (ev) { if (!abajo) return; var d = ev.pageX - x0; if (Math.abs(d) > 4) movido = true; c.scrollLeft = s0 - d; });
    window.addEventListener('mouseup', function () { if (!abajo) return; abajo = false; c.classList.remove('arrastrando'); pausa(2500); });
    c.addEventListener('click', function (ev) { if (movido) { ev.preventDefault(); movido = false; } }, true);
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }).observe(c); else visible = true;
    requestAnimationFrame(paso);
  });
})();
