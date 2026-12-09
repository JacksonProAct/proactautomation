/* Brand sphere: logos on a rotating 3D globe. Drag or swipe to spin. */
(function(){
  var box = document.getElementById('brandSphere');
  if (!box) return;
  var items = [].slice.call(box.querySelectorAll('.bs-item'));
  var n = items.length, pts = [], R = 1;
  var golden = Math.PI * (3 - Math.sqrt(5));
  for (var i = 0; i < n; i++) {
    var y = 1 - (i / (n - 1)) * 2, r = Math.sqrt(1 - y * y), t = golden * i;
    pts.push([Math.cos(t) * r, y, Math.sin(t) * r]);
  }
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var ax = 0.18, ay = 0, vx = 0, vy = reduce ? 0 : 0.0032, auto = reduce ? 0 : 0.0032;
  var dragging = false, lx = 0, ly = 0, size = 0, visible = true, raf = null;
  function measure(){ size = box.clientWidth; }
  function render(){
    var half = size / 2, rad = size * 0.40;
    var cx = Math.cos(ax), sx = Math.sin(ax), cy = Math.cos(ay), sy = Math.sin(ay);
    for (var i = 0; i < n; i++) {
      var p = pts[i];
      var x1 = p[0] * cy + p[2] * sy, z1 = -p[0] * sy + p[2] * cy;
      var y2 = p[1] * cx - z1 * sx, z2 = p[1] * sx + z1 * cx;
      var depth = (z2 + 1) / 2;            /* 0 back .. 1 front */
      var s = 0.55 + depth * 0.55;
      var el = items[i];
      el.style.transform = 'translate(-50%,-50%) translate3d(' + (half + x1 * rad).toFixed(1) + 'px,' + (half + y2 * rad).toFixed(1) + 'px,0) scale(' + s.toFixed(3) + ')';
      el.style.opacity = (0.25 + depth * 0.75).toFixed(3);
      el.style.zIndex = Math.round(depth * 100);
      el.style.filter = depth < 0.45 ? 'grayscale(1)' : 'none';
    }
  }
  function tick(){
    if (!dragging) { vy += (auto - vy) * 0.02; vx *= 0.95; }
    ay += vy; ax = Math.max(-0.9, Math.min(0.9, ax + vx));
    render();
    raf = visible ? requestAnimationFrame(tick) : null;
  }
  function down(e){ dragging = true; box.classList.add('grab'); var t = e.touches ? e.touches[0] : e; lx = t.clientX; ly = t.clientY; }
  function move(e){
    if (!dragging) return;
    var t = e.touches ? e.touches[0] : e, dx = t.clientX - lx, dy = t.clientY - ly;
    lx = t.clientX; ly = t.clientY; vy = dx * 0.006; vx = dy * 0.004;
    if (reduce) { ay += vy; ax = Math.max(-0.9, Math.min(0.9, ax + vx)); render(); vy = vx = 0; }
  }
  function up(){ dragging = false; box.classList.remove('grab'); }
  box.addEventListener('mousedown', down);
  window.addEventListener('mousemove', move);
  window.addEventListener('mouseup', up);
  box.addEventListener('touchstart', down, {passive: true});
  box.addEventListener('touchmove', move, {passive: true});
  box.addEventListener('touchend', up);
  window.addEventListener('resize', function(){ measure(); render(); });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function(es){
      visible = es[0].isIntersecting;
      if (visible && !raf && !reduce) raf = requestAnimationFrame(tick);
    }).observe(box);
  }
  measure(); render(); box.classList.add('ready');
  if (!reduce) raf = requestAnimationFrame(tick);
})();
