"""Bộ khung sinh trang tĩnh SMCTech: route, ngôn ngữ, layout, component dùng chung.

Mỗi trang được viết một lần với nội dung song ngữ t("VI", "EN");
build.py chạy từng trang cho cả hai ngôn ngữ và ghi ra /vi/... và /en/...
"""
import html
import json

LANG = "vi"          # ngôn ngữ đang render
CUR = ""             # đường dẫn trang đang render, vd "vi/dich-vu/"
CUR_KEY = ""
ROUTES = {}          # key -> (đường dẫn VI, đường dẫn EN)
PAGES = {}           # key -> hàm render trả về dict(title, desc, nav, body)
SEARCH = {"vi": [], "en": []}

SITE = "SMCTech"
PHONE = "(+84) 868 208 111"
PHONE_HREF = "tel:+84868208111"
EMAIL = "hello@cnctech.vn"


def route(key, vi, en):
    def deco(fn):
        ROUTES[key] = (vi, en)
        PAGES[key] = fn
        return fn
    return deco


def add_route(key, vi, en, fn):
    ROUTES[key] = (vi, en)
    PAGES[key] = fn


def t(vi, en):
    return vi if LANG == "vi" else en


def L(x):
    """Chọn bản ngôn ngữ của một cặp (vi, en); giá trị khác trả nguyên."""
    if isinstance(x, tuple) and len(x) == 2:
        return x[0] if LANG == "vi" else x[1]
    return x


def rel():
    return "../" * CUR.count("/")


def u(key, frag=""):
    return rel() + ROUTES[key][0 if LANG == "vi" else 1] + frag


def u_other(key):
    return rel() + ROUTES[key][1 if LANG == "vi" else 0]


def img(name):
    return rel() + "assets/img/" + name


def esc(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- components

def arrow(text):
    return f'{text} <span>→</span>'


def btn(label, href, kind="primary", arrow_=True, extra=""):
    label = arrow(label) if arrow_ else label
    return f'<a href="{href}" class="btn btn--{kind}"{extra}>{label}</a>'


def link_arrow(label, href, light=False):
    cls = "link-arrow link-arrow--light" if light else "link-arrow"
    return f'<a href="{href}" class="{cls}">{arrow(label)}</a>'


def heading(eyebrow, title, lead=None, tag="h2"):
    lead_html = f'<p class="heading__lead">{lead}</p>' if lead else ""
    return (f'<div class="heading"><p class="eyebrow">{eyebrow}</p>'
            f'<{tag} class="heading__title">{title}</{tag}>{lead_html}</div>')


def section_head(eyebrow, title, lead=None, action=""):
    return f'<div class="section__head">{heading(eyebrow, title, lead)}{action}</div>'


def section(inner, cls="", id_=""):
    id_attr = f' id="{id_}"' if id_ else ""
    return f'<section class="section {cls}"{id_attr}><div class="container">{inner}</div></section>'


def breadcrumb(crumbs):
    items = [f'<a href="{u("home")}">{t("Trang chủ", "Home")}</a>']
    for label, key in crumbs:
        if key:
            items.append(f'<a href="{u(key)}">{label}</a>')
        else:
            items.append(f'<span aria-current="page">{label}</span>')
    sep = '<span class="breadcrumb__sep" aria-hidden="true">/</span>'
    return f'<nav class="breadcrumb" aria-label="Breadcrumb">{sep.join(items)}</nav>'


def page_hero(eyebrow, title, lead, crumbs, image=None, actions="", alt=""):
    lead_html = f'<p class="page-hero__lead">{lead}</p>' if lead else ""
    actions_html = f'<div class="hero__actions">{actions}</div>' if actions else ""
    media = ""
    mod = ""
    if image:
        mod = " page-hero__inner--media"
        media = (f'<div class="page-hero__media"><img src="{img(image)}" alt="{esc(alt)}">'
                 f'<span class="hero__accent"></span></div>')
    return (f'<section class="page-hero"><div class="container page-hero__inner{mod}">'
            f'<div class="page-hero__text">{breadcrumb(crumbs)}<p class="eyebrow">{eyebrow}</p>'
            f'<h1 class="page-hero__title">{title}</h1>{lead_html}{actions_html}</div>{media}</div></section>')


def subnav(items, active):
    out = []
    for k, label in items:
        attrs = ' is-active" aria-current="page' if k == active else ""
        out.append(f'<a href="{u(k)}" class="subnav__link{attrs}">{label}</a>')
    links = "".join(out)
    return f'<nav class="subnav" aria-label="{t("Mục con", "Section")}"><div class="container subnav__inner">{links}</div></nav>'


def cta_band(title=None, lead=None):
    title = title or t("Có bản vẽ? Gửi ngay để nhận báo giá nhanh.",
                       "Have a drawing? Send it for a fast quote.")
    lead = lead or t("Hỗ trợ file STEP, IGES, DWG, DXF, PDF. Kỹ sư SMCTech sẽ phản hồi kèm góp ý DFM nếu cần.",
                     "We accept STEP, IGES, DWG, DXF and PDF files. SMCTech engineers will reply with DFM feedback where needed.")
    return (f'<section class="cta-band"><div class="container cta-band__inner">'
            f'<div class="cta-band__text"><h2 class="cta-band__title">{title}</h2><p class="cta-band__lead">{lead}</p></div>'
            f'<div class="cta-band__actions">{btn(t("Yêu cầu báo giá", "Request a quote"), u("rfq"), "white")}'
            f'{btn(t("Liên hệ kỹ sư", "Talk to an engineer"), u("contact"), "ghost", False)}</div>'
            f'</div></section>')


def tags(items):
    return '<ul class="tags">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def badges(items):
    return '<ul class="badges">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def note(text):
    return f'<p class="note">{text}</p>'


def check_list(items, cls=""):
    return f'<ul class="check-list {cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def spec_table(rows, caption=None):
    cap = f"<caption>{caption}</caption>" if caption else ""
    body = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in rows)
    return f'<table class="spec-table">{cap}<tbody>{body}</tbody></table>'


