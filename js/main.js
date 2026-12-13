/* SMCTech – tương tác dùng chung cho mọi trang (VI + EN).
   Thông báo theo ngôn ngữ lấy từ data-* trong HTML do tools/build.py sinh ra. */
(function () {
  'use strict';

  /* Header: bóng đổ khi cuộn */
  var header = document.getElementById('header');
  if (header) {
    var onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > 10); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* Menu mobile */
  var toggle = document.getElementById('navToggle');
  var nav = document.getElementById('nav');
  if (toggle && nav) {
    var setLabel = function (open) {
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? toggle.dataset.labelClose : toggle.dataset.labelOpen);
    };
    var closeNav = function () { nav.classList.remove('is-open'); setLabel(false); };
    toggle.addEventListener('click', function () { setLabel(nav.classList.toggle('is-open')); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) closeNav(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeNav(); });
  }

  /* Ghi nhớ ngôn ngữ đã chọn (trang gốc dùng để chuyển hướng) */
  document.querySelectorAll('.lang__item').forEach(function (a) {
    a.addEventListener('click', function () {
      try { localStorage.setItem('smc-lang', a.getAttribute('lang')); } catch (e) {}
    });
  });

  /* Upload bản vẽ: kéo thả + hiển thị tên file */
  var MAX_BYTES = 50 * 1024 * 1024;
  var ALLOWED = ['step', 'stp', 'iges', 'igs', 'dwg', 'dxf', 'pdf'];

  function setupUpload(box, form) {
    var input = box.querySelector('input[type="file"]');
    var label = box.querySelector('.upload__label');
    var defaultLabel = label.textContent;
    var render = function () {
      var files = input.files;
      if (!files || !files.length) { label.textContent = defaultLabel; return; }
      label.textContent = files.length === 1 ? files[0].name : files.length + form.dataset.msgFiles;
    };
    input.addEventListener('change', render);
    ['dragenter', 'dragover'].forEach(function (evt) {
      box.addEventListener(evt, function (e) { e.preventDefault(); box.classList.add('is-dragover'); });
    });
    ['dragleave', 'drop'].forEach(function (evt) {
      box.addEventListener(evt, function () { box.classList.remove('is-dragover'); });
    });
    box.addEventListener('drop', function (e) {
      e.preventDefault();
      if (e.dataTransfer && e.dataTransfer.files.length) { input.files = e.dataTransfer.files; render(); }
    });
    return { input: input, render: render };
  }

  function validateFiles(files, form) {
    var total = 0;
    for (var i = 0; i < files.length; i++) {
      var ext = files[i].name.split('.').pop().toLowerCase();
      if (ALLOWED.indexOf(ext) === -1) return form.dataset.msgFiletype + files[i].name;
      total += files[i].size;
    }
    return total > MAX_BYTES ? form.dataset.msgFilesize : '';
  }

  /* Form có data-validate: kiểm tra phía client.
     Chưa có backend – nối API gửi form tại chỗ đánh dấu TODO. */
  document.querySelectorAll('form[data-validate]').forEach(function (form) {
    var msg = form.querySelector('.rfq-form__msg');
    var box = form.querySelector('.upload');
    var upload = box ? setupUpload(box, form) : null;

    // Trang "Nhận tài liệu": tick sẵn tài liệu theo ?doc=
    var doc = new URLSearchParams(location.search).get('doc');
    if (doc) {
      var cb = form.querySelector('input[name="docs"][value="' + doc.replace(/[^a-z0-9-]/gi, '') + '"]');
      if (cb) cb.checked = true;
    }

    var setMsg = function (text, type) {
      msg.textContent = text;
      msg.className = 'rfq-form__msg' + (type ? ' is-' + type : '');
    };

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var invalid = null;
      form.querySelectorAll('[required]').forEach(function (input) {
        var field = input.closest('.field');
        var ok = input.value.trim() !== '' && input.checkValidity();
        if (field) field.classList.toggle('is-invalid', !ok);
        if (!ok && !invalid) invalid = input;
      });
      if (invalid) { setMsg(form.dataset.msgError, 'error'); invalid.focus(); return; }
      if (upload) {
        var fileError = validateFiles(upload.input.files || [], form);
        if (fileError) { setMsg(fileError, 'error'); return; }
      }

      // TODO: gửi FormData(form) tới API / email khi có backend.
      if (form.dataset.redirect) { location.href = form.dataset.redirect; return; }
      setMsg(form.dataset.msgSuccess, 'success');
      form.reset();
      if (upload) upload.render();
    });

    form.addEventListener('input', function (e) {
      var field = e.target.closest('.field');
      if (field) field.classList.remove('is-invalid');
    });
  });

  /* Bộ lọc chip (dự án, tin tức, thư viện) */
  document.querySelectorAll('[data-filter-group]').forEach(function (group) {
    var list = document.querySelector('[data-filter-items="' + group.dataset.filterGroup + '"]');
    if (!list) return;
    group.addEventListener('click', function (e) {
      var chip = e.target.closest('.chip');
      if (!chip) return;
      group.querySelectorAll('.chip').forEach(function (c) {
        c.classList.toggle('is-active', c === chip);
        c.setAttribute('aria-pressed', String(c === chip));
      });
      var f = chip.dataset.filter;
      Array.prototype.forEach.call(list.children, function (item) {
        item.classList.toggle('is-hidden', f !== 'all' && item.dataset.cat !== f);
      });
    });
  });

  /* Tìm kiếm toàn site (chỉ mục nhúng sẵn trong trang) */
  var indexEl = document.getElementById('searchIndex');
  if (indexEl) {
    var index = JSON.parse(indexEl.textContent);
    var input = document.getElementById('searchInput');
    var results = document.getElementById('searchResults');
    var count = document.getElementById('searchCount');
    var norm = function (s) {
      return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd');
    };
    var esc = function (s) {
      return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; });
    };
    var run = function (q) {
      results.innerHTML = '';
      var terms = norm(q.trim()).split(/\s+/).filter(Boolean);
      if (!terms.length) { count.textContent = count.dataset.hint; return; }
      var hits = index.map(function (p) {
        var title = norm(p.t), hay = norm(p.t + ' ' + p.d + ' ' + p.x);
        var score = 0;
        for (var i = 0; i < terms.length; i++) {
          if (hay.indexOf(terms[i]) === -1) return null;
          score += title.indexOf(terms[i]) !== -1 ? 3 : 1;
        }
        return { p: p, score: score };
      }).filter(Boolean).sort(function (a, b) { return b.score - a.score; });
      count.textContent = hits.length
        ? hits.length + ' ' + count.dataset.found + ' “' + q.trim() + '”'
        : count.dataset.empty;
      results.innerHTML = hits.map(function (h) {
        return '<li><a href="' + esc(h.p.u) + '"><strong>' + esc(h.p.t) + '</strong><span>' + esc(h.p.d) + '</span></a></li>';
      }).join('');
    };
    var q = new URLSearchParams(location.search).get('q') || '';
    input.value = q;
    run(q);
    document.getElementById('searchForm').addEventListener('submit', function (e) {
      e.preventDefault();
      history.replaceState(null, '', '?q=' + encodeURIComponent(input.value));
      run(input.value);
    });
  }
})();
