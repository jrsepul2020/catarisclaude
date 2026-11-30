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

  /* Filtro de categorías en /recursos/ */
  var chips=document.querySelector('.chips');
  if(chips){
    var cards=[].slice.call(document.querySelectorAll('.rc'));
    var vacio=document.querySelector('.rc-vacio');
    chips.addEventListener('click',function(e){
      var b=e.target.closest('.chip'); if(!b)return;
      chips.querySelectorAll('.chip').forEach(function(c){c.setAttribute('aria-pressed','false')});
      b.setAttribute('aria-pressed','true');
      var f=b.getAttribute('data-f')||'';
      var n=0;
      cards.forEach(function(card){
        var ok=!f||(' '+card.getAttribute('data-cat')+' ').indexOf(' '+f+' ')>-1;
        card.hidden=!ok; if(ok)n++;
      });
      if(vacio)vacio.hidden=n>0;
    });
  }

  var f=document.getElementById('f'); if(!f)return;
  f.addEventListener('submit',function(ev){
    ev.preventDefault();
    var g=function(i){var el=document.getElementById(i);return el?(el.value||'').trim():''};
    var d={nombre:g('n'),email:g('e'),organizacion:g('o'),tipo_de_cata:g('mo'),
           participantes:g('c'),descripcion:g('d'),pagina:location.pathname};
    var lang=document.documentElement.lang;
    var T={es:['Enviando…','Solicitud enviada. Te respondemos lo antes posible.',
               'No se ha podido enviar. Escríbenos a info@cataris.pro o por WhatsApp.'],
           en:['Sending…','Request sent. We will get back to you as soon as possible.',
               'It could not be sent. Write to info@cataris.pro or on WhatsApp.'],
           pt:['A enviar…','Pedido enviado. Respondemos o mais depressa possível.',
               'Não foi possível enviar. Escreva para info@cataris.pro ou pelo WhatsApp.']}[lang]||[];
    var msg=document.getElementById('fmsg');
    var show=function(t,c){msg.textContent=t;msg.className='form-msg '+c;msg.hidden=false};
    if(!FORM_ENDPOINT){
      var b=Object.keys(d).map(function(k){return k+': '+d[k]}).join('\n');
      window.location.href='mailto:info@cataris.pro?subject='+
        encodeURIComponent('Solicitud · '+(d.organizacion||d.nombre))+'&body='+encodeURIComponent(b);
      return;
    }
    var btn=f.querySelector('button[type=submit]'), txt=btn.textContent;
    btn.disabled=true;btn.textContent=T[0];
    fetch(FORM_ENDPOINT,{method:'POST',headers:{'Accept':'application/json','Content-Type':'application/json'},
      body:JSON.stringify(d)})
    .then(function(r){if(!r.ok)throw 0;f.reset();show(T[1],'ok')})
    .catch(function(){show(T[2],'err')})
    .finally(function(){btn.disabled=false;btn.textContent=txt});
  });
})();
