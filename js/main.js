/* SMCTech – tương tác dùng chung cho mọi trang (VI + EN).
   Thông báo theo ngôn ngữ lấy từ data-* trong HTML do tools/build.py sinh ra. */
(function () {
  'use strict';

  /* Header: bóng đổ khi cuộn */
  var header = document.getElementById('header');
  if (header) {
    var compact = false;
    var onScroll = function () {
      var y = window.scrollY;
      header.classList.toggle('is-scrolled', y > 10);
      /* thu gọn khi đã cuộn qua phần đầu trang; ngưỡng trễ để không nhấp nháy */
      if (!compact && y > 240) { compact = true; header.classList.add('is-compact'); }
      else if (compact && y < 120) { compact = false; header.classList.remove('is-compact'); }
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* Menu toàn màn hình: tấm nền trượt xuống, chữ hiện lần lượt */
  var toggle = document.getElementById('navToggle');
  var mnav = document.getElementById('mnav');
  if (toggle && mnav) {
    var label = toggle.querySelector('.hd__menu-label');
    var sub = mnav.querySelector('.mnav__sub');
    var feat = mnav.querySelector('.mnav__feat');
    var bottom = mnav.querySelector('.mnav__bottom');
    var main = mnav.querySelector('.mnav__main');
    var canHover = window.matchMedia('(hover: hover) and (min-width: 901px)');
    var closeTimer = null;

    // thứ tự xuất hiện của từng dòng
    mnav.querySelectorAll('.mnav__list').forEach(function (ul) {
      Array.prototype.forEach.call(ul.children, function (li, k) { li.style.setProperty('--i', k); });
    });
    var setBase = function (el, ms) { if (el) el.style.setProperty('--base', ms + 'ms'); };

    var panelLinks = mnav.querySelectorAll('[data-panel]');
    var showPanel = function (id) {
      panelLinks.forEach(function (l) {
        var on = l.dataset.panel === id;
        l.classList.toggle('is-on', on);
        l.setAttribute('aria-expanded', String(on));
      });
      mnav.querySelectorAll('[data-panel-id]').forEach(function (p) { p.classList.toggle('is-active', p.dataset.panelId === id); });
    };
    var defaultPanel = function () {
      var cur = mnav.querySelector('.mnav__item.is-current [data-panel]');
      return cur ? cur.dataset.panel : (canHover.matches ? 'svc' : null);
    };

    var lockScroll = function (on) {
      if (on) {
        var sw = window.innerWidth - document.documentElement.clientWidth;
        if (sw > 0) document.body.style.paddingRight = sw + 'px';
      } else document.body.style.paddingRight = '';
      document.body.classList.toggle('menu-open', on);
    };
    var isOpen = function () { return mnav.classList.contains('is-open') && !mnav.classList.contains('is-closing'); };
    var open = function () {
      clearTimeout(closeTimer);
      mnav.classList.remove('is-closing');
      showPanel(defaultPanel());
      setBase(main, 260); setBase(sub, 420); setBase(feat, 520); setBase(bottom, 700);
      mnav.hidden = false;
      mnav.scrollTop = 0;
      void mnav.offsetWidth;            // để transition chạy từ trạng thái đóng
      mnav.classList.add('is-open');
      lockScroll(true);
      toggle.setAttribute('aria-expanded', 'true');
      if (label) label.textContent = toggle.dataset.labelClose;
      // sau khi mở xong, đổi menu con thì chữ hiện ngay, không chờ
      setTimeout(function () { if (isOpen()) setBase(sub, 0); }, 900);
    };
    var close = function () {
      if (!mnav.classList.contains('is-open')) return;
      mnav.classList.add('is-closing');
      toggle.setAttribute('aria-expanded', 'false');
      if (label) label.textContent = toggle.dataset.labelOpen;
      closeTimer = setTimeout(function () {
        mnav.classList.remove('is-open', 'is-closing');
        mnav.hidden = true;
        lockScroll(false);
      }, 680);
    };
    toggle.addEventListener('click', function () { isOpen() ? close() : open(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && isOpen()) { close(); toggle.focus(); } });

    panelLinks.forEach(function (l) {
      l.addEventListener('mouseenter', function () { if (canHover.matches && !l.classList.contains('is-on')) showPanel(l.dataset.panel); });
      l.addEventListener('focus', function () { if (!l.classList.contains('is-on')) showPanel(l.dataset.panel); });
      l.addEventListener('click', function (e) {
        if (!l.classList.contains('is-on')) { e.preventDefault(); showPanel(l.dataset.panel); }
      });
    });
  }

  /* Slider Hero (slide đầu là video nền; không tự chuyển để video chạy lặp) */
  document.querySelectorAll('[data-slider]').forEach(function (el) {
    var slides = el.querySelectorAll('.h2-hero__slide');
    var dots = el.querySelectorAll('.h2-dot');
    var bg = el.querySelector('.h2-hero__bgvideo');
    if (slides.length < 2) return;
    var i = 0;
    var go = function (n) {
      i = (n + slides.length) % slides.length;
      slides.forEach(function (s, k) { s.classList.toggle('is-active', k === i); });
      dots.forEach(function (d, k) { d.classList.toggle('is-active', k === i); d.setAttribute('aria-current', k === i ? 'true' : 'false'); });
      if (bg) { if (slides[i].contains(bg)) { var pr = bg.play(); if (pr && pr.catch) pr.catch(function () {}); } else bg.pause(); }
    };
    dots.forEach(function (d, k) { d.addEventListener('click', function () { go(k); }); });
    var next = el.querySelector('[data-slide-next]'), prev = el.querySelector('[data-slide-prev]');
    if (next) next.addEventListener('click', function () { go(i + 1); });
    if (prev) prev.addEventListener('click', function () { go(i - 1); });
    if (bg && window.matchMedia('(prefers-reduced-motion: reduce)').matches) bg.pause();
  });

  /* Popup xem video */
  (function () {
    var modal = document.getElementById('videoModal');
    if (!modal) return;
    var player = modal.querySelector('video');
    var bg = document.querySelector('.h2-hero__bgvideo');
    var opener = null;
    var open = function (src, btn) {
      opener = btn;
      if (player.getAttribute('src') !== src) player.setAttribute('src', src);
      modal.hidden = false;
      requestAnimationFrame(function () { modal.classList.add('is-open'); });
      document.body.classList.add('video-open');
      if (bg) bg.pause();
      player.currentTime = 0;
      player.muted = false;
      var pr = player.play(); if (pr && pr.catch) pr.catch(function () {});
      modal.querySelector('.vmodal__close').focus();
    };
    var close = function () {
      modal.classList.remove('is-open');
      document.body.classList.remove('video-open');
      player.pause();
      setTimeout(function () { if (!modal.classList.contains('is-open')) modal.hidden = true; }, 300);
      if (bg && bg.closest('.is-active')) { var pr = bg.play(); if (pr && pr.catch) pr.catch(function () {}); }
      if (opener) opener.focus();
    };
    document.querySelectorAll('[data-video-open]').forEach(function (b) {
      b.addEventListener('click', function (e) { e.preventDefault(); open(b.getAttribute('data-video-open'), b); });
    });
    modal.querySelectorAll('[data-video-close]').forEach(function (b) { b.addEventListener('click', close); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && modal.classList.contains('is-open')) close(); });
  })();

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

  /* Carousel ngang (dự án, tin tức): nút ← → cuộn một thẻ, ẩn nút khi ở đầu/cuối */
  document.querySelectorAll('[data-carousel]').forEach(function (el) {
    var track = el.querySelector('.h2-track');
    var next = el.querySelector('[data-carousel-next]');
    var prev = el.querySelector('[data-carousel-prev]');
    if (!track) return;
    var step = function () {
      var card = track.firstElementChild;
      return card ? card.getBoundingClientRect().width + 24 : track.clientWidth;
    };
    var update = function () {
      var max = track.scrollWidth - track.clientWidth;
      var atStart = track.scrollLeft <= 4, atEnd = track.scrollLeft >= max - 4;
      el.classList.toggle('is-start', atStart);
      el.classList.toggle('is-end', atEnd);
      if (prev) prev.disabled = atStart;
      if (next) next.disabled = atEnd;
    };
    if (next) next.addEventListener('click', function () { track.scrollBy({ left: step() }); });
    if (prev) prev.addEventListener('click', function () { track.scrollBy({ left: -step() }); });
    track.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
  });

  /* Hiệu ứng xuất hiện khi cuộn: mờ → rõ, bay vào lần lượt từ hai bên + vệt quét sáng */
  (function () {
    if (!('IntersectionObserver' in window)) return;
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var root = document.documentElement;
    var mark = function (el, dir, extra) {
      if (!el || el.hasAttribute('data-rv')) return;
      el.setAttribute('data-rv', dir);
      if (extra) extra.split(' ').forEach(function (c) { el.classList.add(c); });
    };
    var all = function (sel, fn) { document.querySelectorAll(sel).forEach(fn); };

    // Tiêu đề section: chữ bay từ trái, nút bên phải bay từ phải
    all('.h2-head', function (h) {
      var center = h.classList.contains('h2-head--center');
      h.querySelectorAll('.h2-head__text > *').forEach(function (el) { mark(el, center ? 'up' : 'left'); });
      mark(h.querySelector('.h2-head__action'), 'right');
    });
    all('.h2-about__text > *', function (el) { mark(el, 'left'); });
    mark(document.querySelector('.h2-about__img'), 'wipe-r');
    all('.h2-stat', function (el, i) { mark(el, i % 2 ? 'right' : 'left'); });
    mark(document.querySelector('.h2-ruler'), 'wipe');

    // Card dịch vụ / ngành: trái – giữa – phải
    all('.h2-grid3', function (g) {
      var kids = g.children, n = kids.length;
      Array.prototype.forEach.call(kids, function (el, i) {
        var dir = i === 0 ? 'left' : i === n - 1 ? 'right' : 'up';
        mark(el, dir, el.classList.contains('h2-card') ? 'rv-hud' : '');
      });
    });
    // Carousel: xen kẽ hai bên
    all('.h2-track > .h2-card', function (el, i) { mark(el, i % 2 ? 'right' : 'left', 'rv-hud'); });

    all('.h2-process__head > *', function (el) { mark(el, 'up'); });
    all('.h2-step', function (el, i) { mark(el, i % 2 ? 'right' : 'left'); });
    all('.h2-cap__list li', function (el) { mark(el, 'left'); });
    mark(document.querySelector('.h2-cap__media'), 'wipe-r');
    all('.h2-marquee', function (el, i) { mark(el, i % 2 ? 'right' : 'left'); });
    all('.h2-rfq__text > *', function (el) { mark(el, 'left'); });
    mark(document.querySelector('.h2-rfq__form'), 'right', 'rv-hud');
    all('.ft__row', function (r) {
      var kids = r.querySelectorAll(':scope > :not(.ft__vline)');
      kids.forEach(function (el, i) { mark(el, i ? 'right' : 'left'); });
    });

    // Trang con: banner, hàng dịch vụ, năng lực, thông số, aside, thiết bị, FAQ
    all('.h2-phero__content > *', function (el) { mark(el, 'up'); });
    all('.h2-svcrow', function (r) {
      var rev = r.classList.contains('h2-svcrow--rev');
      mark(r.querySelector('.h2-svcrow__img'), rev ? 'right' : 'left', 'rv-hud');
      r.querySelectorAll('.h2-svcrow__body > *').forEach(function (el) { mark(el, rev ? 'left' : 'right'); });
    });
    all('.h2-feat', function (el, i) { mark(el, i % 2 ? 'right' : 'left', 'rv-hud'); });
    all('.h2-ov__label, .h2-spec, .h2-ov .h2-note', function (el) { mark(el, 'up'); });
    all('.h2-aside > *', function (el) { mark(el, 'right'); });
    all('.h2-equip li', function (el) { mark(el, 'left'); });
    all('.h2-faq__item', function (el) { mark(el, 'up'); });

    // Trang Dịch vụ (danh sách + chi tiết v3)
    all('.svp-hero__content > *, .svd-intro > *, .svp-list__title', function (el) { mark(el, 'up'); });
    all('.svp-card', function (c) {
      var rev = c.classList.contains('svp-card--rev');
      mark(c.querySelector('.svp-card__img'), rev ? 'right' : 'left');
      c.querySelectorAll('.svp-card__text > *, .svp-card__body > a').forEach(function (el) { mark(el, rev ? 'left' : 'right'); });
    });
    all('.svd-h', function (el) { mark(el, 'left'); });
    all('.svd-cards > li', function (el, i) { mark(el, i % 3 === 0 ? 'left' : i % 3 === 2 ? 'right' : 'up'); });
    all('.svd-cap--l', function (el) { mark(el, 'left'); });
    all('.svd-cap--r', function (el) { mark(el, 'right'); });
    all('.svd-caps__img', function (el) { mark(el, 'zoom'); });
    all('.svd-gal__viewport, .svd-gal__nav', function (el) { mark(el, 'up'); });
    all('.svd-more__card', function (el, i) { mark(el, i === 0 ? 'left' : i === 2 ? 'right' : 'up'); });

    var targets = document.querySelectorAll('[data-rv]');
    if (!targets.length) return;
    root.classList.add('rv-on');

    // Đếm số cho ô số liệu
    var countUp = function (el) {
      var raw = el.textContent, m = raw.match(/^(\d[\d.,]*)/);
      if (!m) return;
      var sep = /\d[.,]\d{3}/.test(m[1]) ? m[1].replace(/\d/g, '').charAt(0) : '';
      var target = parseInt(m[1].replace(/[.,]/g, ''), 10), rest = raw.slice(m[1].length);
      var from = target >= 1000 ? Math.round(target * 0.9) : 0, t0 = null, dur = 1400;
      var fmt = function (v) { var s = String(v); return sep ? s.replace(/\B(?=(\d{3})+(?!\d))/g, sep) : s; };
      el.classList.add('is-counting');
      var step = function (ts) {
        if (!t0) t0 = ts;
        var p = Math.min(1, (ts - t0) / dur), e = 1 - Math.pow(1 - p, 3);
        el.textContent = fmt(Math.round(from + (target - from) * e)) + rest;
        if (p < 1) requestAnimationFrame(step); else { el.textContent = raw; el.classList.remove('is-counting'); }
      };
      requestAnimationFrame(step);
    };

    var io = new IntersectionObserver(function (entries) {
      var shown = entries.filter(function (e) { return e.isIntersecting; }).map(function (e) { return e.target; });
      shown.sort(function (a, b) { return a.compareDocumentPosition(b) & 4 ? -1 : 1; });
      shown.forEach(function (el, i) {
        el.style.setProperty('--rv-d', Math.min(i, 7) * 120 + 'ms');
        el.classList.add('is-in');
        io.unobserve(el);
        if (el.classList.contains('h2-stat')) setTimeout(function () { countUp(el.querySelector('strong')); }, Math.min(i, 7) * 120 + 200);
        setTimeout(function () { el.classList.add('rv-done'); }, 2200 + i * 120);
      });
    }, { threshold: 0.15, rootMargin: '0px 0px -8% 0px' });
    var po = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        (proxies.get(e.target) || []).forEach(function (el) {
          el.classList.add('is-in');
          setTimeout(function () { el.classList.add('rv-done'); }, 2200);
        });
        po.unobserve(e.target);
      });
    }, { threshold: 0.12 });
    // Phần tử "wipe" bị clip-path che kín nên theo dõi qua phần tử cha
    var proxies = new Map();
    targets.forEach(function (el) {
      if (/^wipe/.test(el.getAttribute('data-rv'))) {
        var p = el.parentElement;
        if (!proxies.has(p)) { proxies.set(p, []); po.observe(p); }
        proxies.get(p).push(el);
      } else io.observe(el);
    });
    // Cuộn nhảy (neo, kéo thanh cuộn) vượt qua phần tử: hiện luôn những gì đã nằm phía trên màn hình
    var sweepT = null;
    window.addEventListener('scroll', function () {
      if (sweepT) return;
      sweepT = setTimeout(function () {
        sweepT = null;
        document.querySelectorAll('[data-rv]:not(.is-in)').forEach(function (el) {
          var box = /^wipe/.test(el.getAttribute('data-rv')) ? el.parentElement : el;
          if (box.getBoundingClientRect().bottom < 0) {
            el.classList.add('is-in', 'rv-done');
            io.unobserve(el);
          }
        });
      }, 200);
    }, { passive: true });
  })();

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

