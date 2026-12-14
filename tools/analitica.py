"""Google Analytics 4 con Consent Mode v2 y aviso de cookies, común a las 4 webs (Marketing, 14/12/2026).

- Analítica DENEGADA por defecto: no se guarda ninguna cookie de Google hasta que se pulsa «Aceptar».
- La elección se recuerda en el navegador (localStorage «cookies-analitica» = si / no) y se puede cambiar
  con cualquier elemento [data-cookies] (botón en la política de cookies).
- Eventos: begin_checkout y purchase (pedidos web de Bestial y La Sardinera, valor en EUR que devuelve
  Flight Director), generate_lead (formularios de contacto) y click_telefono / click_whatsapp.

Uso en cada build:  from analitica import cabeza, aviso
    cabeza("G-XXXX")  → va dentro de <head>, lo antes posible
    aviso(politica)   → va justo antes de </body>; politica = enlace a la política de cookies
"""

def cabeza(id_medicion):
    return (
        "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
        "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500});"
        "try{if(localStorage.getItem('cookies-analitica')==='si')gtag('consent','update',{analytics_storage:'granted'})}catch(e){}"
        f"gtag('js',new Date());gtag('config','{id_medicion}');</script>"
        f'<script async src="https://www.googletagmanager.com/gtag/js?id={id_medicion}"></script>'
    )


_CSS = (
    "#ck{position:fixed;left:16px;right:16px;bottom:16px;z-index:9999;max-width:560px;margin:0 auto;background:#fff;color:#1a1a1a;"
    "border:1px solid rgba(0,0,0,.12);border-radius:16px;box-shadow:0 10px 30px rgba(0,0,0,.15);padding:18px 20px;"
    "font:400 15px/1.5 system-ui,-apple-system,'Segoe UI',sans-serif}"
    "#ck p{margin:0 0 12px}#ck a{color:inherit;text-decoration:underline}"
    "#ck .ck-b{display:flex;gap:10px;flex-wrap:wrap}"
    "#ck button{font:inherit;font-weight:500;border-radius:300px;padding:.6em 1.3em;cursor:pointer;border:1px solid #1a1a1a;background:#fff;color:#1a1a1a}"
    "#ck button.ck-si{background:#1a1a1a;color:#fff}"
)

_JS = r"""(function(){
var K='cookies-analitica',en=(document.documentElement.lang||'').slice(0,2)==='en';
function lee(){try{return localStorage.getItem(K)}catch(e){return null}}
function guarda(v){try{localStorage.setItem(K,v)}catch(e){}}
function ev(n,p){if(window.gtag)gtag('event',n,p||{})}
function cierra(){var b=document.getElementById('ck');if(b)b.remove()}
function muestra(){
  if(document.getElementById('ck'))return;
  var b=document.createElement('div');b.id='ck';b.setAttribute('role','dialog');b.setAttribute('aria-label',en?'Cookies':'Aviso de cookies');
  b.innerHTML='<p>'+(en?'We use analytics cookies (Google Analytics) to see how the site is used and improve it, only if you accept. ':'Usamos cookies de analítica (Google Analytics) para saber cómo se usa la web y mejorarla, solo si las aceptas. ')+
    '<a href="__POLITICA__">'+(en?'More information':'Más información')+'</a></p><div class="ck-b"><button type="button" class="ck-si">'+(en?'Accept':'Aceptar')+'</button><button type="button" class="ck-no">'+(en?'Reject':'Rechazar')+'</button></div>';
  document.body.appendChild(b);
  b.querySelector('.ck-si').onclick=function(){guarda('si');if(window.gtag)gtag('consent','update',{analytics_storage:'granted'});cierra()};
  b.querySelector('.ck-no').onclick=function(){guarda('no');if(window.gtag)gtag('consent','update',{analytics_storage:'denied'});cierra()};
}
if(!lee())muestra();
document.addEventListener('click',function(e){
  var c=e.target.closest&&e.target.closest('[data-cookies]');if(c){e.preventDefault();muestra();return}
  var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href')||'';
  if(h.indexOf('tel:')===0)ev('click_telefono',{link_url:h});
  else if(/wa\.me|api\.whatsapp\.com/.test(h))ev('click_whatsapp',{link_url:h});
});
// Formularios y pedidos: se mira la respuesta de las llamadas a Flight Director.
var P='ga-pedido';
if(window.fetch){var f0=window.fetch;window.fetch=function(u,o){var p=f0.apply(this,arguments);try{
  var url=String(u&&u.url||u),post=o&&String(o.method||'').toUpperCase()==='POST';
  if(post&&/\/api\/(web-contacto|contacto)\b/.test(url))p.then(function(r){if(r.ok)ev('generate_lead',{form:url.split('/api/')[1]})}).catch(function(){});
  if(post&&/\/api\/pedidos-web\b/.test(url))p.then(function(r){if(!r.ok)return;r.clone().json().then(function(j){
    var v=Number(j.total)||0,t=((j.url||'').match(/pedido-web\/([a-f0-9]+)/)||[])[1]||'';
    try{localStorage.setItem(P,JSON.stringify({v:v,t:t}))}catch(e){}
    ev('begin_checkout',{currency:'EUR',value:v})}).catch(function(){})}).catch(function(){});
}catch(e){}return p}}
// Vuelta del pago con ?r=ok: compra hecha (una sola vez por pedido).
try{var q=new URLSearchParams(location.search);if(q.get('r')==='ok'){var d=JSON.parse(localStorage.getItem(P)||'null');
  if(d){localStorage.removeItem(P);ev('purchase',{transaction_id:d.t||q.get('t')||String(Date.now()),currency:'EUR',value:d.v})}}}catch(e){}
})();"""


def aviso(politica="/cookies"):
    return f"<style>{_CSS}</style><script>{_JS.replace('__POLITICA__', politica)}</script>"
