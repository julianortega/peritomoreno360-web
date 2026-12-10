// Pedidos online (primera versión, 10/12/2026): solo para recoger en Melancólicos o Majadahonda, con los platos
// cerrados. El pedido se manda a Flight Director, que recalcula los precios con su carta, cobra con el TPV
// virtual (Redsys) y, al pagar, lo mete en el KDS del local. El burrito a tu medida y el domicilio llegan después.
(function () {
  'use strict';
  var API = 'https://flightdirector.peritomoreno360.com';
  var KEY = 'pedido-v1';
  // Plato de la web → producto de la carta de Bestial en Flight Director.
  var FD = {
    salvaje: '5219570c-cf8e-4910-b607-6e4a0ad97696', indomita: 'd02ae6bb-9428-492d-b73c-2aec098fa0c4',
    jabali: '421fd944-8e53-4f8f-93c4-c39e6dcbd30f', inferno: '79e9f3b3-a4bd-41dd-912a-31fe50725595',
    nachos: 'dfd09da5-bd01-483d-b2d2-16cf5210fe1a', totoguaca: '69cbff0a-ad67-4ab1-8117-f748a2c0e139',
    totoqueso: '8c2a9dcc-ebd4-43f1-b7ea-0c91862f1d6c', guacaxl: 'ea90e028-b199-4947-a5d1-cd9306e93b5f',
    ipa: '915997d8-3280-4c5f-a584-223283171c8a', cocacola: '3c74ed40-18ff-4e88-b742-72c90c5d7898',
    cocazero: '34e0f2cc-9eb1-478e-a9cc-96963d64b66e', fantal: '183aeb3d-b391-4c6d-b39c-2c103f46881b',
    fantan: '9854c1cc-8773-4208-878b-f4977366992b', sprite: 'ce37ddae-cbda-4778-96fe-6852fb47b2d4',
    fuze: '05564d7b-c6a9-4dc2-ba29-636c281511a8', aqn: '27703e81-bcc8-4f64-939f-6fa329dadc4a',
    aql: 'a290d471-fdc5-4275-bd3d-2a33df0b61ad', agua: '9e520d32-2332-4124-b177-b542e4a49c0f',
    cookiebelga: '9765a1db-8e55-47ad-8d1a-4390f3c29e60'
  };
  var $ = function (s) { return document.querySelector(s); };
  function cart() { try { return JSON.parse(localStorage.getItem(KEY)) || { lines: [] }; } catch (e) { return { lines: [] }; } }
  var idDe = function (l) { return l.key && l.key.indexOf('p:') === 0 ? FD[l.key.slice(2)] : null; };

  // ---------- pago ----------
  var form = $('[data-pedido-form]');
  if (form) {
    var aviso = $('[data-pedido-aviso]'), err = $('[data-pedido-error]'), btn = $('[data-pagar]');
    var revisar = function () {
      var fuera = cart().lines.filter(function (l) { return !idDe(l); }).map(function (l) { return l.name; });
      aviso.hidden = !fuera.length;
      aviso.textContent = fuera.length ? 'De momento no podemos preparar online: ' + fuera.join(', ') + '. Quítalo del pedido para seguir (el burrito a tu medida llega en unos días).' : '';
      btn.disabled = !!fuera.length || !cart().lines.length;
    };
    revisar();
    window.addEventListener('storage', revisar);
    document.addEventListener('click', function (e) { if (e.target.closest('[data-step]')) setTimeout(revisar, 0); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      err.hidden = true;
      var lineas = cart().lines.filter(idDe).map(function (l) { return { id: idDe(l), cantidad: l.qty }; });
      var local = (form.querySelector('input[name="local"]:checked') || {}).value;
      var fallo = !lineas.length ? 'Tu pedido está vacío.' : !local ? 'Elige en qué local lo recoges.' : '';
      if (fallo) { err.hidden = false; err.textContent = fallo; return; }
      btn.disabled = true; btn.textContent = 'Preparando el pago…';
      fetch(API + '/api/pedidos-web', {
        method: 'POST', headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ marca: 'bestial', modo: 'recoger', local: local, nombre: $('#p-nombre').value, telefono: $('#p-tel').value,
          email: $('#p-email').value, hora: $('#p-hora').value, nota: $('#p-nota').value, alergia: $('#p-alergia').value, lineas: lineas })
      }).then(function (r) { return r.json().then(function (j) { if (!r.ok) throw new Error(j.error || 'Error'); return j; }); })
        .then(function (j) { location.href = j.url; })
        .catch(function (x) {
          err.hidden = false; err.textContent = x.message && x.message !== 'Failed to fetch' ? x.message : 'No hemos podido conectar. Inténtalo otra vez.';
          btn.disabled = false; btn.textContent = 'Pagar con tarjeta';
        });
    });
  }

  // ---------- vuelta del pago ----------
  var res = $('[data-resultado]');
  if (res) {
    var q = new URLSearchParams(location.search), r = q.get('r'), t = q.get('t');
    var txt = {
      ok: ['¡Pedido en marcha!', 'Ya está en cocina. Te esperamos en el local a la hora que nos has dicho; si dejaste correo, te llega la confirmación.'],
      espera: ['Pago recibido', 'El banco ha dicho que sí y estamos esperando la confirmación. En un momento entra en cocina.'],
      ko: ['El pago no se ha completado', 'No te hemos cobrado nada. Puedes intentarlo otra vez.']
    }[r] || ['Tu pedido', ''];
    res.querySelector('h1').textContent = txt[0];
    res.querySelector('p').textContent = txt[1];
    if (r === 'ok') { try { localStorage.removeItem(KEY); } catch (e) { /* nada */ } }
    var otra = res.querySelector('[data-reintentar]');
    if (r === 'ko' && t && /^[a-f0-9]{32}$/.test(t)) { otra.href = API + '/pedido-web/' + t; otra.hidden = false; }
  }
})();
