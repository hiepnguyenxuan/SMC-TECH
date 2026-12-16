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


def _svgv(folder, name):
    """SVG đổi màu nhưng giữ tên file: thêm ?v=<hash> để trình duyệt tải lại."""
    return f"?v={asset_v(folder + name)}" if name.endswith(".svg") else ""


def img(name):
    return rel() + "assets/img/" + name + _svgv("assets/img/", name)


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

def img_h(name):
    """Ảnh/icon của bộ thiết kế mới (assets/home)."""
    return rel() + "assets/home/" + name + _svgv("assets/home/", name)


def ic_arrow(color="white", size="md"):
    """Mũi tên → của thiết kế (svg mũi tên xuống, xoay -90°)."""
    name = {"white": "ic-arrow-white.svg" if size == "md" else "ic-arrow-white-sm.svg",
            "orange": "ic-arrow-orange.svg", "gray": "ic-arrow-gray.svg", "dark": "ic-arrow-dark.svg" if size == "sm" else "ic-arrow-dark-md.svg"}[color]
    return f'<span class="ic-arr ic-arr--{size}" aria-hidden="true"><img src="{img_h(name)}" alt=""></span>'


def ic(name, cls="ic"):
    return f'<span class="{cls}" aria-hidden="true"><img src="{img_h(name)}" alt=""></span>'


def header(active):
    from content_data import SERVICES, INDUSTRIES, ARTICLES
    quote = t("Gửi yêu cầu báo giá", "Send quote request")
    vi_href = u(CUR_KEY) if LANG == "vi" else u_other(CUR_KEY)
    en_href = u(CUR_KEY) if LANG == "en" else u_other(CUR_KEY)
    chevs = (f'<span class="ic-chev" aria-hidden="true"><img src="{img_h("ic-chev-lg-white.svg")}" alt=""></span>'
             f'<span class="ic-chev ic-chev--on" aria-hidden="true"><img src="{img_h("ic-chev-lg-orange.svg")}" alt=""></span>')

    def item(key, label, panel=None):
        cur = " is-current" if key == active and key != "home" else ""
        if panel:
            return (f'<li class="mnav__item{cur}"><a href="{u(key)}" class="mnav__link" data-panel="{panel}" '
                    f'aria-expanded="false">{label}{chevs}</a></li>')
        return f'<li class="mnav__item{cur}"><a href="{u(key)}" class="mnav__link">{label}</a></li>'

    main = "".join([
        item("home", t("Trang chủ", "Home")),
        item("about", t("Giới thiệu", "About")),
        item("services", t("Dịch vụ", "Services"), "svc"),
        item("industries", t("Ngành dịch vụ", "Industries"), "ind"),
        item("capability", t("Năng lực thiết bị &amp; QC", "Equipment &amp; QC")),
        item("projects", t("Dự án &amp; Thư viện", "Projects &amp; Gallery")),
        item("downloads", t("Tài liệu tải về", "Downloads")),
        item("news", t("Tin tức &amp; DFM insights", "News &amp; DFM insights")),
        item("contact", t("Liên hệ", "Contact")),
    ])

    def panel(pid, links):
        lis = "".join(f'<li class="mnav__item"><a href="{u(k)}" class="mnav__link">{lb}</a></li>' for k, lb in links)
        return f'<ul class="mnav__list mnav__panel" data-panel-id="{pid}">{lis}</ul>'

    panels = (panel("svc", [("services", t("Danh sách dịch vụ", "All services"))] + [(s["key"], s["name"]) for s in SERVICES])
              + panel("ind", [(i["key"], L(i["name"])) for i in INDUSTRIES]))
    a = ARTICLES[1]
    feat = (f'<div class="mnav__feat">'
            f'<a href="{u(a["key"])}" class="mnav__feat-img" tabindex="-1"><img src="{img_h("menu-card.jpg")}" alt="" loading="lazy"></a>'
            f'<h3 class="mnav__feat-title"><a href="{u(a["key"])}">{L(a["title"])}</a></h3>'
            f'<p class="mnav__feat-text">{L(a["excerpt"])}</p>'
            f'<a href="{u(a["key"])}" class="hbtn hbtn--glass">{t("Xem chi tiết", "View details")}{ic_arrow("white", "sm")}</a>'
            f'</div>')
    vi_on = " is-active" if LANG == "vi" else ""
    en_on = " is-active" if LANG == "en" else ""
    return f'''
  <header class="hd" id="header">
    <button class="hd__menu" id="navToggle" type="button" aria-expanded="false" aria-controls="mnav"
      data-label-open="MENU" data-label-close="{t("ĐÓNG", "CLOSE")}">
      <span class="hd__menu-ic hd__menu-ic--open" aria-hidden="true"><img src="{img_h("ic-menu.svg")}" alt=""></span>
      <span class="hd__menu-ic hd__menu-ic--close" aria-hidden="true"><img src="{img_h("ic-close.svg")}" alt=""></span>
      <span class="hd__menu-label">MENU</span>
    </button>
    <a href="{u("home")}" class="hd__logo" aria-label="SMCTech – {t("Trang chủ", "Home")}">
      <img src="{img_h("logo-orange.svg")}" alt="SMCTech" width="278" height="64">
    </a>
    <a href="{u("rfq")}" class="hbtn hbtn--orange hd__cta"><span class="hd__cta-text">{quote}</span>{ic_arrow("white")}</a>
  </header>

  <div class="mnav" id="mnav" role="dialog" aria-modal="true" aria-label="{t("Menu chính", "Main menu")}" hidden>
    <div class="mnav__bg" aria-hidden="true"><img src="{img_h("menu-bg-v2.jpg")}" alt=""></div>
    <div class="mnav__inner">
      <div class="mnav__grid">
        <nav class="mnav__cols">
          <ul class="mnav__list mnav__main">{main}</ul>
          <div class="mnav__sub">{panels}</div>
        </nav>
        {feat}
      </div>
      <div class="mnav__bottom">
        <a href="{PHONE_HREF}" class="mnav__hotline">Hotline: {PHONE}</a>
        <div class="mnav__lang">
          <a href="{vi_href}" class="mnav__lang-item{vi_on}" lang="vi" hreflang="vi"><img src="{img_h("flag-vn.svg")}" alt="" width="28" height="20">VIETNAMESE</a>
          <span class="mnav__lang-sep" aria-hidden="true"></span>
          <a href="{en_href}" class="mnav__lang-item{en_on}" lang="en" hreflang="en"><img src="{img_h("flag-en.svg")}" alt="" width="28" height="20">ENGLISH</a>
        </div>
      </div>
    </div>
  </div>'''


