(function(){
  var nav=document.getElementById('nav');
  var y=document.getElementById('y'); if(y)y.textContent=new Date().getFullYear();
  document.querySelectorAll('.menu button[data-dd]').forEach(function(b){
    b.addEventListener('click',function(){
      var li=b.parentNode, was=li.classList.contains('open');
      document.querySelectorAll('.menu li').forEach(function(x){x.classList.remove('open')});
      if(!was)li.classList.add('open');
    });
  });
  document.addEventListener('click',function(e){
    if(!e.target.closest('.menu'))document.querySelectorAll('.menu li').forEach(function(x){x.classList.remove('open')});
  });
  var bg=document.getElementById('burger');
  if(bg)bg.addEventListener('click',function(){
    var o=nav.classList.toggle('open'); bg.setAttribute('aria-expanded',o?'true':'false');
  });
  document.querySelectorAll('.menu a').forEach(function(a){
    a.addEventListener('click',function(){nav.classList.remove('open')});
  });

  /* ── Formulario ──────────────────────────────────────────────
     Pega aquí tu endpoint de Formspree y el formulario enviará solo.
     Si lo dejas vacío, se abre el correo del visitante.            */
  var FORM_ENDPOINT='';

  var f=document.getElementById('f'); if(!f)return;
  f.addEventListener('submit',function(ev){
    ev.preventDefault();
    var g=function(i){var el=document.getElementById(i);return el?(el.value||'').trim():''};
    var d={nombre:g('n'),organizacion:g('o'),muestras:g('m'),catadores:g('c'),
           correo:g('e'),telefono:g('t'),interes:g('mo'),mensaje:g('d'),pagina:location.pathname};
    var msg=document.getElementById('fmsg');
    var show=function(t,c){msg.textContent=t;msg.className='form-msg '+c;msg.hidden=false};
    if(!FORM_ENDPOINT){
      var b=Object.keys(d).map(function(k){return k+': '+d[k]}).join('\n');
      window.location.href='mailto:info@cataris.pro?subject='+
        encodeURIComponent('Solicitud · '+(d.organizacion||d.nombre))+'&body='+encodeURIComponent(b);
      return;
    }
    var btn=f.querySelector('button[type=submit]'), txt=btn.textContent;
    btn.disabled=true;btn.textContent='Enviando…';
    fetch(FORM_ENDPOINT,{method:'POST',headers:{'Accept':'application/json','Content-Type':'application/json'},
      body:JSON.stringify(d)})
    .then(function(r){if(!r.ok)throw 0;f.reset();
      show('Solicitud enviada. Te respondemos en menos de 24 horas laborables.','ok')})
    .catch(function(){show('No se ha podido enviar. Escríbenos a info@cataris.pro o por WhatsApp.','err')})
    .finally(function(){btn.disabled=false;btn.textContent=txt});
  });
})();