/* ---- Nút nổi: hiện nút lên đầu trang khi đã cuộn ---- */
(function () {
  var fab = document.querySelector('.fab');
  if (!fab) return;
  var top = fab.querySelector('[data-totop]');
  var onScroll = function () { fab.classList.toggle('is-scrolled', window.scrollY > 600); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  top.addEventListener('click', function () {
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
  });
})();

/* ---- Chế độ "chỉ trang chủ" (bật/tắt bằng HOME_ONLY trong tools/engine.py) ----
   Khoá mọi link sang trang con; chỉ cho phép trang chủ VI/EN, neo (#) trên cùng trang, tel/mailto, link ngoài. */
(function () {
  var root = document.documentElement;
  if (!root.hasAttribute('data-home-only')) return;
  var en = root.lang === 'en';
  var msg = en ? 'This page is being updated. Please check back soon.' : 'Trang đang được cập nhật, vui lòng quay lại sau.';
  var toast, timer;
  var show = function () {
    if (!toast) {
      toast = document.createElement('div');
      toast.className = 'gate-toast';
      toast.setAttribute('role', 'status');
      document.body.appendChild(toast);
    }
    toast.textContent = msg;
    toast.classList.add('is-on');
    clearTimeout(timer);
    timer = setTimeout(function () { toast.classList.remove('is-on'); }, 2600);
  };
  var allowed = function (a) {
    var href = a.getAttribute('href');
    if (!href || href.charAt(0) === '#' || /^(tel:|mailto:|javascript:)/i.test(href)) return true;
    var url = new URL(href, location.href);
    if (url.origin !== location.origin) return true;
    if (/\/(vi|en)\/(index\.html)?$/.test(url.pathname)) return true;      // trang chủ VI / EN
    if (/\/(vi\/dich-vu|en\/services)\//.test(url.pathname)) return true;  // nhóm trang Dịch vụ đã mở
    if (url.pathname === location.pathname) return true;                    // neo trên cùng trang
    return false;
  };
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || allowed(a)) return;
    e.preventDefault();
    var rfq = document.getElementById('rfq');
    var isRfq = /\/(bao-gia|request-a-quote)\/(index\.html)?$/.test(new URL(a.href).pathname);
    if (!rfq && isRfq) { location.href = root.getAttribute('data-home') + '#rfq'; return; }  // trang không có form: về form ở trang chủ
    if (rfq && isRfq) {
      var mnav = document.getElementById('mnav'), tog = document.getElementById('navToggle');
      if (mnav && mnav.classList.contains('is-open') && tog) tog.click();
      rfq.scrollIntoView({ behavior: 'smooth', block: 'start' });
      return;
    }
    if (!a.hasAttribute('data-panel')) show();
  }, true);
  document.querySelectorAll('a[href]').forEach(function (a) { if (!allowed(a)) a.setAttribute('data-locked', ''); });
})();

