// Спільна шапка й мова службових сторінок. Кожна мова - окрема сторінка.
(function(){
  var $=function(id){ return document.getElementById(id); };
  var get=function(k){ try{ return localStorage.getItem(k); }catch(e){ return null; } };
  var put=function(k,v){ try{ localStorage.setItem(k,v); }catch(e){} };
  // Мовні сторінки - /de/privacy/ тощо (tools/build-legal.py); /privacy/ - англійська.
  var sel=$('langSel'), cur=(location.pathname.match(/^\/([a-z]{2})\//)||[])[1];
  var go=function(l){ return [].filter.call(sel.options,function(o){ return o.lang===l; })[0]; };
  if(sel) sel.onchange=function(){ var o=sel.options[sel.selectedIndex]; put('eion_lang',o.lang); location.href=o.value+location.hash; };
  if(sel&&!cur){
    // Мова сайту має перевагу над мовою браузера.
    var o=go(get('eion_lang')||(navigator.language||'').slice(0,2).toLowerCase());
    if(o&&o.lang!=='en') location.replace(o.value+location.hash);
  }

  var nav=$('nav'), bg=$('burger'), set=function(o){ nav.classList.toggle('open',o); bg.setAttribute('aria-expanded',o); };
  bg.onclick=function(){ set(!nav.classList.contains('open')); };
  document.addEventListener('click',function(e){ if(!nav.contains(e.target)||e.target.closest('.nav-links a,.lang')) set(false); });
  document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&nav.classList.contains('open')){ set(false); bg.focus(); } });
})();
