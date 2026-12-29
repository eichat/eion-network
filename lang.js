// Перемикач мови службових сторінок і сторінки КУПОЛУ.
(function(){
  var box=document.getElementById('langSwitcher'); if(!box) return;
  var btn=box.querySelector('.lang-toggle');
  var set=function(o){ box.classList.toggle('open',o); btn.setAttribute('aria-expanded',o); };
  btn.onclick=function(){ set(!box.classList.contains('open')); };
  document.addEventListener('click',function(e){ if(!box.contains(e.target)) set(false); });
  document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&box.classList.contains('open')){ set(false); btn.focus(); } });
  ['click','auxclick'].forEach(function(ev){ box.addEventListener(ev,function(e){
    var a=e.target.closest('[data-lang]'); if(!a) return;
    try{ localStorage.setItem('eion_lang',a.dataset.lang); }catch(_){}
    if(ev==='click') a.href=a.getAttribute('href').split('#')[0]+location.hash;
  }); });
})();
