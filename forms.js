/* Enquiry forms: validation, file picker, submit to job system, then thanks page. */
(function(){
  var MAX_FILES = 10, MAX_BYTES = 15 * 1024 * 1024;
  document.querySelectorAll('.enq-form').forEach(function(form){
    var input = form.querySelector('input[type=file]'), drop = form.querySelector('.drop'),
        list = form.querySelector('.drop-list'), msg = form.querySelector('.form-msg'),
        btn = form.querySelector('.enq-submit'), files = [];
    function fmt(b){ return b > 1048576 ? (b / 1048576).toFixed(1) + 'MB' : Math.max(1, Math.round(b / 1024)) + 'KB'; }
    function total(){ return files.reduce(function(a, f){ return a + f.size; }, 0); }
    function show(){
      list.innerHTML = '';
      files.forEach(function(f, i){
        var s = document.createElement('span'); s.className = 'file-pill';
        s.textContent = f.name + ' (' + fmt(f.size) + ')';
        var x = document.createElement('button'); x.type = 'button'; x.setAttribute('aria-label', 'Remove ' + f.name); x.textContent = '×';
        x.addEventListener('click', function(e){ e.preventDefault(); files.splice(i, 1); show(); });
        s.appendChild(x); list.appendChild(s);
      });
      drop.classList.toggle('has-files', files.length > 0);
    }
    function add(fl){
      for (var i = 0; i < fl.length; i++) {
        if (files.length >= MAX_FILES) { say('Up to ' + MAX_FILES + ' files, please. Email any extras to us.'); break; }
        if (total() + fl[i].size > MAX_BYTES) { say(fl[i].name + ' takes it over 15MB. Email larger files to us instead.'); continue; }
        files.push(fl[i]);
      }
      show();
    }
    function say(t, ok){ msg.textContent = t || ''; msg.classList.toggle('ok', !!ok); }
    input.addEventListener('change', function(){ add(input.files); input.value = ''; });
    ['dragenter', 'dragover'].forEach(function(ev){ drop.addEventListener(ev, function(e){ e.preventDefault(); drop.classList.add('over'); }); });
    ['dragleave', 'drop'].forEach(function(ev){ drop.addEventListener(ev, function(e){ e.preventDefault(); drop.classList.remove('over'); }); });
    drop.addEventListener('drop', function(e){ if (e.dataTransfer && e.dataTransfer.files) add(e.dataTransfer.files); });

    form.addEventListener('submit', function(e){
      e.preventDefault(); say('');
      var bad = null;
      form.querySelectorAll('[required]').forEach(function(el){
        var wrap = el.closest('.ff'), ok;
        if (el.type === 'radio') ok = !!form.querySelector('input[name="' + el.name + '"]:checked');
        else ok = el.value.trim() !== '' && (el.type !== 'email' || /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(el.value.trim()));
        if (wrap) wrap.classList.toggle('err', !ok);
        if (!ok && !bad) bad = el;
      });
      if (bad) { say('Please fill in the highlighted fields.'); bad.focus(); return; }
      var fd = new FormData(form); fd.delete('file');
      files.forEach(function(f){ fd.append('file', f, f.name); });
      btn.disabled = true; btn.classList.add('sending'); btn.firstChild.nodeValue = 'Sending ';
      fetch(form.action, { method: 'POST', body: fd })
        .then(function(r){ if (!r.ok) throw new Error(r.status); window.location.href = form.getAttribute('data-thanks'); })
        .catch(function(){
          btn.disabled = false; btn.classList.remove('sending'); btn.firstChild.nodeValue = 'Try again ';
          say('That didn’t go through. Please try again, or call 0481 583 220.');
        });
    });
    form.addEventListener('input', function(e){ var w = e.target.closest && e.target.closest('.ff'); if (w) w.classList.remove('err'); });
  });
})();
