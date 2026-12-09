(function(){
  var y=document.getElementById('year'); if(y) y.textContent=new Date().getFullYear();
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:0.08,rootMargin:'0px 0px -30px 0px'});
    document.querySelectorAll('.reveal').forEach(function(el){io.observe(el);});
  } else { document.querySelectorAll('.reveal').forEach(function(el){el.classList.add('in');}); }
  var bar=document.getElementById('mbar'), contact=document.getElementById('contact'), nearContact=false;
  function upd(){ var on=window.scrollY>420 && !nearContact; if(bar) bar.classList.toggle('show', on); var h=document.querySelector('header.nav'); if(h&&bar) h.classList.toggle('mbar-on', on); }
  if(contact&&'IntersectionObserver' in window) new IntersectionObserver(function(es){nearContact=es[0].isIntersecting;upd();}).observe(contact);
  window.addEventListener('scroll',upd,{passive:true}); upd();
  var t=document.getElementById('navToggle'), m=document.getElementById('navMenu'), hdr=document.querySelector('header.nav');
  function hs(){ if(hdr) hdr.classList.toggle('scrolled', window.scrollY>10); }
  window.addEventListener('scroll',hs,{passive:true}); hs();
  var lockY=0; function lock(o){ var b=document.body, h=document.documentElement; if(o===h.classList.contains('menu-lock')) return; if(o){ lockY=window.scrollY; b.style.position='fixed'; b.style.top=(-lockY)+'px'; b.style.left='0'; b.style.right='0'; h.classList.add('menu-lock'); } else { b.style.position=b.style.top=b.style.left=b.style.right=''; h.classList.remove('menu-lock'); h.style.scrollBehavior='auto'; window.scrollTo(0,lockY); h.style.scrollBehavior=''; } }
  function setMenu(o){ hdr.classList.toggle('open',o); lock(o); t.setAttribute('aria-expanded',o?'true':'false'); t.setAttribute('aria-label',o?'Close menu':'Menu'); }
  if(t&&m&&hdr){
    t.addEventListener('click',function(){ setMenu(!hdr.classList.contains('open')); });
    m.addEventListener('click',function(e){ if(e.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown',function(e){ if(e.key==='Escape') { setMenu(false); if(document.activeElement && hdr.contains(document.activeElement)) document.activeElement.blur(); } });
    window.addEventListener('resize',function(){ if(window.innerWidth>1060 && hdr.classList.contains('open')) setMenu(false); });
  }
  // smooth FAQ open/close
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('details').forEach(function(d){
    var sum=d.querySelector('summary'), body=d.querySelector('p'); if(!sum||!body||reduce) return;
    var wrap=document.createElement('div'); wrap.className='ans'; d.insertBefore(wrap,body); wrap.appendChild(body);
    sum.addEventListener('click',function(e){
      e.preventDefault();
      if(d.open){ wrap.style.height=wrap.scrollHeight+'px'; requestAnimationFrame(function(){ wrap.style.height='0px'; }); setTimeout(function(){ d.open=false; wrap.style.height=''; },350); }
      else { d.open=true; var h=wrap.scrollHeight; wrap.style.height='0px'; requestAnimationFrame(function(){ wrap.style.height=h+'px'; }); setTimeout(function(){ wrap.style.height=''; },360); }
    });
  });
})();
