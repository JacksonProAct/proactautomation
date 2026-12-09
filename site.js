(function(){
  var y=document.getElementById('year'); if(y) y.textContent=new Date().getFullYear();
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:0.08,rootMargin:'0px 0px -30px 0px'});
    document.querySelectorAll('.reveal').forEach(function(el){io.observe(el);});
  } else { document.querySelectorAll('.reveal').forEach(function(el){el.classList.add('in');}); }
  var bar=document.getElementById('mbar'), contact=document.getElementById('contact'), nearContact=false;
  function upd(){ if(bar) bar.classList.toggle('show', window.scrollY>420 && !nearContact); }
  if(contact&&'IntersectionObserver' in window) new IntersectionObserver(function(es){nearContact=es[0].isIntersecting;upd();}).observe(contact);
  window.addEventListener('scroll',upd,{passive:true}); upd();
  var t=document.getElementById('navToggle'), m=document.getElementById('navMenu');
  if(t&&m){ t.addEventListener('click',function(){var o=m.classList.toggle('open'); t.setAttribute('aria-expanded',o?'true':'false');}); }
})();
