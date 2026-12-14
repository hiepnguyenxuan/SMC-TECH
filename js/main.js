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

  /* Menu toàn màn hình (thiết kế mới) */
  var toggle = document.getElementById('navToggle');
  var mnav = document.getElementById('mnav');
  if (toggle && mnav) {
    var label = toggle.querySelector('.hd__menu-label');
    var setOpen = function (open) {
      mnav.classList.toggle('is-open', open);
      document.body.classList.toggle('menu-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      if (label) label.textContent = open ? toggle.dataset.labelClose : toggle.dataset.labelOpen;
      if (open) { mnav.hidden = false; } else { setTimeout(function () { if (!mnav.classList.contains('is-open')) mnav.hidden = true; }, 250); }
    };
    toggle.addEventListener('click', function () { setOpen(!mnav.classList.contains('is-open')); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && mnav.classList.contains('is-open')) { setOpen(false); toggle.focus(); } });

    var panelLinks = mnav.querySelectorAll('[data-panel]');
    var showPanel = function (id) {
      panelLinks.forEach(function (l) {
        var on = l.dataset.panel === id;
        l.classList.toggle('is-on', on);
        l.setAttribute('aria-expanded', String(on));
      });
      mnav.querySelectorAll('[data-panel-id]').forEach(function (p) { p.classList.toggle('is-active', p.dataset.panelId === id); });
    };
    var canHover = window.matchMedia('(hover: hover) and (min-width: 901px)');
    panelLinks.forEach(function (l) {
      l.addEventListener('mouseenter', function () { if (canHover.matches) showPanel(l.dataset.panel); });
      l.addEventListener('focus', function () { showPanel(l.dataset.panel); });
      l.addEventListener('click', function (e) {
        if (!l.classList.contains('is-on')) { e.preventDefault(); showPanel(l.dataset.panel); }
      });
    });
    mnav.querySelectorAll('.mnav__main > .mnav__item > .mnav__link:not([data-panel])').forEach(function (l) {
      l.addEventListener('mouseenter', function () { if (canHover.matches) showPanel(null); });
    });
    var cur = mnav.querySelector('.mnav__item.is-current [data-panel]');
    showPanel(cur ? cur.dataset.panel : 'svc');
  }

  /* Slider ảnh Hero */
  document.querySelectorAll('[data-slider]').forEach(function (el) {
    var slides = el.querySelectorAll('.h2-hero__slide');
    var dots = el.querySelectorAll('.h2-dot');
    if (slides.length < 2) return;
    var i = 0, timer;
    var go = function (n) {
      i = (n + slides.length) % slides.length;
      slides.forEach(function (s, k) { s.classList.toggle('is-active', k === i); });
      dots.forEach(function (d, k) { d.classList.toggle('is-active', k === i); d.setAttribute('aria-current', k === i ? 'true' : 'false'); });
    };
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var restart = function () { clearInterval(timer); if (!reduce) timer = setInterval(function () { go(i + 1); }, 6000); };
    dots.forEach(function (d, k) { d.addEventListener('click', function () { go(k); restart(); }); });
    var next = el.querySelector('[data-slide-next]');
    if (next) next.addEventListener('click', function () { go(i + 1); restart(); });
    restart();
  });

  /* Năng lực thiết bị: chọn máy → đổi ảnh, thanh cuộn tự vẽ */
  document.querySelectorAll('[data-cap]').forEach(function (el) {
    var items = el.querySelectorAll('.h2-eq');
    var slides = el.querySelectorAll('.h2-cap__slide');
    var dots = el.querySelectorAll('.h2-cap__dots .h2-dot');
    var list = el.querySelector('[data-cap-list]');
    var thumb = el.querySelector('[data-cap-thumb]');
    var pick = function (btn) {
      var n = +btn.dataset.index;
      items.forEach(function (b) { b.classList.toggle('is-active', b === btn); });
      slides.forEach(function (s, k) { s.classList.toggle('is-active', k === n); });
      dots.forEach(function (d, k) { d.classList.toggle('is-active', k === n); });
    };
    items.forEach(function (b) {
      b.addEventListener('click', function () { pick(b); });
      b.addEventListener('mouseenter', function () { if (window.matchMedia('(hover: hover)').matches) pick(b); });
    });
    if (list && thumb) {
      var sync = function () {
        var max = list.scrollHeight - list.clientHeight;
        var track = list.clientHeight - thumb.offsetHeight;
        thumb.parentNode.style.display = max > 0 ? '' : 'none';
        thumb.style.transform = 'translateY(' + (max > 0 ? (list.scrollTop / max) * track : 0) + 'px)';
      };
      list.addEventListener('scroll', sync, { passive: true });
      window.addEventListener('resize', sync);
      sync();
    }
  });

  /* Carousel ngang (dự án, tin tức): nút → cuộn một thẻ */
  document.querySelectorAll('[data-carousel]').forEach(function (el) {
    var track = el.querySelector('.h2-track');
    var next = el.querySelector('[data-carousel-next]');
    if (!track || !next) return;
    next.addEventListener('click', function () {
      var card = track.firstElementChild;
      var step = card ? card.getBoundingClientRect().width + 24 : track.clientWidth;
      var atEnd = track.scrollLeft + track.clientWidth >= track.scrollWidth - 4;
      track.scrollTo({ left: atEnd ? 0 : track.scrollLeft + step });
    });
  });

  /* Ghi nhớ ngôn ngữ đã chọn (trang gốc dùng để chuyển hướng) */
  document.querySelectorAll('.lang__item, .mnav__lang-item').forEach(function (a) {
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
