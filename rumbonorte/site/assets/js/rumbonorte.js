(function(){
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