def feature_grid(items, cols=3):
    """items: list of (title, text) hoặc (num, title, text)."""
    out = []
    for it in items:
        if len(it) == 3:
            num, title, text = it
            num_html = f'<span class="feature__num">{num}</span>'
        else:
            title, text = it
            num_html = ""
        out.append(f'<div class="feature">{num_html}<h3 class="feature__title">{title}</h3><p>{text}</p></div>')
    return f'<div class="features features--{cols}">' + "".join(out) + "</div>"


def steps(items, active_first=True):
    out = []
    n = len(items)
    for i, (title, text) in enumerate(items):
        line = '<span class="step__line"></span>' if i < n - 1 else ""
        act = " is-active" if (i == 0 and active_first) else ""
        out.append(f'<li class="step{act}"><div class="step__top"><span class="step__num">{i + 1:02d}</span>{line}</div>'
                   f'<h3>{title}</h3><p>{text}</p></li>')
    return f'<ol class="steps steps--{n}">' + "".join(out) + "</ol>"


def faq(items):
    return '<div class="faq">' + "".join(
        f'<details class="faq__item"><summary>{q}</summary><div class="faq__answer"><p>{a}</p></div></details>'
        for q, a in items) + "</div>"


def aside_cta():
    return (f'<div class="aside-card aside-card--orange"><h3>{t("Cần báo giá cho bản vẽ của bạn?", "Need a quote for your drawing?")}</h3>'
            f'<p>{t("Gửi file STEP, DWG, DXF hoặc PDF, kỹ sư SMCTech sẽ phản hồi kèm góp ý DFM.", "Send STEP, DWG, DXF or PDF files and our engineers will reply with DFM feedback.")}</p>'
            f'{btn(t("Gửi bản vẽ", "Send drawing"), u("rfq"), "white")}'
            f'<a class="aside-card__phone" href="{PHONE_HREF}">Hotline {PHONE}</a></div>')


# ------------------------------------------------------------------- forms

