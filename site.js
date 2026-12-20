(function(){
  var y=document.getElementById('year'); if(y) y.textContent=new Date().getFullYear();
  var M=window.Motion, reduceM=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var reveals=document.querySelectorAll('.reveal');
  function shown(el){ el.classList.add('in'); el.style.opacity=''; el.style.transform=''; }
  if(M&&!reduceM){
    // critically damped spring (no overshoot): content settles, it doesn't bounce
    M.inView(reveals,function(el){
      var d=el.classList.contains('d3')?.18:el.classList.contains('d2')?.12:el.classList.contains('d1')?.06:0;
      var sib=el.parentElement&&el.parentElement.classList.contains('idx')?Array.prototype.indexOf.call(el.parentElement.children,el)*.04:0;
      M.animate(el,{opacity:[0,1],transform:['translateY(16px)','translateY(0px)']},{type:M.spring,bounce:0,duration:.7,delay:d+sib}).then(function(){shown(el);});
    },{margin:'0px 0px -40px 0px'});
  } else { reveals.forEach(shown); }
  // nameplate: light catches the brushed metal as the pointer moves
  var plate=document.querySelector('.plate'), hero=document.querySelector('.hero');
  if(plate&&hero&&!reduceM&&window.matchMedia('(pointer:fine)').matches){
    var raf=0,px=30,py=20;
    hero.addEventListener('pointermove',function(e){
      var r=plate.getBoundingClientRect(); px=((e.clientX-r.left)/r.width*100); py=((e.clientY-r.top)/r.height*100);
      if(!raf) raf=requestAnimationFrame(function(){ raf=0; plate.style.setProperty('--mx',Math.max(-20,Math.min(120,px))+'%'); plate.style.setProperty('--my',Math.max(-20,Math.min(120,py))+'%'); });
    },{passive:true});
  }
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