FOOTER_EMAIL = "hello@smc.com.vn"
FOOTER_WEB = "www.smc.com.vn"
MAPS_URL = "https://www.google.com/maps/search/?api=1&query=Khu+c%C3%B4ng+nghi%E1%BB%87p+B%C3%A1+Thi%E1%BB%87n"
# Bản đồ nhúng (không cần API key), vệ tinh t=k. Google không tìm được chuỗi "Nhà xưởng số 3…" nên ghim theo KCN Bá Thiện (Phân khu I)
MAPS_EMBED = "https://maps.google.com/maps?q=Khu+c%C3%B4ng+nghi%E1%BB%87p+B%C3%A1+Thi%E1%BB%87n&t=k&z=15&hl=vi&output=embed"


def footer():
    from content_data import SERVICES, INDUSTRIES
    svc = f'<a href="{u("services")}">{t("Danh sách dịch vụ", "All services")}</a>' + "".join(f'<a href="{u(s["key"])}">{s["name"]}</a>' for s in SERVICES)
    ind = "".join(f'<a href="{u(i["key"])}">{L(i["name"])}</a>' for i in INDUSTRIES)
    cat = "".join(f'<a href="{u(k)}">{lb}</a>' for k, lb in [
        ("about", t("Giới thiệu", "About")), ("projects", t("Dự án & Thư viện", "Projects & Library")),
        ("downloads", t("Tài liệu tải về", "Downloads")), ("news", t("Tin tức & DFM insights", "News & DFM insights")),
        ("contact", t("Liên hệ", "Contact"))])
    soc = (f'<a href="#" class="ft__soc ft__soc--fb" aria-label="Facebook"><img src="{img_h("soc-facebook.svg")}" alt="" width="40" height="40"></a>'
           f'<a href="#" class="ft__soc" aria-label="YouTube"><img src="{img_h("soc-youtube.svg")}" alt="" width="22" height="16"></a>'
           f'<a href="#" class="ft__soc" aria-label="TikTok"><img src="{img_h("soc-tiktok.svg")}" alt="" width="18" height="20"></a>'
           f'<a href="#" class="ft__soc" aria-label="Zalo"><img src="{img_h("soc-zalo.svg")}" alt="" width="20" height="19"></a>')
    return f'''
  <footer class="ft">
    <div class="ft__main">
      <div class="ft__row">
        <div class="ft__brand">
          <img class="ft__logo" src="{img_h("logo-white.svg")}" alt="SMCTech" width="220" height="51">
          <p class="ft__about">{t("SMCTech – thành viên CNCTech. Gia công kim loại tấm, khung máy và xử lý bề mặt cho ngành tự động hóa, bán dẫn, điện – điện tử.", "SMCTech – a member of CNCTech. Sheet metal fabrication, machine frames and surface finishing for the automation, semiconductor and electrical industries.")}</p>
          <ul class="ft__contact">
            <li>{ic("ic-location.svg")}<span>{t("Nhà xưởng số 3, KCN Bá Thiện – Khu 1, Bình Nguyên, Phú Thọ", "Factory No. 3, Ba Thien IP – Zone 1, Binh Nguyen, Phu Tho")}</span></li>
            <li>{ic("ic-call.svg")}<a href="{PHONE_HREF}">{PHONE}</a></li>
            <li>{ic("ic-mail.svg")}<a href="mailto:{FOOTER_EMAIL}">{FOOTER_EMAIL}</a></li>
            <li>{ic("ic-web.svg")}<a href="https://{FOOTER_WEB}" rel="noopener">{FOOTER_WEB}</a></li>
          </ul>
        </div>
        <span class="ft__vline" aria-hidden="true"></span>
        <div class="ft__map">
          <div class="ft__map-box">
            <iframe class="ft__map-frame" src="{MAPS_EMBED}" title="{t("Bản đồ vị trí SMC Tech", "SMC Tech location map")}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
            <span class="ft__map-blur" aria-hidden="true"></span>
            <div class="ft__map-bar">
              <a href="{MAPS_URL}" target="_blank" rel="noopener" class="hbtn hbtn--white-sm">{t("Bản đồ chỉ đường tới SMC", "Directions to SMC")}{ic_arrow("dark", "sm")}</a>
            </div>
          </div>
        </div>
      </div>
      <span class="ft__hline" aria-hidden="true"></span>
      <div class="ft__row">
        <div class="ft__social">
          <p class="ft__title">{t("Kết nối với chúng tôi qua mạng xã hội", "Connect with us on social media")}</p>
          <div class="ft__socs">{soc}</div>
        </div>
        <span class="ft__vline" aria-hidden="true"></span>
        <div class="ft__cols">
          <nav class="ft__col" aria-label="{t("Danh mục", "Quick links")}"><p class="ft__title">{t("Danh mục", "Quick links")}</p>{cat}</nav>
          <nav class="ft__col" aria-label="{t("Dịch vụ", "Services")}"><p class="ft__title">{t("Dịch vụ", "Services")}</p>{svc}</nav>
          <nav class="ft__col" aria-label="{t("Ngành dịch vụ", "Industries")}"><p class="ft__title">{t("Ngành dịch vụ", "Industries")}</p>{ind}</nav>
        </div>
      </div>
    </div>
    <div class="ft__bar">
      <p>{t("© 2026 Bản quyền thuộc về SMC Tech", "© 2026 SMC Tech. All rights reserved.")}</p>
      <p><a href="{u("privacy")}">{t("Chính sách bảo mật", "Privacy Policy")}</a> · <a href="{u("terms")}">{t("Điều khoản sử dụng", "Terms of Use")}</a></p>
    </div>
  </footer>'''