def field(label, name, type_="text", placeholder="", required=False, autocomplete="", value=""):
    req = " required" if required else ""
    star = " *" if required else ""
    ac = f' autocomplete="{autocomplete}"' if autocomplete else ""
    ph = f' placeholder="{esc(placeholder)}"' if placeholder else ""
    if type_ == "textarea":
        ctrl = f'<textarea name="{name}" rows="4"{ph}{req}></textarea>'
    else:
        val = f' value="{esc(value)}"' if value else ""
        ctrl = f'<input type="{type_}" name="{name}"{ph}{req}{ac}{val}>'
    return f'<label class="field"><span class="field__label">{label}{star}</span>{ctrl}</label>'


def select_field(label, name, options, required=False):
    req = " required" if required else ""
    star = " *" if required else ""
    opts = f'<option value="">{t("Chọn", "Select")}</option>' + "".join(
        f'<option value="{esc(o)}">{o}</option>' for o in options)
    return f'<label class="field"><span class="field__label">{label}{star}</span><select name="{name}"{req}>{opts}</select></label>'


def row(*fields):
    return '<div class="rfq-form__row">' + "".join(fields) + "</div>"


def upload_box():
    return (f'<label class="upload"><input type="file" name="files" multiple accept=".step,.stp,.iges,.igs,.dwg,.dxf,.pdf">'
            f'<span class="upload__icon" aria-hidden="true">⤒</span><span class="upload__text">'
            f'<strong class="upload__label">{t("Kéo thả hoặc chọn file bản vẽ", "Drag &amp; drop or browse drawing files")}</strong>'
            f'<small>STEP, IGES, DWG, DXF, PDF · {t("tối đa 50MB", "max 50MB")}</small></span></label>')


def form_wrap(inner, submit_label, redirect_key=None, success=None, cls="", id_=""):
    redirect = f' data-redirect="{u(redirect_key)}"' if redirect_key else ""
    success = success or t("Cảm ơn bạn! SMCTech sẽ liên hệ trong thời gian sớm nhất.",
                           "Thank you! SMCTech will get back to you shortly.")
    id_attr = f' id="{id_}"' if id_ else ""
    return (f'<form class="rfq-form {cls}"{id_attr} novalidate data-validate{redirect}'
            f' data-msg-error="{esc(t("Vui lòng điền đầy đủ các trường bắt buộc (*) và email hợp lệ.", "Please fill in all required fields (*) with a valid email."))}"'
            f' data-msg-success="{esc(success)}"'
            f' data-msg-filetype="{esc(t("File không đúng định dạng: ", "Unsupported file type: "))}"'
            f' data-msg-filesize="{esc(t("Tổng dung lượng vượt quá 50MB.", "Total file size exceeds 50MB."))}"'
            f' data-msg-files="{esc(t(" file đã chọn", " files selected"))}">'
            f'{inner}<button type="submit" class="btn btn--primary btn--block">{arrow(submit_label)}</button>'
            f'<p class="rfq-form__msg" role="status" aria-live="polite"></p>'
            f'<p class="rfq-form__privacy">{t("Thông tin của bạn được bảo mật theo", "Your information is protected under our")} '
            f'<a href="{u("privacy")}">{t("Chính sách quyền riêng tư", "Privacy Policy")}</a>.</p></form>')


def rfq_form_short():
    inner = (row(field(t("Họ và tên", "Full name"), "name", "text", t("Nguyễn Văn A", "Your name"), True, "name"),
                 field(t("Công ty", "Company"), "company", "text", t("Tên công ty", "Company name"), True, "organization"))
             + row(field("Email", "email", "email", t("email@congty.com", "name@company.com"), True, "email"),
                   field(t("Số lượng", "Quantity"), "quantity", "text", t("VD: 50 – 500 chiếc", "e.g. 50 – 500 pcs")))
             + field(t("Mô tả yêu cầu", "Project details"), "message", "textarea",
                     t("Vật liệu, độ dày, xử lý bề mặt, thời gian cần hàng...", "Material, thickness, finish, required delivery date..."))
             + upload_box())
    return form_wrap(inner, t("Gửi yêu cầu báo giá", "Send quote request"), "rfq-thanks", cls="split__media")


# ------------------------------------------------------------------ layout

