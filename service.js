// Спільна шапка й мова службових сторінок. Документи двомовні: українська, решта - англійською.
(function(){
  var $=function(id){ return document.getElementById(id); };
  var get=function(k){ try{ return localStorage.getItem(k); }catch(e){ return null; } };
  var put=function(k,v){ try{ localStorage.setItem(k,v); }catch(e){} };
  var enc=null;
  function setLang(l){
    ['uk','en'].forEach(function(x){ $(x).hidden=(l!==x); $('b-'+x).setAttribute('aria-pressed',l===x); });
    document.documentElement.lang=l;
    document.querySelectorAll('[data-uk][data-en]').forEach(function(el){ el.textContent=el.getAttribute('data-'+l); });
    // Меню веде на головну тією мовою, якою людина читала сайт (німецькою теж).
    var site=get('eion_lang'), home=l==='uk'?'/uk/':(site&&/^[a-z]{2}$/.test(site)&&site!=='uk'&&site!=='en'?'/'+site+'/':'/');
    document.querySelectorAll('a[data-home]').forEach(function(a){ a.href=home+a.getAttribute('data-home'); });
    put('eion-legal-lang',l);
  }
  ['uk','en'].forEach(function(x){ $('b-'+x).onclick=function(){
    var site=get('eion_lang'); if(!site||site==='uk'||site==='en') put('eion_lang',x);
    setLang(x);
    if(enc&&enc.lang){ enc.querySelectorAll('[data-enc]').forEach(function(e){ e.textContent=e.dataset.en; }); enc.removeAttribute('lang'); enc.dir='ltr'; }
  }; });
  // Мова сайту має перевагу над мовою браузера.
  var l=get('eion-legal-lang')||get('eion_lang')||(navigator.language||'').slice(0,2);
  setLang(l==='uk'?'uk':'en');
  // Схема шифрування є всіма мовами сайту, повний текст під нею - українською й англійською.
  var site=get('eion_lang')||l; enc=document.querySelector('#en .enc');
  if(enc&&l!=='uk'&&/^[a-z]{2}$/.test(site)&&site!=='uk'&&site!=='en') fetch('/locales/'+site+'.json').then(function(r){ return r.ok?r.json():null; }).then(function(t){
    if(!t||!t.enc_lead) return;
    enc.querySelectorAll('[data-enc]').forEach(function(e){ e.dataset.en=e.textContent; e.textContent=t['enc_'+e.dataset.enc]; });
    enc.lang=site; enc.dir=site==='ar'?'rtl':'ltr';
  }).catch(function(){});

  var nav=$('nav'), bg=$('burger'), set=function(o){ nav.classList.toggle('open',o); bg.setAttribute('aria-expanded',o); };
  bg.onclick=function(){ set(!nav.classList.contains('open')); };
  document.addEventListener('click',function(e){ if(!nav.contains(e.target)||e.target.closest('.nav-links a,.lang')) set(false); });
  document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&nav.classList.contains('open')){ set(false); bg.focus(); } });
})();
