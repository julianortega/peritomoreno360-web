(function(){
var b=document.querySelector('.menu-btn'),n=document.getElementById('nav');
if(b&&n){b.addEventListener('click',function(){var a=n.classList.toggle('abierto');b.setAttribute('aria-expanded',a)});n.addEventListener('click',function(ev){if(ev.target.tagName==='A'){n.classList.remove('abierto');b.setAttribute('aria-expanded','false')}})}
var f=document.getElementById('form-presupuesto');if(!f)return;
f.addEventListener('submit',function(ev){ev.preventDefault();var d=new FormData(f),av=document.getElementById('aviso-form');
if(d.get('web'))return;
var nombre=(d.get('nombre')||'').trim(),email=(d.get('email')||'').trim(),msg=(d.get('mensaje')||'').trim();
if(!nombre||!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)||!msg){av.textContent='Rellena nombre, correo y qué necesitas.';return}
if(!f.ok.checked){av.textContent='Marca que has leído la política de privacidad.';return}
var cuerpo='Nombre: '+nombre+'\nCorreo: '+email+'\nTeléfono: '+(d.get('telefono')||'')+'\nZona: '+d.get('zona')+'\nServicio: '+d.get('servicio')+'\n\n'+msg;
location.href='mailto:'+f.dataset.to+'?subject='+encodeURIComponent('Presupuesto: '+d.get('servicio')+' ('+d.get('zona')+')')+'&body='+encodeURIComponent(cuerpo);
av.textContent='Se ha abierto tu correo con el mensaje listo. Si no se abre, escríbenos a '+f.dataset.to+'.'});
})();
