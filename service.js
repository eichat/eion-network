// Спільна шапка й мова службових сторінок. Кожна мова - окрема сторінка.
(function(){
  var $=function(id){ return document.getElementById(id); };
  var get=function(k){ try{ return localStorage.getItem(k); }catch(e){ return null; } };
  // Мовні сторінки - /de/privacy/ тощо (tools/build-legal.py); /privacy/ - англійська.
  if(!/^\/[a-z]{2}\//.test(location.pathname)){
    // Мова сайту має перевагу над мовою браузера.
    var l=(get('eion_lang')||(navigator.language||'').slice(0,2)).toLowerCase();
    var o=/^[a-z]{2}$/.test(l)&&l!=='en'&&document.querySelector('#langDropdown [data-lang="'+l+'"]');
    if(o) location.replace(o.getAttribute('href')+location.hash);
  }

  var nav=$('nav'), bg=$('burger'), set=function(o){ nav.classList.toggle('open',o); bg.setAttribute('aria-expanded',o); };
  bg.onclick=function(){ set(!nav.classList.contains('open')); };
  document.addEventListener('click',function(e){ if(!nav.contains(e.target)||e.target.closest('.nav-links a,.lang-switcher')) set(false); });
  document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&nav.classList.contains('open')){ set(false); bg.focus(); } });
})();
