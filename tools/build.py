"""Sinh toàn bộ website tĩnh SMCTech (VI + EN).

Chạy từ thư mục web/:   python3 tools/build.py
Kết quả: vi/**/index.html, en/**/index.html, index.html (chuyển hướng), 404.html
"""
import html
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import engine as E          # noqa: E402
import pages_main           # noqa: E402,F401  (đăng ký route)
import pages_more           # noqa: E402,F401

# 404.html được phục vụ ở mọi URL nên cần <base> tuyệt đối. Tự nhận gốc:
# GitHub Pages dự án -> "/SMC-TECH/", Vercel / tên miền riêng -> "/".
GH_PAGES_BASE = "/SMC-TECH/"
BASE_SCRIPT = ("<script>document.write('<base href=\"' + (location.pathname.indexOf('%s') === 0 ? '%s' : '/') + '\">');</script>"
               % (GH_PAGES_BASE, GH_PAGES_BASE))


def text_of(body_html, limit=900):
    s = re.sub(r"<script.*?</script>", " ", body_html, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(re.sub(r"\s+", " ", s)).strip()
    return s[:limit]


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def render(lang, key):
    E.LANG = lang
    E.CUR_KEY = key
    E.CUR = E.ROUTES[key][0 if lang == "vi" else 1]
    page = E.PAGES[key]()
    return page, E.layout(page)


def build():
    # dọn bản build cũ
    for d in ("vi", "en"):
        shutil.rmtree(os.path.join(ROOT, d), ignore_errors=True)

    out = {}
    for lang in ("vi", "en"):
        for key in E.ROUTES:
            page, doc = render(lang, key)
            path = E.ROUTES[key][0 if lang == "vi" else 1]
            out[(lang, key)] = doc
            if key not in ("search", "rfq-thanks"):
                E.SEARCH[lang].append({
                    "t": html.unescape(re.sub(r"<[^>]+>", "", page["title"])),
                    "d": html.unescape(page["desc"]),
                    "u": path,
                    "x": text_of(page["body"]),
                })

    # chèn chỉ mục tìm kiếm vào trang tìm kiếm
    for lang in ("vi", "en"):
        path = E.ROUTES["search"][0 if lang == "vi" else 1]
        rel = "../" * path.count("/")
        data = [dict(item, u=rel + item["u"]) for item in E.SEARCH[lang]]
        out[(lang, "search")] = out[(lang, "search")].replace("<!--SEARCH_INDEX-->", E.json_script("searchIndex", data))

    for (lang, key), doc in out.items():
        path = E.ROUTES[key][0 if lang == "vi" else 1]
        write(path + "index.html", doc)

    write("index.html", ROOT_REDIRECT)
    write("404.html", not_found())
    print(f"Đã sinh {len(out)} trang ({len(E.ROUTES)} trang × 2 ngôn ngữ) + index.html + 404.html")


ROOT_REDIRECT = """<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>SMCTech – Gia công kim loại tấm &amp; cơ khí chính xác</title>
  <link rel="alternate" hreflang="vi" href="vi/">
  <link rel="alternate" hreflang="en" href="en/">
  <link rel="alternate" hreflang="x-default" href="vi/">
  <meta http-equiv="refresh" content="0; url=vi/">
  <script>
    (function () {
      var saved = null;
      try { saved = localStorage.getItem('smc-lang'); } catch (e) {}
      var lang = saved || ((navigator.language || '').toLowerCase().indexOf('en') === 0 ? 'en' : 'vi');
      location.replace(lang + '/' + location.search + location.hash);
    })();
  </script>
</head>
<body>
  <p><a href="vi/">Tiếng Việt</a> · <a href="en/">English</a></p>
</body>
</html>
"""


def not_found():
    E.LANG = "vi"
    E.CUR_KEY = "home"
    E.CUR = ""
    body = f'''<section class="section center-block"><div class="container">
  <span class="center-block__code">404</span>
  <h1 class="center-block__title">Không tìm thấy trang</h1>
  <p class="center-block__lead">Trang bạn tìm có thể đã được di chuyển hoặc không tồn tại.<br><span lang="en">Page not found – the page may have moved or no longer exists.</span></p>
  <div class="hero__actions center-block__actions">
    <a href="vi/" class="btn btn--primary">Về trang chủ <span>→</span></a>
    <a href="en/" class="btn btn--outline-light" lang="en">Go to English site</a>
    <a href="vi/tim-kiem/" class="btn btn--outline-light">Tìm kiếm</a>
  </div>
</div></section>'''
    doc = E.layout(dict(title="Không tìm thấy trang (404)", desc="Không tìm thấy trang.", nav="", body=body))
    return doc.replace('<meta charset="UTF-8">\n', f'<meta charset="UTF-8">\n  {BASE_SCRIPT}\n  <meta name="robots" content="noindex">\n', 1)


if __name__ == "__main__":
    build()