def nav_link(key, label, active, sub=None):
    cls = "nav__link is-active" if key == active else "nav__link"
    if not sub:
        return f'<a href="{u(key)}" class="{cls}">{label}</a>'
    sub_links = "".join(f'<a href="{u(k)}">{lb}</a>' for k, lb in sub)
    return (f'<div class="nav__item has-sub"><a href="{u(key)}" class="{cls}">{label} <span class="nav__caret">▾</span></a>'
            f'<div class="nav__sub">{sub_links}</div></div>')


def header(active):
    from content_data import SERVICES, INDUSTRIES
    svc_sub = [(s["key"], s["name"]) for s in SERVICES] + [("services", t("Tất cả dịch vụ", "All services"))]
    ind_sub = [(i["key"], L(i["name"])) for i in INDUSTRIES] + [("industries", t("Tất cả ngành", "All industries"))]
    nav = "".join([
        nav_link("about", t("Giới thiệu", "About"), active),
        nav_link("services", t("Dịch vụ", "Services"), active, svc_sub),
        nav_link("industries", t("Ngành phục vụ", "Industries"), active, ind_sub),
        nav_link("capability", t("Năng lực &amp; QC", "Capabilities &amp; QC"), active),
        nav_link("projects", t("Dự án", "Projects"), active),
        nav_link("downloads", t("Tài liệu", "Downloads"), active),
        nav_link("news", t("Tin tức", "News"), active),
        nav_link("contact", t("Liên hệ", "Contact"), active),
    ])
    quote = t("Yêu cầu báo giá", "Request a quote")
    vi_active = " is-active" if LANG == "vi" else ""
    en_active = " is-active" if LANG == "en" else ""
    vi_href = u(CUR_KEY) if LANG == "vi" else u_other(CUR_KEY)
    en_href = u(CUR_KEY) if LANG == "en" else u_other(CUR_KEY)
    return f'''
  <div class="topbar">
    <div class="container topbar__inner">
      <div class="topbar__info">
        <a href="{PHONE_HREF}">Hotline: {PHONE}</a>
        <a href="mailto:{EMAIL}">Email: {EMAIL}</a>
        <span>{t("Nhà máy: KCN Bá Thiện, Phú Thọ", "Factory: Ba Thien Industrial Park, Phu Tho")}</span>
      </div>
      <div class="topbar__right">
        <a href="{u("search")}" class="topbar__search" aria-label="{t("Tìm kiếm", "Search")}">⌕ <span>{t("Tìm kiếm", "Search")}</span></a>
        <span class="topbar__member">{t("Thành viên CNCTech", "A member of CNCTech")}</span>
        <div class="lang">
          <a href="{vi_href}" class="lang__item{vi_active}" lang="vi" hreflang="vi">VI</a>
          <span class="lang__sep">|</span>
          <a href="{en_href}" class="lang__item{en_active}" lang="en" hreflang="en">EN</a>
        </div>
      </div>
    </div>
  </div>

  <header class="header" id="header">
    <div class="container header__inner">
      <a href="{u("home")}" class="header__logo" aria-label="SMCTech – {t("Trang chủ", "Home")}">
        <img src="{img("logo-smc-orange.svg")}" alt="SMCTech" width="250" height="58">
      </a>
      <nav class="nav" id="nav" aria-label="{t("Menu chính", "Main menu")}">
        {nav}
        <a href="{u("rfq")}" class="btn btn--primary nav__cta-mobile">{arrow(quote)}</a>
      </nav>
      <a href="{u("rfq")}" class="btn btn--primary header__cta">{arrow(quote)}</a>
      <button class="header__toggle" id="navToggle" aria-label="{t("Mở menu", "Open menu")}" aria-expanded="false" aria-controls="nav"
        data-label-open="{t("Mở menu", "Open menu")}" data-label-close="{t("Đóng menu", "Close menu")}">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>'''


