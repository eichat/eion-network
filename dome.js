(function(){
  var R=document.documentElement,$=function(q){return document.querySelector(q)},P='/img/dome/';
  document.querySelectorAll('.lang a').forEach(function(a){a.addEventListener('click',function(){try{localStorage.setItem('eion_lang',a.lang)}catch(e){}})});
  var nav=$('nav'),bg=$('.burger'),lg=$('.lang'),set=function(o){nav.classList.toggle('open',o);bg.setAttribute('aria-expanded',o)};
  bg.onclick=function(){lg.open=false;set(!nav.classList.contains('open'))};
  document.addEventListener('click',function(e){if(!lg.contains(e.target))lg.open=false;if(!nav.contains(e.target)||lg.contains(e.target))set(false)});
  document.addEventListener('keydown',function(e){if(e.key!=='Escape')return;if(lg.open){lg.open=false;lg.querySelector('summary').focus()}if(nav.classList.contains('open')){set(false);bg.focus()}});
  // День і ніч, як у грі: за годинником, а кнопкою можна подивитись інакше. Нічні картинки качаються лише вночі або за кнопкою.
  var bs=document.querySelectorAll('.sw button');
  function night(on){
    document.querySelectorAll(on?'.night[data-src]':'.day[data-src]').forEach(function(i){i.src=i.dataset.src;i.removeAttribute('data-src')});
    R.classList.toggle('is-night',on);
    bs.forEach(function(b){b.setAttribute('aria-pressed',(b.dataset.n==='1')===on)});
  }
  bs.forEach(function(b){b.onclick=function(){night(b.dataset.n==='1')}});
  var h=new Date().getHours();night(h>=19||h<6);
  // Сутичка: б'ють по черзі, другий ухиляється. Кадри - ті самі, що в грі.
  var A=$('.ftr.a'),B=$('.ftr.b'),F=[[A,'cossack'],[B,'samurai']];
  function pose(f,a,n){f[0].style.backgroundImage='url('+P+'f-'+f[1]+'-'+a+'.webp)';f[0].style.backgroundPosition=(n/7*100)+'% 0'}
  pose(F[0],'hit',7);pose(F[1],'hit',7);
  if(matchMedia('(prefers-reduced-motion: reduce)').matches){pose(F[0],'hit',3);pose(F[1],'dodge',3);return}
  var on=false,run=false,w=function(m){return new Promise(function(r){setTimeout(r,m)})};
  async function loop(){
    if(run)return;run=true;
    await Promise.all(F.flatMap(function(f){return['hit','dodge'].map(function(a){var i=new Image();i.src=P+'f-'+f[1]+'-'+a+'.webp';return i.decode().catch(function(){})})}));
    for(var t=0;on;t^=1){var x=F[t],y=F[1-t];
      for(var n=0;n<8;n++){pose(x,'hit',n);pose(y,'dodge',n);await w(95)}
      pose(y,'hit',7);await w(1100)}
    run=false}
  new IntersectionObserver(function(e){on=e[0].isIntersecting;if(on)loop()},{threshold:.3}).observe($('.stage'));
})();
