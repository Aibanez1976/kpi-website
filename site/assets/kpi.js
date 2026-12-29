(function(){
  var b=document.querySelector('.hamburguesa'),m=document.querySelector('.menu');
  if(b&&m){b.addEventListener('click',function(){var a=m.classList.toggle('abierto');b.setAttribute('aria-expanded',a);});}
  document.querySelectorAll('.pestanas').forEach(function(g){
    g.querySelectorAll('button').forEach(function(btn){
      btn.addEventListener('click',function(){
        g.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-selected',x===btn);});
        var p=btn.closest('section,div').parentElement;
        p.querySelectorAll('.panel').forEach(function(x){x.hidden=(x.id!==btn.getAttribute('aria-controls'));});
      });
    });
  });
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('visible');io.unobserve(e.target);}});},{threshold:.15});
  document.querySelectorAll('.revelar').forEach(function(x){io.observe(x);});
  var pausa=document.querySelector('.pausa-btn');
  if(pausa){pausa.addEventListener('click',function(){var f=document.querySelector('.ducto-figura');f.classList.toggle('pausa');pausa.textContent=f.classList.contains('pausa')?'Reanudar animación':'Pausar animación';});}
  function hidratar(v){
    if(v.getAttribute('data-hydrated'))return;
    v.setAttribute('data-hydrated','1');
    var id=v.getAttribute('data-video');
    var f=document.createElement('iframe');
    f.src='https://www.youtube-nocookie.com/embed/'+id+'?rel=0';
    f.title='Video oficial del fabricante';
    f.setAttribute('allowfullscreen','');
    f.setAttribute('loading','lazy');
    f.setAttribute('allow','accelerometer; encrypted-media; gyroscope; picture-in-picture');
    f.style.position='absolute';f.style.inset='0';f.style.width='100%';f.style.height='100%';f.style.border='0';
    var cap=v.querySelector('span');if(cap)cap.hidden=true;
    v.appendChild(f);
  }
  function hidratarVideos(){
    var vs=document.querySelectorAll('.video-clic');
    if(!('IntersectionObserver' in window)){vs.forEach(hidratar);return;}
    var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){hidratar(e.target);io2.unobserve(e.target);}});},{rootMargin:'200px'});
    vs.forEach(function(v){io2.observe(v);});
  }
  if(document.readyState==='complete'){setTimeout(hidratarVideos,300);}
  else{window.addEventListener('load',function(){setTimeout(hidratarVideos,300);});}
  // modal de casos (no abandona la página)
  document.querySelectorAll('[data-caso-abrir]').forEach(function(btn){
    btn.addEventListener('click',function(){
      var d=document.getElementById(btn.getAttribute('data-caso-abrir'));
      if(d&&d.showModal)d.showModal();
    });
  });
  document.querySelectorAll('dialog.caso-modal').forEach(function(d){
    d.querySelectorAll('.cerrar').forEach(function(x){x.addEventListener('click',function(){d.close();});});
    d.addEventListener('click',function(e){if(e.target===d)d.close();});
  });
  var q=new URLSearchParams(location.search);
  var inter=q.get('interest');
  if(inter){var sel=document.querySelector('select[name=interest]');if(sel)sel.value=inter;}
  var mods=q.get('modulos');
  if(mods){mods.split(',').forEach(function(id){var c=document.querySelector('input[name=modulos][value="'+id+'"]');if(c)c.checked=true;});}
  var f=document.querySelector('form#lead');
  if(f){f.addEventListener('submit',function(ev){
    ev.preventDefault();
    var ok=true;
    f.querySelectorAll('[required]').forEach(function(c){
      var e=document.getElementById('err-'+c.name)||c.parentElement.querySelector('.campo-error');
      var v=(c.value||'').trim();var mal=!v;
      if(c.name==='email'&&v&&!/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(v))mal=true;
      if(c.name==='message'&&v&&v.length<10)mal=true;
      if(c.name==='company'&&v&&v.length<2)mal=true;
      if(mal){ok=false;if(e)e.textContent='Campo obligatorio.';c.setAttribute('aria-invalid','true');}
      else{if(e)e.textContent='';c.removeAttribute('aria-invalid');}
    });
    var consent=f.querySelector('input[name=consent_data]');
    if(consent&&!consent.checked){ok=false;var ce=document.getElementById('err-consent_data');if(ce)ce.textContent='Debe autorizar el tratamiento de datos.';}
    if(!ok)return;
    var d=new FormData(f);var lineas=[];
    ['full_name','company','job_title','phone','country','interest','timeframe','email'].forEach(function(k){if(d.get(k))lineas.push(k+': '+d.get(k));});
    var mm=f.querySelectorAll('input[name=modulos]:checked');var ms=[];mm.forEach(function(x){ms.push(x.value);});
    if(ms.length)lineas.push('modulos: '+ms.join(', '));
    if(d.get('message'))lineas.push('mensaje: '+d.get('message'));
    var asunto='Solicitud de diagnóstico — '+(d.get('company')||'');
    var cuerpo=encodeURIComponent(lineas.join('\n')+'\n\n(Enviado desde kpi-amsolutions.com)');
    window.location.href='mailto:comercialkpi@kpi-amsolutions.com?subject='+encodeURIComponent(asunto)+'&body='+cuerpo;
    var ex=document.getElementById('exito');if(ex){ex.hidden=false;ex.scrollIntoView({behavior:'smooth',block:'center'});}
  });}
})();