def footer():
    from content_data import SERVICES, INDUSTRIES
    svc = "".join(f'<a href="{u(s["key"])}">{s["name"]}</a>' for s in SERVICES)
    ind = "".join(f'<a href="{u(i["key"])}">{L(i["name"])}</a>' for i in INDUSTRIES)
    return f'''
  <footer class="footer">
    <div class="container">
      <div class="footer__top">
        <div class="footer__brand">
          <img src="{img("logo-smc-white.svg")}" alt="SMCTech" width="220" height="51">
          <p class="footer__about">{t("SMCTech – thành viên CNCTech. Gia công kim loại tấm, khung máy và xử lý bề mặt cho ngành tự động hóa, bán dẫn, điện – điện tử.", "SMCTech – a member of CNCTech. Sheet metal fabrication, machine frames and surface treatment for the automation, semiconductor and electrical industries.")}</p>
          <ul class="footer__contact">
            <li>{t("Nhà xưởng số 3, KCN Bá Thiện – Khu 1, Bình Nguyên, Phú Thọ", "Factory No.3, Ba Thien IP – Section 1, Binh Nguyen, Phu Tho, Viet Nam")}</li>
            <li><a href="{PHONE_HREF}">{PHONE}</a></li>
            <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          </ul>
        </div>
        <nav class="footer__col" aria-label="{t("Dịch vụ", "Services")}">
          <h4>{t("DỊCH VỤ", "SERVICES")}</h4>{svc}
        </nav>
        <nav class="footer__col" aria-label="{t("Ngành phục vụ", "Industries")}">
          <h4>{t("NGÀNH PHỤC VỤ", "INDUSTRIES")}</h4>{ind}
        </nav>
        <nav class="footer__col" aria-label="{t("Công ty", "Company")}">
          <h4>{t("CÔNG TY", "COMPANY")}</h4>
          <a href="{u("about")}">{t("Câu chuyện SMCTech", "Our story")}</a>
          <a href="{u("factory")}">{t("Nhà máy KCN Bá Thiện", "Ba Thien factory")}</a>
          <a href="{u("certs")}">{t("Chứng chỉ &amp; chất lượng", "Certifications &amp; quality")}</a>
          <a href="{u("careers")}">{t("Tuyển dụng", "Careers")}</a>
        </nav>
        <nav class="footer__col" aria-label="{t("Tài nguyên", "Resources")}">
          <h4>{t("TÀI NGUYÊN", "RESOURCES")}</h4>
          <a href="{u("downloads")}">{t("Tài liệu tải về", "Downloads")}</a>
          <a href="{u("news")}">{t("Tin tức &amp; DFM", "News &amp; DFM")}</a>
          <a href="{u("faq")}">FAQ</a>
          <a href="{u("rfq")}">{t("Yêu cầu báo giá", "Request a quote")}</a>
          <a href="{u("contact")}">{t("Liên hệ", "Contact")}</a>
        </nav>
      </div>
      <div class="footer__bottom">
        <p>© 2026 SMCTech. {t("Thành viên CNCTech Group.", "A member of CNCTech Group.")}</p>
        <div class="footer__links">
          <a href="{u("privacy")}">{t("Chính sách bảo mật", "Privacy Policy")}</a>
          <a href="{u("terms")}">{t("Điều khoản sử dụng", "Terms of use")}</a>
          <a href="#">Facebook</a>
          <a href="#">YouTube</a>
        </div>
      </div>
    </div>
  </footer>'''


def layout(page):
    title = page["title"]
    full_title = title if CUR_KEY == "home" else f"{title} | SMCTech"
    vi_path, en_path = ROUTES[CUR_KEY]
    return f'''<!DOCTYPE html>
<html lang="{LANG}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{full_title}</title>
  <meta name="description" content="{esc(page["desc"])}">
  <link rel="alternate" hreflang="vi" href="{rel()}{vi_path}">
  <link rel="alternate" hreflang="en" href="{rel()}{en_path}">
  <link rel="icon" href="{img("logo-smc-orange.svg")}" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Nunito+Sans:opsz,wght@6..12,400;6..12,600;6..12,700;6..12,800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{rel()}css/style.css">
</head>
<body>
{header(page.get("nav", ""))}

  <main>
{page["body"]}
  </main>
{footer()}

  <script src="{rel()}js/main.js"></script>
</body>
</html>
'''


def json_script(id_, data):
    return f'<script type="application/json" id="{id_}">{json.dumps(data, ensure_ascii=False)}</script>'