def fab():
    """Cụm nút nổi chạy theo màn hình (Figma 64:3027): gọi điện, email, lên đầu trang."""
    call = ('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M3.78 8.16c.95 2.92 3.4 6.24 6.5 8.46 1.6 1.15 3.4 2.04 5.06 2.38.83.17 1.64-.2 2.17-.86l.99-1.25c.4-.5.34-1.22-.13-1.65l-2.06-1.86a1.25 1.25 0 0 0-1.6-.07l-1.1.84c-1.62-.79-3.3-2.47-4.1-4.1l.85-1.1c.36-.47.33-1.14-.07-1.59L8.43 5.3a1.25 1.25 0 0 0-1.66-.13l-1.25.99c-.67.53-1.04 1.34-.87 2.17"/>'
            '<path d="M14.5 3.5a6.5 6.5 0 0 1 6 6M14 7a3 3 0 0 1 3 3"/></svg>')
    mail = ('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" aria-hidden="true">'
            '<path d="m2 6 6.91 3.92c2.55 1.44 3.63 1.44 6.18 0L22 6"/><path d="M2.02 13.48c.06 3.07.1 4.6 1.23 5.74 1.13 1.14 2.7 1.18 5.86 1.26 1.94.05 3.86.05 5.8 0 3.16-.08 4.73-.12 5.86-1.26 1.13-1.14 1.17-2.67 1.23-5.74.02-.98.02-1.96 0-2.96-.06-3.07-.1-4.6-1.23-5.74-1.13-1.14-2.7-1.18-5.86-1.26a115 115 0 0 0-5.8 0c-3.16.08-4.73.12-5.86 1.26C2.12 5.92 2.08 7.45 2.02 10.52c-.02 1-.02 1.98 0 2.96Z"/></svg>')
    up = ('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
          '<path d="M12 21V8M7 12l5-5 5 5M5 3h14"/></svg>')
    return (f'\n  <div class="fab" aria-label="{t("Liên hệ nhanh", "Quick contact")}">'
            f'<a class="fab__btn" href="{PHONE_HREF}" aria-label="{t("Gọi hotline", "Call hotline")}"><span class="fab__tip">(+84) 868 208 111</span>{call}</a>'
            f'<a class="fab__btn" href="mailto:{FOOTER_EMAIL}" aria-label="{t("Gửi email", "Send email")}"><span class="fab__tip">{FOOTER_EMAIL}</span>{mail}</a>'
            f'<span class="fab__line" aria-hidden="true"></span>'
            f'<button type="button" class="fab__btn fab__btn--top" data-totop aria-label="{t("Lên đầu trang", "Back to top")}">{up}</button>'
            '</div>')


