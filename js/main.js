/* SMCTech – Trang chủ: tương tác cơ bản */
(function () {
  'use strict';

  /* Header: bóng đổ khi cuộn */
  var header = document.getElementById('header');
  function onScroll() {
    header.classList.toggle('is-scrolled', window.scrollY > 10);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* Menu mobile */
  var toggle = document.getElementById('navToggle');
  var nav = document.getElementById('nav');
  function closeNav() {
    nav.classList.remove('is-open');
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Mở menu');
  }
  toggle.addEventListener('click', function () {
    var open = nav.classList.toggle('is-open');
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Đóng menu' : 'Mở menu');
  });
  nav.addEventListener('click', function (e) {
    if (e.target.closest('a')) closeNav();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeNav();
  });

  /* Upload bản vẽ: kéo thả + hiển thị tên file */
  var MAX_BYTES = 50 * 1024 * 1024;
  var ALLOWED = ['step', 'stp', 'iges', 'igs', 'dwg', 'dxf', 'pdf'];
  var upload = document.getElementById('upload');
  var fileInput = document.getElementById('fileInput');
  var uploadLabel = document.getElementById('uploadLabel');
  var defaultLabel = uploadLabel.textContent;

  function validateFiles(files) {
    var total = 0;
    for (var i = 0; i < files.length; i++) {
      var ext = files[i].name.split('.').pop().toLowerCase();
      if (ALLOWED.indexOf(ext) === -1) return 'File "' + files[i].name + '" không đúng định dạng.';
      total += files[i].size;
    }
    if (total > MAX_BYTES) return 'Tổng dung lượng vượt quá 50MB.';
    return '';
  }

  function renderFiles() {
    var files = fileInput.files;
    if (!files || !files.length) {
      uploadLabel.textContent = defaultLabel;
      return;
    }
    uploadLabel.textContent = files.length === 1
      ? files[0].name
      : files.length + ' file đã chọn';
  }

  fileInput.addEventListener('change', renderFiles);
  ['dragenter', 'dragover'].forEach(function (evt) {
    upload.addEventListener(evt, function (e) {
      e.preventDefault();
      upload.classList.add('is-dragover');
    });
  });
  ['dragleave', 'drop'].forEach(function (evt) {
    upload.addEventListener(evt, function () {
      upload.classList.remove('is-dragover');
    });
  });
  upload.addEventListener('drop', function (e) {
    e.preventDefault();
    if (e.dataTransfer && e.dataTransfer.files.length) {
      fileInput.files = e.dataTransfer.files;
      renderFiles();
    }
  });

  /* Form RFQ: kiểm tra dữ liệu phía client.
     Chưa có backend – nối API gửi form tại chỗ đánh dấu TODO. */
  var form = document.getElementById('rfqForm');
  var msg = document.getElementById('rfqMsg');

  function setMsg(text, type) {
    msg.textContent = text;
    msg.className = 'rfq-form__msg' + (type ? ' is-' + type : '');
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var invalid = null;
    form.querySelectorAll('[required]').forEach(function (input) {
      var field = input.closest('.field');
      var ok = input.value.trim() !== '' && input.checkValidity();
      field.classList.toggle('is-invalid', !ok);
      if (!ok && !invalid) invalid = input;
    });
    if (invalid) {
      setMsg('Vui lòng điền đầy đủ các trường bắt buộc (*) và email hợp lệ.', 'error');
      invalid.focus();
      return;
    }
    var fileError = validateFiles(fileInput.files || []);
    if (fileError) {
      setMsg(fileError, 'error');
      return;
    }

    // TODO: gửi FormData(form) tới API / email khi có backend.
    setMsg('Cảm ơn bạn! Kỹ sư SMCTech sẽ liên hệ trong thời gian sớm nhất.', 'success');
    form.reset();
    renderFiles();
  });

  form.addEventListener('input', function (e) {
    var field = e.target.closest('.field');
    if (field) field.classList.remove('is-invalid');
  });
})();