/* ---- Chi tiết dịch vụ: slider ảnh sản phẩm + popup xem ảnh lớn ---- */
(function () {
  var gals = document.querySelectorAll('[data-gal]');
  if (!gals.length) return;
  var vi = (document.documentElement.lang || 'vi').indexOf('vi') === 0;
  var svg = function (d) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="' + d + '"/></svg>'; };

  gals.forEach(function (g) {
    var track = g.querySelector('.svd-gal__track');
    var pages = g.querySelectorAll('.svd-gal__page');
    var dots = g.querySelectorAll('.svd-gal__dot');
    var cur = 0;
    if (pages.length < 2) g.classList.add('svd-gal--single');
    var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var go = function (i, dir) {
      var prev = cur;
      cur = (i + pages.length) % pages.length;
      if (cur === prev) return;
      dir = dir || (cur > prev ? 1 : -1);
      // nhảy thẳng sang trang mới, rồi cho từng ảnh bay mờ vào lần lượt
      track.style.transition = 'none';
      track.style.transform = 'translateX(' + (-100 * cur) + '%)';
      void track.offsetWidth;
      track.style.transition = '';
      if (!still && pages[cur].animate) {
        pages[cur].querySelectorAll('.svd-gal__item').forEach(function (it, k) {
          it.animate([
            { opacity: 0, transform: 'translateX(' + (dir * 64) + 'px) scale(.96)', filter: 'blur(8px)' },
            { opacity: 1, transform: 'none', filter: 'blur(0)' }
          ], { duration: 700, delay: k * 110, easing: 'cubic-bezier(.16,1,.3,1)', fill: 'backwards' });
        });
      }
      pages.forEach(function (p, k) { if (k === cur) p.removeAttribute('inert'); else p.setAttribute('inert', ''); });
      dots.forEach(function (d, k) { d.classList.toggle('is-on', k === cur); });
    };
    g.querySelector('[data-gal-prev]').addEventListener('click', function () { go(cur - 1, -1); });
    g.querySelector('[data-gal-next]').addEventListener('click', function () { go(cur + 1, 1); });
    // vuốt trên điện thoại
    var x0 = null;
    track.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    track.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0; x0 = null;
      if (Math.abs(dx) > 50) go(cur + (dx < 0 ? 1 : -1), dx < 0 ? 1 : -1);
    });
  });

  // Popup dùng chung
  var lb = document.createElement('div');
  lb.className = 'lb';
  lb.setAttribute('role', 'dialog');
  lb.setAttribute('aria-modal', 'true');
  lb.setAttribute('aria-label', vi ? 'Xem ảnh lớn' : 'Image viewer');
  lb.innerHTML = '<figure class="lb__fig"><img class="lb__img" alt=""><figcaption class="lb__count"></figcaption></figure>'
    + '<button type="button" class="lb__btn lb__close" aria-label="' + (vi ? 'Đóng' : 'Close') + '">' + svg('M6 6l12 12M18 6L6 18') + '</button>'
    + '<button type="button" class="lb__btn lb__prev" aria-label="' + (vi ? 'Ảnh trước' : 'Previous image') + '">' + svg('M15 5l-7 7 7 7') + '</button>'
    + '<button type="button" class="lb__btn lb__next" aria-label="' + (vi ? 'Ảnh sau' : 'Next image') + '">' + svg('M9 5l7 7-7 7') + '</button>';
  document.body.appendChild(lb);
  var lbImg = lb.querySelector('.lb__img'), lbCount = lb.querySelector('.lb__count');
  var list = [], idx = 0, opener = null;

  var show = function (i) {
    idx = (i + list.length) % list.length;
    var it = list[idx];
    lbImg.classList.add('is-loading');
    lbImg.onload = function () { lbImg.classList.remove('is-loading'); };
    lbImg.src = it.getAttribute('data-lb');
    lbImg.alt = (it.querySelector('img') || {}).alt || '';
    lbCount.textContent = (idx + 1) + ' / ' + list.length;
  };
  var open = function (btn) {
    list = Array.prototype.slice.call(btn.closest('[data-gal]').querySelectorAll('[data-lb]'));
    opener = btn;
    show(list.indexOf(btn));
    lb.classList.add('is-open');
    document.documentElement.classList.add('lb-lock');
    lb.querySelector('.lb__close').focus();
  };
  var close = function () {
    lb.classList.remove('is-open');
    document.documentElement.classList.remove('lb-lock');
    if (opener) opener.focus();
  };
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-lb]');
    if (b) open(b);
  });
  lb.querySelector('.lb__close').addEventListener('click', close);
  lb.querySelector('.lb__prev').addEventListener('click', function () { show(idx - 1); });
  lb.querySelector('.lb__next').addEventListener('click', function () { show(idx + 1); });
  lb.addEventListener('click', function (e) { if (e.target === lb || e.target.classList.contains('lb__fig')) close(); });
  document.addEventListener('keydown', function (e) {
    if (!lb.classList.contains('is-open')) return;
    if (e.key === 'Escape') close();
    else if (e.key === 'ArrowLeft') show(idx - 1);
    else if (e.key === 'ArrowRight') show(idx + 1);
    else if (e.key === 'Tab') {  // giữ focus trong popup
      var f = lb.querySelectorAll('button'), first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });
  var sx = null;
  lb.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', function (e) {
    if (sx === null) return;
    var dx = e.changedTouches[0].clientX - sx; sx = null;
    if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1));
  });
})();