# ---- CHẾ ĐỘ "CHỈ TRANG CHỦ" ----
#   True  = chỉ mở trang chủ (VI/EN) và trang cảm ơn sau khi gửi form; mọi link sang trang con bị khoá,
#           truy cập thẳng URL trang con sẽ tự chuyển về trang chủ.
#   False = mở lại toàn bộ site (đổi thành False rồi chạy lại build.py).
HOME_ONLY = True
OPEN_KEYS = {"home", "rfq-thanks", "services", "svc-sheet", "svc-frame", "svc-surface"}  # đã mở nhóm Dịch vụ


@__import__("functools").lru_cache(maxsize=None)
def asset_v(path):
    """Mã phiên bản theo nội dung file, để trình duyệt tải lại CSS/JS khi có thay đổi."""
    import hashlib, os
    full = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), path)
    return hashlib.md5(open(full, "rb").read()).hexdigest()[:8]


def layout(page):
    title = page["title"]
    locked = HOME_ONLY and CUR_KEY not in OPEN_KEYS
    gate_attr = f' data-home-only data-home="{u("home")}"' if HOME_ONLY else ""
    gate_head = (f'\n  <meta name="robots" content="noindex">\n  <meta http-equiv="refresh" content="0; url={u("home")}">'
                 f'\n  <script>location.replace("{u("home")}");</script>') if locked else ""
    full_title = title if CUR_KEY == "home" else f"{title} | SMCTech"
    vi_path, en_path = ROUTES[CUR_KEY]
    return f'''<!DOCTYPE html>
<html lang="{LANG}"{gate_attr}>
<head>
  <meta charset="UTF-8">{gate_head}
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{full_title}</title>
  <meta name="description" content="{esc(page["desc"])}">
  <link rel="alternate" hreflang="vi" href="{rel()}{vi_path}">
  <link rel="alternate" hreflang="en" href="{rel()}{en_path}">
  <link rel="icon" href="{img("logo-smc-orange.svg")}" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700&family=Roboto:wght@400;500&family=Manrope:wght@400;500;600;700&family=Nunito+Sans:opsz,wght@6..12,400;6..12,600;6..12,700;6..12,800&family=Unbounded:wght@800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{rel()}css/style.css?v={asset_v("css/style.css")}">
  <link rel="stylesheet" href="{rel()}css/home.css?v={asset_v("css/home.css")}">
</head>
<body class="{page.get("body_class", "")}">
{header(page.get("nav", ""))}

  <main>
{page["body"]}
  </main>
{footer()}
{fab()}

  <script src="{rel()}js/main.js?v={asset_v("js/main.js")}"></script>
</body>
</html>
'''


def json_script(id_, data):
    return f'<script type="application/json" id="{id_}">{json.dumps(data, ensure_ascii=False)}</script>'
