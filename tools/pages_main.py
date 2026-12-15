"""Trang chủ, Giới thiệu (1.x), Dịch vụ (2.x), Ngành dịch vụ (3.x)."""
import engine as E
from engine import (t, L, u, img, esc, btn, link_arrow, heading, section_head, section, page_hero,
                    subnav, cta_band, tags, badges, note, check_list, spec_table, feature_grid, steps,
                    faq, aside_cta, rfq_form_short, route, add_route, PHONE, PHONE_HREF, EMAIL, arrow)
from content_data import SERVICES, INDUSTRIES, EQUIPMENT, PROJECTS, ARTICLES, CATS, NEWS_CATS

SVC = {s["key"]: s for s in SERVICES}
IND = {i["key"]: i for i in INDUSTRIES}
PRJ = {p["key"]: p for p in PROJECTS}
ART = {a["key"]: a for a in ARTICLES}

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def fmt_date(iso):
    y, m, d = iso.split("-")
    return t(f"{d}/{m}/{y}", f"{MONTHS[int(m) - 1]} {int(d)}, {y}")


# ----------------------------------------------------------------- cards

def service_card(s):
    return f'''<article class="service-card">
  <a href="{u(s["key"])}" class="service-card__img"><img src="{img(s["img"])}" alt="{esc(L(s["alt"]))}" loading="lazy"></a>
  <div class="service-card__body">
    <span class="service-card__num">{s["num"]}</span>
    <h3 class="service-card__title"><a href="{u(s["key"])}">{s["name"]}</a></h3>
    <p class="service-card__sub">{L(s["sub"])}</p>
    <p class="service-card__desc">{L(s["desc"])}</p>
    {tags(L(s["tags"]))}
    {link_arrow(t("Xem chi tiết", "Learn more"), u(s["key"]))}
  </div>
</article>'''


def industry_tile(i):
    return f'''<a href="{u(i["key"])}" class="industry">
  <img src="{img(i["img"])}" alt="" loading="lazy">
  <div class="industry__body">
    <h3>{L(i["name"])}</h3>
    <p>{L(i["desc"])}</p>
    <span class="link-arrow link-arrow--light">{arrow(t("Tìm hiểu thêm", "Explore"))}</span>
  </div>
</a>'''


def project_card(p):
    return f'''<a href="{u(p["key"])}" class="article" data-cat="{p["cat"]}">
  <div class="article__img"><img src="{img(p["img"])}" alt="{esc(L(p["title"]))}" loading="lazy"></div>
  {badges([L(CATS[p["cat"]]), p["badge2"]])}
  <h3 class="article__title">{L(p["title"])}</h3>
  <p class="article__excerpt">{L(p["excerpt"])}</p>
  <span class="link-arrow">{arrow(t("Xem dự án", "View project"))}</span>
</a>'''


def article_card(a):
    return f'''<a href="{u(a["key"])}" class="article" data-cat="{a["cat"]}">
  <div class="article__img"><img src="{img(a["img"])}" alt="" loading="lazy"></div>
  <p class="article__meta"><span class="article__cat">{L(NEWS_CATS[a["cat"]])}</span><time datetime="{a["date"]}">·&nbsp; {fmt_date(a["date"])}</time></p>
  <h3 class="article__title">{L(a["title"])}</h3>
  <p class="article__excerpt">{L(a["excerpt"])}</p>
</a>'''


def equip_rows(keys, dark=True):
    rows = []
    for k in keys:
        name, model, qty, _ = EQUIPMENT[k]
        rows.append(f'<li><span class="equip__name">{L(name)}</span><span class="equip__model">{L(model)}</span>'
                    f'<span class="equip__qty">{qty}</span></li>')
    cls = "equip" if dark else "equip equip--light"
    return f'<ul class="{cls}">' + "".join(rows) + "</ul>"


def stats_band(dark=True):
    items = [("2018", t("Năm thành lập", "Founded")),
             ("100+", t("Kỹ sư &amp; công nhân", "Engineers &amp; technicians")),
             (t("1–3 ngày", "1–3 days"), t("Lead time gia công", "Production lead time")),
             (t("8.000 m²", "8,000 m²"), t("Diện tích nhà xưởng", "Factory floor area")),
             ("ISO 9001", t("Hệ thống QMS 2015", "Quality management 2015")),
             ("100%", t("Xử lý bề mặt nội bộ", "In-house finishing"))]
    inner = "".join(f'<div class="stat"><strong>{a}</strong><span>{b}</span></div>' for a, b in items)
    return f'<div class="container stats">{inner}</div>'


def process_steps():
    return steps([
        (t("Tiếp nhận &amp; DFM", "Drawing review &amp; DFM"), t("Review bản vẽ, tư vấn tối ưu thiết kế cho sản xuất.", "Drawing review and design-for-manufacturing advice.")),
        (t("Cắt &amp; đột", "Cutting &amp; punching"), t("Laser fiber Bystronic, đột CNC Amada VIPROS.", "Bystronic fiber laser, Amada VIPROS CNC punch.")),
        (t("Chấn &amp; ép PEM", "Bending &amp; PEM"), t("Máy chấn Amada HM1003, ép PEMserter.", "Amada HM1003 press brakes, PEMserter.")),
        (t("Hàn khung", "Frame welding"), t("Hàn TIG/MIG và robot hàn Yaskawa.", "TIG/MIG and Yaskawa robotic welding.")),
        (t("Xử lý bề mặt", "Surface treatment"), t("Sơn tĩnh điện, anode, chromate, in lụa.", "Powder coating, anodizing, chromate, silk screen.")),
        (t("QC &amp; đóng gói", "QC &amp; packing"), t("Kiểm tra theo ISO 9001:2015, giao hàng.", "Inspection to ISO 9001:2015, then delivery.")),
    ])


def logos_grid():
    names = ["ipg", "hyosung", "canon", "ges", "fab9", "ard1"]
    labels = ["IPG", "Hyosung", "Canon", "GES", "Fab9", "ARD1"]
    li = "".join(f'<li><img src="{img("logo-" + n + ".png")}" alt="{lb}" loading="lazy"></li>' for n, lb in zip(names, labels))
    return f'<ul class="logos">{li}</ul>' + note(t("Logo đối tác lấy từ smctech.vn – cần khách hàng xác nhận quyền sử dụng.",
                                                    "Partner logos sourced from smctech.vn – usage rights to be confirmed by the client."))


def sample_note():
    return note(t("Nội dung mẫu – thay bằng thông tin thực tế của khách hàng.",
                  "Sample content – to be replaced with the client's real information."))


def page(title, desc, nav, body):
    return dict(title=title, desc=desc, nav=nav, body=body)


# ================================================================== 00 HOME

@route("home", "vi/", "en/")
def home():
    from engine import img_h, ic_arrow, ic

    def gim(label, light=False):
        cls = "gim gim--light" if light else "gim"
        return f'<p class="{cls}"><span></span>{label}<span></span></p>'

    def head(eyebrow, title, lead=None, action="", tag="h2", light=False, center=False, split=False):
        lead_html = f'<p class="h2-head__lead">{lead}</p>' if lead else ""
        cls = "h2-head" + (" h2-head--center" if center else "") + (" h2-head--light" if light else "") + (" h2-head--split" if split else "")
        act = f'<div class="h2-head__action">{action}</div>' if action else ""
        if split:  # Figma mới: tiêu đề bên trái, đoạn dẫn + nút ở cột phải 575px
            return (f'<div class="{cls}"><div class="h2-head__text">{gim(eyebrow, light)}'
                    f'<{tag} class="h2-head__title">{title}</{tag}></div><div class="h2-head__aside">{lead_html}{act}</div></div>')
        return (f'<div class="{cls}"><div class="h2-head__text">{gim(eyebrow, light)}'
                f'<{tag} class="h2-head__title">{title}</{tag}>{lead_html}</div>{act}</div>')

    def more(label, href):
        return f'<a href="{href}" class="hbtn hbtn--line-gray">{label}{ic_arrow("gray", "sm")}</a>'

    def detail(href, label=None, kind="line-orange"):
        label = label or t("Xem chi tiết", "View details")
        color = "orange" if kind == "line-orange" else "white"
        return f'<a href="{href}" class="hbtn hbtn--{kind}">{label}{ic_arrow(color, "sm")}</a>'

    chev_r = f'<img src="{img_h("ic-chevron-right.svg")}" alt="" width="8" height="14">'
    next_btn = (f'<button type="button" class="h2-next h2-prev" data-carousel-prev aria-label="{t("Quay lại", "Previous")}">{chev_r}</button>'
                f'<button type="button" class="h2-next" data-carousel-next aria-label="{t("Xem tiếp", "Next")}">{chev_r}</button>')

    # ---- 1. Hero: slide đầu là video nền chạy lặp, các slide sau là ảnh; nút XEM VIDEO mở popup
    video = img_h("hero-video.mp4")
    slides = ["cap-2.jpg", "menu-bg-v2.jpg", "process-bg.jpg"]
    parts = [f'<div class="h2-hero__slide h2-hero__slide--video is-active">'
             f'<video class="h2-hero__bgvideo" src="{video}" poster="{img_h("hero-1.jpg")}" autoplay muted loop playsinline preload="auto" aria-hidden="true" tabindex="-1"></video></div>']
    for s_ in slides:
        parts.append(f'<div class="h2-hero__slide"><img src="{img_h(s_)}" alt="" loading="lazy"></div>')
    n = len(parts)
    dots = "".join(f'<button type="button" class="h2-dot{" is-active" if i == 0 else ""}" aria-label="Slide {i + 1}"></button>' for i in range(n))
    chev = f'<img src="{img_h("ic-chevron-right.svg")}" alt="" width="8" height="14">'
    hero = f'''<section class="h2-hero" data-slider aria-label="{t("Video và hình ảnh nhà máy SMC Tech", "SMC Tech factory video and images")}">
  <div class="h2-hero__slides">{"".join(parts)}</div>
  <div class="h2-hero__shade" aria-hidden="true"></div>
  <div class="h2-hero__content">
    <h1 class="h2-hero__title">SMC TECH<br>PRODUCT LEADING SOLUTION</h1>
    <button type="button" class="h2-hero__video" data-video-open="{video}" aria-haspopup="dialog">{t("XEM VIDEO", "WATCH VIDEO")}<img src="{img_h("ic-play.svg")}" alt="" width="20" height="20"></button>
  </div>
  <div class="h2-hero__dots">{dots}</div>
  <button type="button" class="h2-next h2-hero__prev" data-slide-prev aria-label="{t("Slide trước", "Previous slide")}">{chev}</button>
  <button type="button" class="h2-next h2-hero__next" data-slide-next aria-label="{t("Slide tiếp theo", "Next slide")}">{chev}</button>
</section>
<div class="vmodal" id="videoModal" role="dialog" aria-modal="true" aria-label="{t("Video giới thiệu SMC Tech", "SMC Tech introduction video")}" hidden>
  <div class="vmodal__backdrop" data-video-close></div>
  <div class="vmodal__box">
    <button type="button" class="vmodal__close" data-video-close aria-label="{t("Đóng video", "Close video")}"><img src="{img_h("ic-close.svg")}" alt="" width="16" height="16"></button>
    <video class="vmodal__video" controls playsinline preload="none"></video>
  </div>
</div>'''

    # ---- 2. About + stats
    stats = [("2018", t("Năm thành lập", "Founded")),
             ("100+", t("Kỹ sư &amp; Công nhân", "Engineers &amp; workers")),
             (t("8000m2", "8000m2"), t("Diện tích nhà xưởng", "Factory floor area")),
             ("ISO 9001", t("Hệ thống QMS 2015", "QMS 2015 system"))]
    stat_html = "".join(f'<div class="h2-stat"><strong>{a}</strong><span>{b}</span></div>' for a, b in stats)
    about = f'''<section class="h2-about" id="gioi-thieu">
  <div class="h2-about__main">
    <div class="h2-about__text">
      {gim(t("VỀ CHÚNG TÔI", "ABOUT US"))}
      <h2 class="h2-title">{t("SMC Tech – thành viên CNC Tech.", "SMC Tech – part of CNC Tech.")}</h2>
      <p class="h2-lead">{t("Đối tác một điểm đến cho nhà sản xuất thiết bị tự động hóa, bán dẫn và điện – điện tử: cắt laser, đột, chấn, hàn khung, xử lý bề mặt đến đóng gói, tất cả trong nhà máy 8.000 m² tại KCN Bá Thiện.", "A one-stop partner for automation, semiconductor and electrical equipment makers: laser cutting, punching, bending, frame welding, surface finishing and packing, all in one 8,000 m² factory at Ba Thien Industrial Park.")}</p>
      <div class="h2-actions">
        <a href="{u("rfq")}" class="hbtn hbtn--cta hbtn--lg">{t("Gửi bản vẽ nhận báo giá", "Send drawings for a quote")}{ic_arrow("white")}</a>
        <a href="{u("doc-request")}?doc=profile" class="hbtn hbtn--line-dark hbtn--lg">{t("Tải hồ sơ năng lực", "Download company profile")}<img src="{img_h("ic-download.svg")}" alt="" width="20" height="20"></a>
      </div>
    </div>
    <div class="h2-about__img"><img src="{img_h("about-company.jpg")}" alt="{t("Toà nhà văn phòng SMC Tech", "SMC Tech office building")}" loading="lazy"></div>
  </div>
  <div class="h2-stats">
    <div class="h2-stats__row">{stat_html}</div>
  </div>
</section>'''

    # ---- 3. Services
    svc_img = {"svc-sheet": "svc-sheet.jpg", "svc-frame": "svc-frame.jpg", "svc-surface": "svc-surface.jpg"}
    svc_desc = {
        "svc-sheet": t("Gia công kim loại tấm: Cắt laser fiber, đột CNC, chấn và ép PEM cho chi tiết tấm, vỏ máy, tủ điện.", "Fiber laser cutting, CNC punching, bending and PEM insertion for sheet parts, machine covers and electrical cabinets."),
        "svc-frame": t("Chế tạo khung máy: Khung máy, giá đỡ và kết cấu hàn cho thiết bị tự động hóa và bán dẫn.", "Machine frames, stands and welded structures for automation and semiconductor equipment."),
        "svc-surface": t("Xử lý bề mặt: hoàn thiện bề mặt nội bộ, chủ động tiến độ và đồng đều chất lượng.", "In-house surface finishing for reliable schedules and consistent quality."),
    }
    svc_cards = "".join(f'''<article class="h2-card">
      <a href="{u(s["key"])}" class="h2-card__img" tabindex="-1"><img src="{img_h(svc_img[s["key"]])}" alt="{esc(L(s["alt"]))}" loading="lazy"></a>
      <div class="h2-card__body">
        <p class="h2-card__num">[ {s["num"]} ]</p>
        <h3 class="h2-card__title"><a href="{u(s["key"])}">{s["name"]}</a></h3>
        <p class="h2-card__desc">{svc_desc[s["key"]]}</p>
        {detail(u(s["key"]))}
      </div>
    </article>''' for s in SERVICES)
    services = f'''<section class="h2-sec h2-sec--gray" id="dich-vu">
  {head(t("DỊCH VỤ", "SERVICES"), t("Gia công trọn gói, <br>từ tấm phôi đến thành phẩm.", "Turnkey fabrication,<br>from blank sheet to finished part."),
        t("Ba nhóm dịch vụ khép kín trong một nhà máy giúp rút ngắn thời gian, giảm chi phí vận chuyển và kiểm soát chất lượng xuyên suốt.", "Three service groups under one roof shorten lead times, cut transport costs and keep quality under control end to end."),
        more(t("Tất cả dịch vụ", "All services"), u("services")), split=True)}
  <div class="h2-grid3">{svc_cards}</div>
</section>'''

    # ---- 4. Process
    steps_data = [
        (t("Tiếp nhận &amp; DFM", "Intake &amp; DFM"), t("Review bản vẽ, tư vấn tối ưu thiết kế cho sản xuất.", "Drawing review and design-for-manufacturing advice.")),
        (t("Cắt &amp; đột", "Cutting &amp; punching"), t("Laser fiber Bystronic, đột CNC Amada VIPROS.", "Bystronic fiber laser, Amada VIPROS CNC punch.")),
        (t("Chấn &amp; Ép PEM", "Bending &amp; PEM"), t("Máy chấn Amada HM1003,<br>ép PEMserter.", "Amada HM1003 press brake,<br>PEMserter insertion.")),
        (t("Hàn khung", "Frame welding"), t("Hàn TIG/MIG và robot hàn Yaskawa.", "TIG/MIG welding and Yaskawa welding robots.")),
        (t("Xử lý bề mặt", "Surface finishing"), t("Sơn tĩnh điện, anode, chromate,<br>in lụa.", "Powder coating, anodizing,<br>chromate, silk-screen.")),
        (t("QC &amp; đóng gói", "QC &amp; packing"), t("Kiểm tra theo ISO 9001:2015,<br>giao hàng.", "Inspection to ISO 9001:2015,<br>then delivery.")),
    ]
    step_html = "".join(f'''<li class="h2-step">
      <div class="h2-step__top"><span class="h2-step__num">{i + 1:02d}</span>{'<span class="h2-step__line" aria-hidden="true"><img src="' + img_h("ic-step-arrow.svg") + '" alt=""></span>' if i < len(steps_data) - 1 else ''}</div>
      <h3 class="h2-step__title">{a}</h3>
      <p class="h2-step__text">{b}</p>
    </li>''' for i, (a, b) in enumerate(steps_data))
    process = f'''<section class="h2-process">
  <div class="h2-process__bg" aria-hidden="true"><img src="{img_h("process-bg.jpg")}" alt="" loading="lazy"></div>
  <div class="h2-process__shade" aria-hidden="true"></div>
  <div class="h2-process__inner">
    <div class="h2-process__head">
      <h2 class="h2-title">{t("Toàn bộ quy trình tại SMC Tech", "The whole process at SMC Tech")}</h2>
      <p class="h2-lead">{t("Từ bản vẽ đến thành phẩm đóng gói, mọi công đoạn do SMCTech kiểm soát, không phụ thuộc nhà thầu phụ.", "From drawing to packed part, every step is controlled by SMCTech, with no reliance on subcontractors.")}</p>
    </div>
    <ol class="h2-steps">{step_html}</ol>
  </div>
  <div class="h2-process__marquee" aria-hidden="true"><div class="h2-process__track">''' + ('<img src="' + img_h("process-marquee.svg") + '" alt="" width="4401" height="161">')*2 + '''</div></div>
</section>'''

    # ---- 5. Industries
    ind_img = {"ind-semi": "ind-semi.jpg", "ind-auto": "ind-auto.jpg", "ind-elec": "ind-elec.jpg"}
    ind_name = {"ind-semi": t("Thiết bị bán dẫn", "Semiconductor equipment"), "ind-auto": t("Tự động hoá", "Automation"),
                "ind-elec": t("Thiết bị điện - điện tử", "Electrical &amp; electronics")}
    ind_desc = {"ind-semi": t("Chi tiết tấm, khung và vỏ máy độ chính xác cao, bề mặt sạch.", "High-precision sheet parts, frames and covers with clean surfaces."),
                "ind-auto": t("Khung máy, giá đỡ, bảo vệ an toàn cho dây chuyền và robot.", "Machine frames, stands and safety guarding for lines and robots."),
                "ind-elec": t("Tủ điện, vỏ thiết bị, máng cáp, sơn tĩnh điện đồng màu.", "Electrical cabinets, enclosures and cable trays with uniform powder coating.")}
    ind_cards = "".join(f'''<a href="{u(i["key"])}" class="h2-ind h2-ind--{i["key"]}">
      <span class="h2-ind__img"><img src="{img_h(ind_img[i["key"]])}" alt="" loading="lazy"></span>
      <span class="h2-ind__shade" aria-hidden="true"></span>
      <span class="h2-ind__body">
        <span class="h2-ind__title">{ind_name[i["key"]]}</span>
        <span class="h2-ind__desc">{ind_desc[i["key"]]}</span>
        <span class="hbtn hbtn--glass h2-ind__btn">{t("Xem chi tiết", "View details")}{ic_arrow("white", "sm")}{ic_arrow("orange", "sm")}</span>
      </span>
    </a>''' for i in INDUSTRIES)
    industries = f'''<section class="h2-sec" id="nganh">
  {head(t("NGÀNH DỊCH VỤ", "INDUSTRIES"), t("Đối tác của nhà sản xuất thiết bị<br>công nghiệp", "Partner to industrial equipment makers"), None,
        more(t("Xem tất cả ngành", "View all industries"), u("industries")))}
  <div class="h2-grid3">{ind_cards}</div>
</section>'''

    # ---- 6. Capability (danh sách thiết bị + slider ảnh)
    eq_keys = ["laser", "punch", "brake", "pem", "robot", "welder", "surface"]
    cap_imgs = ["cap-1.jpg", "cap-2.jpg", "cap-3.jpg", "cap-4.jpg"]
    eq_items = []
    for n, k in enumerate(eq_keys):
        name, model, _, _ = EQUIPMENT[k]
        on = " is-active" if n == 0 else ""
        eq_items.append(f'<li><button type="button" class="h2-eq{on}" data-index="{n % len(cap_imgs)}">'
                        f'<span class="h2-eq__name">{L(name)}</span><span class="h2-eq__model">{L(model)}</span></button></li>')
    cap_slides = "".join(f'<div class="h2-cap__slide{" is-active" if i == 0 else ""}"><img src="{img_h(s)}" alt="" loading="lazy"></div>'
                         for i, s in enumerate(cap_imgs))
    cap_dots = "".join(f'<span class="h2-dot h2-dot--sm{" is-active" if i == 0 else ""}"></span>' for i in range(len(cap_imgs)))
    capability = f'''<section class="h2-cap" id="nang-luc" data-cap>
  <div class="h2-cap__text">
    {head(t("NĂNG LỰC THIẾT BỊ &amp; QC", "EQUIPMENT &amp; QC CAPABILITY"), t("Máy móc hiện đại, quy trình kiểm soát chặt chẽ", "Modern machines, tightly controlled processes"),
          t("Hệ thống thiết bị từ các hãng hàng đầu Nhật Bản, Thụy Sĩ và hệ thống quản lý chất lượng đạt ISO 9001:2015.", "Equipment from leading Japanese and Swiss makers, and a quality management system certified to ISO 9001:2015."), light=True)}
    <div class="h2-cap__listwrap">
      <ul class="h2-cap__list" data-cap-list>{"".join(eq_items)}<li class="h2-cap__more"><a href="{u("capability")}" class="hbtn hbtn--line-orange">{t("Xem tất cả", "View all")}{ic_arrow("orange", "sm")}</a></li></ul>
      <div class="h2-cap__fade" aria-hidden="true"></div>
      <div class="h2-cap__bar" aria-hidden="true"><span data-cap-thumb></span></div>
    </div>
  </div>
  <div class="h2-cap__media">
    {cap_slides}
    <div class="h2-cap__dots" aria-hidden="true">{cap_dots}</div>
  </div>
</section>'''

    # ---- 7. Projects (carousel)
    prj_img = {"prj-frame": img_h("prj-auto.jpg"), "prj-cabinet": img_h("prj-cabinet.jpg"), "prj-semi": img_h("prj-worker.jpg")}
    prj_cards = "".join(f'''<article class="h2-card h2-card--wide">
      <a href="{u(p["key"])}" class="h2-card__img" tabindex="-1"><img src="{prj_img.get(p["key"], img(p["img"]))}" alt="{esc(L(p["title"]))}" loading="lazy"></a>
      <div class="h2-card__body">
        <p class="h2-tags"><span class="h2-tag">{L(CATS[p["cat"]])}</span><span class="h2-tag">{p["badge2"]}</span></p>
        <h3 class="h2-card__title"><a href="{u(p["key"])}">{L(p["title"])}</a></h3>
        <p class="h2-card__desc">{t("Nội dung mẫu – thay bằng dự án thực tế của khách hàng", "Sample content – replace with real customer projects")}</p>
        {detail(u(p["key"]))}
      </div>
    </article>''' for p in PROJECTS)
    projects = f'''<section class="h2-sec h2-sec--gray h2-sec--carousel" id="du-an">
  {head(t("DỰ ÁN &amp; THƯ VIỆN", "PROJECTS &amp; GALLERY"), t("Những dự án tiêu biểu", "Featured projects"), None,
        more(t("Tất cả dự án", "All projects"), u("projects")))}
  <div class="h2-carousel is-start" data-carousel>
    <div class="h2-track">{prj_cards}</div>
    {next_btn}
  </div>
</section>'''

    # ---- 8. Clients: 2 hàng logo chạy ngược chiều (marquee)
    #   Logo đối tác thật lấy từ smctech.vn + logo demo (tên công ty hư cấu) trong assets/home/demo-logos
    real = {"ipg": "IPG Photonics", "hyosung": "Hyosung Heavy Industries", "canon": "Canon", "ges": "GES", "fab9": "Fab9", "ard1": "ARD1"}
    demo = {"mecora": "Mecora Metal Works", "truvolt": "Truvolt Electric", "halinex": "Halinex Semiconductor", "sonkai": "Sonkai Steel",
            "pivora": "Pivora Robotics", "kavex": "Kavex Automation", "lumetric": "Lumetric Precision", "norfab": "Norfab Industrial",
            "daren": "Daren Power Systems", "vinatek": "Vinatek Machinery"}

    def logo_li(k, hidden=False):
        src = img("logo-" + k + ".png") if k in real else img_h("demo-logos/" + k + ".svg")
        cls = "h2-logo h2-logo--png" if k in real else "h2-logo"
        alt = "" if hidden else (real.get(k) or demo.get(k))
        aria = ' aria-hidden="true"' if hidden else ""
        return f'<li class="{cls}"{aria}><img src="{src}" alt="{alt}" loading="lazy"></li>'

    def marquee(keys, reverse=False):
        items = "".join(logo_li(k) for k in keys) + "".join(logo_li(k, True) for k in keys)
        rev = " h2-marquee--rev" if reverse else ""
        return f'<div class="h2-marquee{rev}"><ul class="h2-marquee__track">{items}</ul></div>'

    row1 = ["ipg", "mecora", "hyosung", "truvolt", "canon", "halinex", "ges", "sonkai", "vinatek"]
    row2 = ["fab9", "pivora", "ard1", "kavex", "lumetric", "norfab", "daren", "mecora", "halinex"]
    clients = f'''<section class="h2-clients">
  {head(t("KHÁCH HÀNG &amp; ĐỐI TÁC", "CLIENTS &amp; PARTNERS"), t("Được tin chọn bởi các nhà sản xuất<br>trong &amp; ngoài nước", "Trusted by manufacturers<br>in Vietnam and abroad"), center=True)}
  <div class="h2-logos">{marquee(row1)}{marquee(row2, True)}</div>
</section>'''

    # ---- 9. News (carousel)
    news_img = [img_h("news-1.jpg"), img_h("news-2.jpg"), img_h("news-3.jpg"), img_h("news-4.jpg")]
    news_cards = "".join(f'''<article class="h2-card">
      <a href="{u(a["key"])}" class="h2-card__img" tabindex="-1"><img src="{news_img[n] if n < len(news_img) else img(a["img"])}" alt="" loading="lazy"></a>
      <div class="h2-card__body">
        <p class="h2-tags"><time class="h2-time" datetime="{a["date"]}">{fmt_date(a["date"])}</time><span class="h2-sq" aria-hidden="true"></span><span class="h2-tag">{L(NEWS_CATS[a["cat"]])}</span></p>
        <h3 class="h2-card__title h2-clamp"><a href="{u(a["key"])}">{L(a["title"])}</a></h3>
        <p class="h2-card__desc h2-clamp">{L(a["excerpt"])}</p>
        {detail(u(a["key"]))}
      </div>
    </article>''' for n, a in enumerate(ARTICLES))
    news = f'''<section class="h2-sec h2-sec--gray h2-sec--carousel" id="tin-tuc">
  {head(t("TIN TỨC &amp; DFM INSIGHTS", "NEWS &amp; DFM INSIGHTS"), t("Tin tức sự kiện<br>&amp; kiến thức thiết kế cho sản xuất", "News, events &amp;<br>design-for-manufacturing know-how"),
        t("Chia sẻ kinh nghiệm DFM giúp kỹ sư tối ưu chi phí và rút ngắn thời gian gia công.", "DFM tips that help engineers cut costs and shorten production time."),
        more(t("Xem tất cả bài viết", "View all articles"), u("news")), split=True)}
  <div class="h2-carousel is-start" data-carousel>
    <div class="h2-track">{news_cards}</div>
    {next_btn}
  </div>
</section>'''

    # ---- 10. RFQ
    import blocks as B
    rfq = B.rfq_section()

    body = '<div class="h2">' + hero + about + services + process + industries + capability + projects + clients + news + rfq + "</div>"
    p = page(t("SMCTech – Gia công kim loại tấm &amp; cơ khí chính xác", "SMCTech – Precision sheet metal &amp; machine frame manufacturing"),
             t("SMCTech – đối tác một điểm đến gia công kim loại tấm, khung máy và xử lý bề mặt cho ngành tự động hóa, bán dẫn, điện – điện tử. Nhà máy 8.000 m² tại KCN Bá Thiện.",
               "SMCTech – one-stop sheet metal fabrication, machine frames and surface treatment for automation, semiconductor and electrical equipment makers. 8,000 m² factory at Ba Thien Industrial Park."),
             "home", body)
    p["body_class"] = "is-home"
    return p


# ============================================================== 01 ABOUT

def about_subnav(active):
    return subnav([("about", t("Câu chuyện SMCTech", "Our story")),
                   ("ecosystem", t("Hệ sinh thái CNCTech", "CNCTech ecosystem")),
                   ("factory", t("Nhà máy KCN Bá Thiện", "Ba Thien factory")),
                   ("certs", t("Chứng chỉ &amp; chất lượng", "Certifications &amp; quality")),
                   ("clients", t("Khách hàng &amp; đối tác", "Clients &amp; partners")),
                   ("careers", t("Tuyển dụng", "Careers"))], active)


def ABOUT_():
    return (t("Giới thiệu", "About"), "about")


@route("about", "vi/gioi-thieu/", "en/about/")
def about():
    hero = page_hero(t("CÂU CHUYỆN SMCTECH", "OUR STORY"),
                     t("Đối tác gia công kim loại tấm tin cậy từ 2018", "A trusted sheet metal partner since 2018"),
                     t("SMCTech là thành viên của CNCTech, chuyên gia công kim loại tấm, chế tạo khung máy và xử lý bề mặt cho nhà sản xuất thiết bị công nghiệp.",
                       "SMCTech is a member of CNCTech, specialising in sheet metal fabrication, machine frames and surface treatment for industrial equipment makers."),
                     [(t("Giới thiệu", "About"), None)], "hero.jpg", alt=t("Nhà máy SMCTech", "SMCTech factory"))
    intro = f'''<section class="section"><div class="container split">
  <div class="split__text">{heading(t("VỀ CHÚNG TÔI", "WHO WE ARE"), t("Một nhà máy, toàn bộ quy trình", "One factory, every process"))}</div>
  <div class="split__media prose">
    <p>{t("Thành lập năm 2018, SMCTech bắt đầu từ một xưởng gia công kim loại tấm và nay vận hành nhà máy 8.000 m² tại KCN Bá Thiện, Phú Thọ với hơn 100 kỹ sư và công nhân.", "Founded in 2018, SMCTech started as a sheet metal workshop and now runs an 8,000 m² factory at Ba Thien Industrial Park, Phu Tho, with more than 100 engineers and technicians.")}</p>
    <p>{t("Chúng tôi đầu tư thiết bị từ Bystronic, Amada, Yaskawa và xây dựng dây chuyền xử lý bề mặt nội bộ để kiểm soát chất lượng và tiến độ từ tấm phôi đến thành phẩm đóng gói.", "We have invested in Bystronic, Amada and Yaskawa equipment and built in-house finishing lines to control quality and schedule from sheet blank to packed product.")}</p>
    <p>{t("Hệ thống quản lý chất lượng của SMCTech đạt ISO 9001:2015, phục vụ khách hàng trong ngành tự động hóa, bán dẫn và điện – điện tử.", "Our quality management system is certified to ISO 9001:2015, serving customers in automation, semiconductor and electrical equipment.")}</p>
  </div>
</div></section>'''
    stats = f'<section class="section section--dark section--tight">{stats_band()}</section>'
    values = section(
        heading(t("GIÁ TRỊ CỐT LÕI", "OUR VALUES"), t("Điều khách hàng nhận được ở SMCTech", "What customers get from SMCTech"))
        + feature_grid([
            ("01", t("Chính xác", "Precision"), t("Thiết bị hiện đại và quy trình QC nhiều lớp cho chi tiết đúng bản vẽ.", "Modern equipment and multi-stage QC deliver parts true to drawing.")),
            ("02", t("Đúng hạn", "On time"), t("Toàn bộ công đoạn trong một nhà máy, chủ động tiến độ giao hàng.", "Every process under one roof keeps delivery in our hands.")),
            ("03", t("Minh bạch chi phí", "Clear costs"), t("Báo giá rõ ràng, góp ý DFM để tối ưu chi phí ngay từ thiết kế.", "Clear quotes and DFM advice to cut cost from the design stage.")),
            ("04", t("Đồng hành kỹ thuật", "Engineering support"), t("Kỹ sư làm việc trực tiếp với đội thiết kế của khách hàng.", "Our engineers work directly with your design team.")),
        ], 4), "section--gray")
    timeline_items = [
        ("2018", t("Thành lập SMCTech, tập trung gia công kim loại tấm.", "SMCTech founded, focused on sheet metal fabrication.")),
        (t("Giai đoạn 2", "Phase 2"), t("Đầu tư máy cắt laser fiber, đột và chấn CNC.", "Invested in fiber laser, CNC punching and bending.")),
        (t("Giai đoạn 3", "Phase 3"), t("Xây dựng dây chuyền xử lý bề mặt nội bộ, đạt ISO 9001:2015.", "Built in-house finishing lines and achieved ISO 9001:2015.")),
        (t("Hiện nay", "Today"), t("Nhà máy 8.000 m² tại KCN Bá Thiện, mở rộng năng lực hàn khung máy.", "8,000 m² factory at Ba Thien IP, expanding frame welding capacity.")),
    ]
    tl = '<ol class="timeline">' + "".join(
        f'<li class="timeline__item"><span class="timeline__year">{y}</span><p>{txt}</p></li>' for y, txt in timeline_items) + "</ol>"
    timeline = section(heading(t("HÀNH TRÌNH", "MILESTONES"), t("Chặng đường phát triển", "How we grew")) + tl
                       + note(t("Mốc thời gian chi tiết cần khách hàng xác nhận.", "Detailed milestones to be confirmed by the client.")))
    body = hero + about_subnav("about") + intro + stats + values + timeline + cta_band()
    return page(t("Câu chuyện SMCTech", "Our story"),
                t("SMCTech – thành viên CNCTech, gia công kim loại tấm, khung máy và xử lý bề mặt từ 2018.",
                  "SMCTech – a member of CNCTech, fabricating sheet metal, machine frames and finishes since 2018."), "about", body)


@route("ecosystem", "vi/gioi-thieu/he-sinh-thai-cnctech/", "en/about/cnctech-ecosystem/")
def ecosystem():
    hero = page_hero(t("HỆ SINH THÁI CNCTECH", "CNCTECH ECOSYSTEM"),
                     t("Sức mạnh của một hệ sinh thái sản xuất", "The strength of a manufacturing ecosystem"),
                     t("SMCTech là thành viên của CNCTech Group. Kết nối trong hệ sinh thái giúp khách hàng tiếp cận thêm năng lực kỹ thuật và chuỗi cung ứng.",
                       "SMCTech is a member of CNCTech Group. Being part of the ecosystem gives customers access to more engineering capability and supply chain strength."),
                     [ABOUT_(), (t("Hệ sinh thái CNCTech", "CNCTech ecosystem"), None)])
    benefits = section(
        heading(t("LỢI ÍCH", "BENEFITS"), t("Khách hàng được gì từ hệ sinh thái?", "What does the ecosystem mean for you?"))
        + feature_grid([
            (t("Một đầu mối", "One point of contact"), t("Làm việc với một đầu mối cho nhiều công đoạn gia công.", "Work with one contact across multiple manufacturing processes.")),
            (t("Năng lực bổ trợ", "Complementary capability"), t("Kết hợp kim loại tấm với các năng lực khác trong nhóm.", "Combine sheet metal with other capabilities in the group.")),
            (t("Chuỗi cung ứng ổn định", "Stable supply chain"), t("Chia sẻ nguồn vật liệu và nhà cung cấp tin cậy.", "Shared material sources and trusted suppliers.")),
        ]))
    members = section(
        heading(t("THÀNH VIÊN", "MEMBERS"), t("Các đơn vị trong CNCTech Group", "Companies in CNCTech Group"))
        + f'''<div class="member-grid">
  <div class="member member--main"><img src="{img("logo-smc-orange.svg")}" alt="SMCTech"><h3>SMCTech</h3>
  <p>{t("Gia công kim loại tấm, khung máy và xử lý bề mặt.", "Sheet metal fabrication, machine frames and surface treatment.")}</p></div>
  <div class="member member--placeholder"><h3>{t("Đơn vị thành viên", "Member company")}</h3><p>{t("Đang cập nhật", "Coming soon")}</p></div>
  <div class="member member--placeholder"><h3>{t("Đơn vị thành viên", "Member company")}</h3><p>{t("Đang cập nhật", "Coming soon")}</p></div>
</div>'''
        + note(t("Cần khách hàng cung cấp thông tin các đơn vị thành viên CNCTech.", "Details of CNCTech member companies to be provided by the client.")),
        "section--gray")
    body = hero + about_subnav("ecosystem") + benefits + members + cta_band()
    return page(t("Hệ sinh thái CNCTech", "CNCTech ecosystem"),
                t("SMCTech là thành viên CNCTech Group, mang đến năng lực gia công và chuỗi cung ứng mở rộng.",
                  "SMCTech is a member of CNCTech Group, offering extended manufacturing capability and supply chain."), "about", body)


@route("factory", "vi/gioi-thieu/nha-may-kcn-ba-thien/", "en/about/ba-thien-factory/")
def factory():
    hero = page_hero(t("NHÀ MÁY", "OUR FACTORY"), t("Nhà máy 8.000 m² tại KCN Bá Thiện", "An 8,000 m² factory at Ba Thien IP"),
                     t("Toàn bộ quy trình từ cắt phôi, chấn, hàn, xử lý bề mặt đến QC và đóng gói diễn ra trong cùng một nhà máy.",
                       "Every step from cutting, bending and welding to finishing, QC and packing happens in one factory."),
                     [ABOUT_(), (t("Nhà máy KCN Bá Thiện", "Ba Thien factory"), None)], "capability-laser.jpg",
                     alt=t("Khu cắt laser tại nhà máy", "Laser cutting area"))
    zones = [
        ("capability-laser.jpg", t("Khu cắt &amp; đột", "Cutting &amp; punching"), t("Laser fiber Bystronic, đột CNC Amada.", "Bystronic fiber laser, Amada CNC punch.")),
        ("capability-press.jpg", t("Khu chấn &amp; ép PEM", "Bending &amp; PEM"), t("3 máy chấn Amada HM1003, 2 máy ép PEM.", "3 Amada HM1003 brakes, 2 PEM presses.")),
        ("capability-robot.jpg", t("Khu hàn khung", "Frame welding"), t("Robot hàn Yaskawa và 12 máy hàn TIG/MIG.", "Yaskawa robot and 12 TIG/MIG welders.")),
        ("service-surface.jpg", t("Xử lý bề mặt", "Surface treatment"), t("3 dây chuyền sơn tĩnh điện, anode, tiền xử lý.", "3 lines: powder coating, anodizing, pre-treatment.")),
        ("project-semiconductor.jpg", t("Khu QC", "QC area"), t("Kiểm tra theo ISO 9001:2015.", "Inspection to ISO 9001:2015.")),
        ("project-cabinet.jpg", t("Kho &amp; đóng gói", "Storage &amp; packing"), t("Đóng gói theo yêu cầu, giao hàng tận nơi.", "Packing to spec and delivery to your door.")),
    ]
    cards = "".join(f'<figure class="zone"><img src="{img(i)}" alt="" loading="lazy"><figcaption><h3>{a}</h3><p>{b}</p></figcaption></figure>'
                    for i, a, b in zones)
    zones_sec = section(heading(t("KHU VỰC SẢN XUẤT", "PRODUCTION AREAS"), t("Sáu khu vực, một dòng chảy", "Six areas, one flow"))
                        + f'<div class="grid-3">{cards}</div>')
    stats = f'<section class="section section--dark section--tight">{stats_band()}</section>'
    location = f'''<section class="section section--gray"><div class="container split split--center">
  <div class="split__text">
    {heading(t("VỊ TRÍ", "LOCATION"), t("Kết nối thuận tiện tới Hà Nội và các KCN phía Bắc", "Easy access to Hanoi and northern industrial parks"))}
    {spec_table([(t("Địa chỉ", "Address"), t("Nhà xưởng số 3, KCN Bá Thiện – Khu 1, Bình Nguyên, Phú Thọ", "Factory No.3, Ba Thien IP – Section 1, Binh Nguyen, Phu Tho, Viet Nam")),
                 (t("Diện tích", "Floor area"), t("8.000 m²", "8,000 m²")), ("Hotline", f'<a href="{PHONE_HREF}">{PHONE}</a>'),
                 ("Email", f'<a href="mailto:{EMAIL}">{EMAIL}</a>')])}
    {btn(t("Đặt lịch thăm nhà máy", "Book a factory visit"), u("contact"))}
  </div>
  <div class="split__media map"><iframe title="{t("Bản đồ KCN Bá Thiện", "Map of Ba Thien IP")}" src="https://www.google.com/maps?q=KCN+B%C3%A1+Thi%E1%BB%87n+B%C3%ACnh+Xuy%C3%AAn&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>'''
    body = hero + about_subnav("factory") + zones_sec + stats + location + cta_band()
    return page(t("Nhà máy KCN Bá Thiện", "Ba Thien factory"),
                t("Nhà máy SMCTech 8.000 m² tại KCN Bá Thiện, Phú Thọ: cắt, chấn, hàn, xử lý bề mặt, QC trong một nhà máy.",
                  "SMCTech's 8,000 m² factory at Ba Thien IP, Phu Tho: cutting, bending, welding, finishing and QC under one roof."), "about", body)


@route("certs", "vi/gioi-thieu/chung-chi-chat-luong/", "en/about/certifications/")
def certs():
    hero = page_hero(t("CHỨNG CHỈ &amp; CHẤT LƯỢNG", "CERTIFICATIONS &amp; QUALITY"),
                     t("Chất lượng được kiểm soát ở mọi công đoạn", "Quality controlled at every step"),
                     t("Hệ thống quản lý chất lượng của SMCTech đạt ISO 9001:2015.", "SMCTech's quality management system is certified to ISO 9001:2015."),
                     [ABOUT_(), (t("Chứng chỉ &amp; chất lượng", "Certifications &amp; quality"), None)])
    cert = f'''<section class="section"><div class="container split split--center">
  <div class="split__text">
    {heading(t("CHỨNG CHỈ", "CERTIFICATE"), "ISO 9001:2015", t("Tiêu chuẩn quốc tế về hệ thống quản lý chất lượng, áp dụng cho toàn bộ quy trình gia công kim loại tấm, khung máy và xử lý bề mặt tại SMCTech.", "The international standard for quality management, applied to all sheet metal, frame and finishing processes at SMCTech."))}
    {btn(t("Nhận bản sao chứng chỉ", "Request a copy"), u("doc-request") + "?doc=iso", "outline-light")}
  </div>
  <div class="split__media"><div class="cert-card"><span class="cert-card__badge">ISO</span><strong>9001:2015</strong><span>{t("Hệ thống quản lý chất lượng", "Quality management system")}</span></div></div>
</div></section>'''
    qc = section(heading(t("QUY TRÌNH QC", "QC PROCESS"), t("Bốn lớp kiểm tra", "Four inspection stages"))
                 + steps([("IQC", t("Kiểm tra vật liệu đầu vào và chứng chỉ vật liệu.", "Incoming material and mill certificate checks.")),
                          ("IPQC", t("Kiểm tra trong quá trình cắt, chấn, hàn.", "In-process checks during cutting, bending, welding.")),
                          ("FQC", t("Kiểm tra kích thước và bề mặt thành phẩm.", "Final dimensional and surface inspection.")),
                          ("OQC", t("Kiểm tra trước khi đóng gói và giao hàng.", "Outgoing checks before packing and delivery."))])
                 + f'<p class="section__more">{link_arrow(t("Xem thiết bị đo kiểm &amp; QC", "See inspection equipment &amp; QC"), u("cap-qc"))}</p>',
                 "section--gray")
    body = hero + about_subnav("certs") + cert + qc + note_section() + cta_band()
    return page(t("Chứng chỉ &amp; chất lượng", "Certifications &amp; quality"),
                t("SMCTech đạt ISO 9001:2015 với quy trình QC bốn lớp IQC, IPQC, FQC, OQC.",
                  "SMCTech is ISO 9001:2015 certified, with four-stage QC: IQC, IPQC, FQC, OQC."), "about", body)


def note_section():
    return f'<div class="container">{note(t("Bản scan chứng chỉ và các chứng nhận khác (nếu có) cần khách hàng cung cấp.", "Certificate scans and any other certifications to be provided by the client."))}</div>'


@route("clients", "vi/gioi-thieu/khach-hang-doi-tac/", "en/about/clients-partners/")
def clients():
    hero = page_hero(t("KHÁCH HÀNG &amp; ĐỐI TÁC", "CLIENTS &amp; PARTNERS"),
                     t("Được tin chọn bởi các nhà sản xuất trong và ngoài nước", "Trusted by manufacturers in Vietnam and abroad"),
                     t("SMCTech đồng hành cùng nhà sản xuất thiết bị tự động hóa, bán dẫn và điện – điện tử.",
                       "SMCTech works alongside automation, semiconductor and electrical equipment makers."),
                     [ABOUT_(), (t("Khách hàng &amp; đối tác", "Clients &amp; partners"), None)])
    logos = section(logos_grid(), "section--partners")
    models = section(heading(t("HÌNH THỨC HỢP TÁC", "HOW WE WORK"), t("Linh hoạt theo nhu cầu của bạn", "Flexible to your needs"))
                     + feature_grid([
                         ("01", t("Gia công theo bản vẽ", "Build to print"), t("Sản xuất chính xác theo bản vẽ và tiêu chuẩn của khách hàng.", "Manufactured exactly to your drawings and standards.")),
                         ("02", t("Mẫu thử đến hàng loạt", "Prototype to volume"), t("Hỗ trợ từ mẫu thử, chạy thử đến đơn hàng lặp lại.", "From prototypes and pilot runs to repeat orders.")),
                         ("03", t("Đối tác OEM dài hạn", "Long-term OEM partner"), t("Kế hoạch sản xuất ổn định, lưu kho theo nhu cầu.", "Stable production planning and stock held to demand.")),
                     ]), "section--gray")
    inds = section(section_head(t("NGÀNH DỊCH VỤ", "INDUSTRIES"), t("Lĩnh vực khách hàng của chúng tôi", "Where our customers work"), None,
                                btn(t("Xem tất cả ngành", "All industries"), u("industries"), "outline-light"))
                   + '<div class="grid-3">' + "".join(industry_tile(i) for i in INDUSTRIES) + "</div>")
    body = hero + about_subnav("clients") + logos + models + inds + cta_band()
    return page(t("Khách hàng &amp; đối tác", "Clients &amp; partners"),
                t("Khách hàng và đối tác của SMCTech trong ngành tự động hóa, bán dẫn, điện – điện tử.",
                  "SMCTech's clients and partners in automation, semiconductor and electrical equipment."), "about", body)


@route("careers", "vi/gioi-thieu/tuyen-dung/", "en/about/careers/")
def careers():
    hero = page_hero(t("TUYỂN DỤNG", "CAREERS"), t("Cùng SMCTech chế tạo những sản phẩm chính xác", "Build precision products with SMCTech"),
                     t("Môi trường sản xuất hiện đại, thiết bị Nhật Bản – Thụy Sĩ và cơ hội phát triển tay nghề.",
                       "A modern factory, Japanese and Swiss equipment and room to grow your skills."),
                     [ABOUT_(), (t("Tuyển dụng", "Careers"), None)], "capability-press.jpg", alt=t("Kỹ thuật viên tại SMCTech", "Technician at SMCTech"))
    why = section(heading(t("VÌ SAO CHỌN SMCTECH", "WHY SMCTECH"), t("Làm việc tại SMCTech", "Working at SMCTech"))
                  + feature_grid([
                      (t("Thiết bị hiện đại", "Modern equipment"), t("Vận hành máy Bystronic, Amada, Yaskawa.", "Work with Bystronic, Amada and Yaskawa machines.")),
                      (t("Đào tạo tay nghề", "Skills training"), t("Đào tạo tại chỗ, kèm cặp bởi kỹ sư giàu kinh nghiệm.", "On-the-job training and mentoring by experienced engineers.")),
                      (t("Phát triển lâu dài", "Long-term growth"), t("Lộ trình thăng tiến rõ ràng theo năng lực.", "Clear career progression based on skills.")),
                  ]), "section--gray")
    jobs = [
        (t("Kỹ sư thiết kế / DFM", "Design / DFM engineer"), t("Kỹ thuật", "Engineering"), t("Toàn thời gian", "Full time")),
        (t("Kỹ thuật viên vận hành máy chấn CNC", "CNC press brake operator"), t("Sản xuất", "Production"), t("Toàn thời gian", "Full time")),
        (t("Thợ hàn TIG / MIG", "TIG / MIG welder"), t("Sản xuất", "Production"), t("Toàn thời gian", "Full time")),
        (t("Nhân viên QC", "QC inspector"), t("Chất lượng", "Quality"), t("Toàn thời gian", "Full time")),
    ]
    subject = t("Ung tuyen", "Application")
    rows = "".join(
        f'<li class="job"><div><h3>{a}</h3><p>{b} · {c} · {t("KCN Bá Thiện, Phú Thọ", "Ba Thien IP, Phu Tho")}</p></div>'
        f'<a class="btn btn--outline-light" href="mailto:{EMAIL}?subject={subject}">{t("Ứng tuyển", "Apply")}</a></li>'
        for a, b, c in jobs)
    jobs_sec = section(heading(t("VỊ TRÍ ĐANG TUYỂN", "OPEN POSITIONS"), t("Cơ hội nghề nghiệp", "Current openings"))
                       + f'<ul class="jobs">{rows}</ul>'
                       + note(t("Danh sách vị trí là nội dung mẫu – cần khách hàng cập nhật.", "Positions are sample content – to be updated by the client.")))
    body = hero + about_subnav("careers") + why + jobs_sec
    return page(t("Tuyển dụng", "Careers"),
                t("Cơ hội việc làm tại SMCTech – nhà máy gia công kim loại tấm tại KCN Bá Thiện, Phú Thọ.",
                  "Careers at SMCTech – a sheet metal factory at Ba Thien IP, Phu Tho."), "about", body)


# ============================================================ 02 SERVICES

# Ảnh + vị trí cắt theo Figma (DICH VU 136:5532 / chi tiết 136:5338)
SVCP_IMG = {"svc-sheet": ("svcp-sheet.jpg", "50% 10%", "50% 62%"),
            "svc-frame": ("svcp-frame.jpg", "50% 50%", "50% 7%"),
            "svc-surface": ("svcp-surface.jpg", "50% 50%", "50% 60%")}


def svc_line(s):
    """Dòng mô tả ngắn: VI = 'Nhóm dịch vụ: mô tả'; EN chỉ mô tả (tên dịch vụ đã là tiếng Anh)."""
    return t(f'{L(s["sub"])}: {L(s["desc"])}', L(s["desc"]))


def svp_crumbs(items):
    """Thanh breadcrumb trắng 42px dưới header (Figma MENU_maps)."""
    parts = [f'<a href="{u("home")}">{t("Trang chủ", "Home")}</a>']
    for label, key in items:
        parts.append(f'<a href="{u(key)}">{label}</a>' if key else f'<span aria-current="page">{label}</span>')
    return ('<nav class="svp-crumbs" aria-label="Breadcrumb">'
            + '<span class="svp-crumbs__sep" aria-hidden="true"></span>'.join(parts) + '</nav>')


def svp_card(s, rev=False, tag="h2"):
    """Thẻ dịch vụ ngang 480px: ảnh 864 + nội dung (Figma Service cards)."""
    import blocks as B
    from engine import img_h
    im, pos, _ = SVCP_IMG[s["key"]]
    return f'''<article class="svp-card{" svp-card--rev" if rev else ""}">
  <a href="{u(s["key"])}" class="svp-card__img" tabindex="-1" aria-hidden="true"><img src="{img_h(im)}" alt="" loading="lazy" style="object-position:{pos}"></a>
  <div class="svp-card__body">
    <div class="svp-card__text">
      <p class="svp-card__num">[ {s["num"]} ]</p>
      <{tag} class="svp-card__title"><a href="{u(s["key"])}">{s["name"]}</a></{tag}>
      <p class="svp-card__desc">{svc_line(s)}</p>
    </div>
    {B.detail(u(s["key"]))}
  </div>
</article>'''


@route("services", "vi/dich-vu/", "en/services/")
def services():
    import blocks as B
    from engine import img_h
    hero = f'''<section class="svp-hero">
  <div class="svp-hero__bg" aria-hidden="true"><img src="{img_h("svcp-hero.jpg")}" alt=""></div>
  <div class="svp-hero__shade" aria-hidden="true"></div>
  <div class="svp-hero__content">
    {B.gim(t("DỊCH VỤ", "SERVICES"), True)}
    <h1 class="svp-hero__title">{t("Gia công trọn gói, <br>từ tấm phôi đến thành phẩm.", "End-to-end manufacturing, <br>from sheet blank to finished part.")}</h1>
    <p class="svp-hero__lead">{t("Ba nhóm dịch vụ khép kín trong một nhà máy giúp rút ngắn thời gian, giảm chi phí vận chuyển và kiểm soát chất lượng xuyên suốt.",
                                 "Three integrated service lines in one factory shorten lead times, cut logistics costs and keep quality under control at every step.")}</p>
    <div class="h2-actions">{B.cta_btn()}</div>
  </div>
</section>'''
    cards = "".join(svp_card(x, rev=bool(i % 2)) for i, x in enumerate(SERVICES))
    body = (svp_crumbs([(t("Dịch vụ", "Services"), None)]) + '<div class="h2 svp">' + hero
            + f'<section class="svp-list" id="ds-dich-vu"><h2 class="sr-only">{t("Các dịch vụ", "Our services")}</h2>{cards}</section></div>')
    return page(t("Dịch vụ", "Services"),
                t("Dịch vụ của SMCTech: gia công kim loại tấm, chế tạo khung máy và xử lý bề mặt trong một nhà máy.",
                  "SMCTech services: sheet metal fabrication, machine frame manufacturing and surface treatment under one roof."), "services", body)


# Chi tiết dịch vụ v3 (Figma 148:10731): banner · tiêu đề · Dịch vụ chính · Năng lực máy · Sản phẩm (slider + popup) · Dịch vụ khác · RFQ
# cards: (tiêu đề, ảnh) · caps: (tiêu đề, dòng 1, dòng 2) – 3 trái + 3 phải · gallery: các trang 5 ảnh (ảnh đầu = ảnh lớn)
SVD = {
    "svc-sheet": dict(
        banner=("svcp-sheet.jpg", "50% 65%"),
        cards=[(("Máy cắt laser fiber", "Fiber laser cutting machine"), ("svd-m-laser.jpg", "contain")),
               (("Máy chấn CNC", "Press brake machine"), ("svd-m-brake.jpg", "contain")),
               (("Máy đột CNC", "Turret punch press machine"), "svd-m-punch.jpg"),
               (("Máy hàn laser fiber", "Fiber laser welding machine"), "svd-m-welding.jpg"),
               (("Sơn tĩnh điện, sơn ướt", "Powder coating, Spray painting"), "svd-m-painting.jpg"),
               (("Anode, Alodine", "Anodizing, Alodine coating"), "svd-m-anodizing.jpg")],
        caps=[(("Cắt laser fiber · Bystronic DNE-1530", "Fiber laser · Bystronic DNE-1530"),
               ("Khổ bàn: 1.500 × 3.000 mm", "Bed size: 1,500 × 3,000 mm"), ("Thép, inox, nhôm", "Steel, stainless, aluminium")),
              (("Đột CNC · Amada VIPROS 255", "CNC punching · Amada VIPROS 255"),
               ("Đột lỗ, tạo hình, louver", "Punching, forming, louvres"), ("Độ lặp lại cao cho hàng loạt", "High repeatability for volume runs")),
              (("Chấn CNC · Amada HM1003", "CNC bending · Amada HM1003"),
               ("Số lượng: 03 máy", "Quantity: 3 units"), ("Chi tiết nhiều đường chấn", "Multi-bend parts")),
              (("Ép PEM · PEMserter Series 4", "PEM insertion · PEMserter Series 4"),
               ("Số lượng: 02 máy", "Quantity: 2 units"), ("Đai ốc, vít cấy, trụ đỡ", "Nuts, studs, standoffs")),
              (("Vật liệu", "Materials"),
               ("Thép SPCC / SECC, thép mạ kẽm", "SPCC / SECC steel, galvanized steel"), ("Inox SUS304 / SUS316, nhôm AL5052 / AL6061", "SUS304 / SUS316 stainless, AL5052 / AL6061")),
              (("Lead time gia công", "Production lead time"),
               ("1–3 ngày (tùy độ phức tạp)", "1–3 days (depending on complexity)"), ("File: STEP, IGES, DWG, DXF, PDF", "Files: STEP, IGES, DWG, DXF, PDF"))],
        gallery=[[("svd-laser-tube.jpg", "56% 70%"), "svd-perforating.jpg", "svd-drilling.jpg", "svd-operator.jpg", "svd-laser-cut.jpg"],
                 ["svd-prd-1.jpg", "svd-prd-2.jpg", "svd-prd-3.jpg", "svd-prd-4.jpg", "svd-prd-5.jpg"],
                 ["svc-sheet.jpg", "cap-1.jpg", "cap-3.jpg", "prj-cabinet.jpg", "cap-4.jpg"]]),
    "svc-frame": dict(
        banner=("svcp-frame.jpg", "50% 7%"),
        cards=[(("Khung máy &amp; chi tiết nhôm", "Aluminum machine frames and parts"), ("svd-f-alu.jpg", "contain")),
               (("Khung inox / thép hợp kim", "Stainless steel / alloy steel frames"), "svd-f-steel.jpg"),
               (("Phun cát, đánh bóng, xước hairline", "Sandblasting, polishing, hairline finishing"), "svd-f-finish.jpg"),
               (("Anode, Alodine", "Anodizing, Alodine coating"), "svd-f-anodizing.jpg"),
               (("Sơn tĩnh điện, sơn ướt", "Powder coating, spray painting"), "svd-m-painting.jpg"),
               (("Máy hàn laser, MIG", "Laser, MIG welding machines"), "svd-f-welding.jpg")],
        caps=[(("Robot hàn MIG · Yaskawa Motoman", "MIG robot · Yaskawa Motoman"),
               ("Số lượng: 01 robot", "Quantity: 1 robot"), ("Mối hàn đồng đều cho đơn lặp lại", "Consistent welds on repeat orders")),
              (("Máy hàn TIG / MIG · JASIC", "TIG / MIG welders · JASIC"),
               ("Số lượng: 12 máy", "Quantity: 12 units"), ("Thép, inox, nhôm", "Steel, stainless, aluminium")),
              (("Cắt laser fiber · Bystronic DNE-1530", "Fiber laser · Bystronic DNE-1530"),
               ("Khổ bàn: 1.500 × 3.000 mm", "Bed size: 1,500 × 3,000 mm"), ("Cắt phôi khung, tấm che", "Frame blanks and covers")),
              (("Chấn CNC · Amada HM1003", "CNC bending · Amada HM1003"),
               ("Số lượng: 03 máy", "Quantity: 3 units"), ("Tấm che, giá đỡ, bát liên kết", "Covers, brackets, gussets")),
              (("Vật liệu", "Materials"),
               ("Thép hộp, thép hình, thép tấm", "Steel tube, structural steel, plate"), ("Inox, nhôm định hình", "Stainless, aluminium profile")),
              (("Hoàn thiện", "Finishing"),
               ("Sơn tĩnh điện, sơn ướt", "Powder coating, liquid painting"), ("Kích thước khung: theo bản vẽ", "Frame size: to drawing"))],
        gallery=[["svc-frame.jpg", "cap-2.jpg", "prj-auto.jpg", "cap-4.jpg", "svcp-frame.jpg"],
                 ["svd-laser-cut.jpg", "cap-1.jpg", "svd-drilling.jpg", "cap-3.jpg", "svd-operator.jpg"]]),
    "svc-surface": dict(
        banner=("svcp-surface.jpg", "50% 60%"),
        cards=[(("Sơn tĩnh điện", "Powder coating"), "svc-surface.jpg"),
               (("Sơn ướt", "Spray painting"), "prj-cabinet.jpg"),
               (("Anode, anode cứng", "Anodizing, hard anodizing"), "svd-prd-2.jpg"),
               (("Alodine, chromate", "Alodine, chromate coating"), "svd-prd-4.jpg"),
               (("In lụa", "Silk screen printing"), "svd-prd-5.jpg"),
               (("Tiền xử lý bề mặt", "Surface pre-treatment"), "cap-3.jpg")],
        caps=[(("Dây chuyền sơn tĩnh điện", "Powder coating line"),
               ("Thép: 3.500 × 1.500 × 1.500 mm", "Steel: 3,500 × 1,500 × 1,500 mm"), ("Nhôm: 2.500 × 1.000 × 1.500 mm", "Aluminium: 2,500 × 1,000 × 1,500 mm")),
              (("Anode, 5 – 22 µm", "Anodizing, 5 to 22 µm"),
               ("Anode cứng: 25 – 40 µm", "Hard anodizing: 25 to 40 µm"), ("Kích thước: 3.000 × 1.000 × 1.200 mm", "Size: 3,000 × 1,000 × 1,200 mm")),
              (("Alodine, dưới 5 µm", "Alodine coating, under 5 µm"),
               ("CT3796, CT3700, Alodine vàng", "CT3796, CT3700, Yellow alodine"), ("Kích thước: 3.000 × 1.000 × 1.200 mm", "Size: 3,000 × 1,000 × 1,200 mm")),
              (("Sơn ướt", "Spray painting"),
               ("Sơn lót + sơn phủ theo mã RAL", "Primer + top coat to RAL code"), ("Chi tiết lớn, khung máy", "Large parts, machine frames")),
              (("Chromate", "Chromate coating"),
               ("Chống ăn mòn cho thép mạ, nhôm", "Corrosion protection for plated steel, aluminium"), ("Kích thước: 1.500 × 800 × 1.000 mm", "Size: 1,500 × 800 × 1,000 mm")),
              (("In lụa", "Silk screen printing"),
               ("Logo, ký hiệu trên mặt tủ, tấm panel", "Logos and markings on panels"), ("Đồng màu theo mẫu duyệt", "Colour-matched to approved sample"))],
        gallery=[["svc-surface.jpg", "prj-cabinet.jpg", "svd-prd-5.jpg", "svd-prd-2.jpg", "svd-prd-4.jpg"],
                 ["svd-prd-1.jpg", "svd-prd-3.jpg", "cap-3.jpg", "svd-perforating.jpg", "svc-sheet.jpg"]]),
}


def svd_gallery(pages, name):
    """Slider ảnh sản phẩm: mỗi trang 1 ảnh lớn + lưới 2×2; bấm ảnh mở popup (js: data-gal / data-lb)."""
    from engine import img_h
    zoom = f'<span class="svd-gal__zoom">{t("Xem ảnh lớn", "View larger")}<img src="{img_h("ic-zoom.svg")}" alt="" width="24" height="24"></span>'
    n, html_pages = 0, []
    for pi, imgs in enumerate(pages):
        items = []
        for k, im in enumerate(imgs):
            im, pos = im if isinstance(im, tuple) else (im, "50% 50%")
            n += 1
            alt = esc(f'{name} – {t("ảnh", "image")} {n}')
            items.append(f'<button type="button" class="svd-gal__item{" svd-gal__item--big" if k == 0 else ""}" data-lb="{img_h(im)}" '
                         f'aria-label="{t("Xem ảnh lớn", "View larger")}: {alt}"><img src="{img_h(im)}" alt="{alt}" loading="lazy" style="object-position:{pos}">{zoom}</button>')
        html_pages.append(f'<div class="svd-gal__page" role="group" aria-label="{pi + 1} / {len(pages)}"{"" if pi == 0 else " inert"}>'
                          f'{items[0]}<div class="svd-gal__grid">{"".join(items[1:])}</div></div>')
    dots = "".join(f'<span class="svd-gal__dot{" is-on" if i == 0 else ""}"></span>' for i in range(len(pages)))
    chev = lambda c: f'<img src="{img_h("ic-chevron-" + c + ".svg")}" alt="" width="8" height="14">'
    return f'''<div class="svd-gal" data-gal>
  <div class="svd-gal__viewport"><div class="svd-gal__track">{"".join(html_pages)}</div></div>
  <div class="svd-gal__nav">
    <button type="button" class="svd-gal__btn svd-gal__btn--prev" data-gal-prev aria-label="{t("Trang trước", "Previous")}">{chev("gray")}</button>
    <span class="svd-gal__dots" aria-hidden="true">{dots}</span>
    <button type="button" class="svd-gal__btn svd-gal__btn--next" data-gal-next aria-label="{t("Trang sau", "Next")}">{chev("white")}</button>
  </div>
</div>'''


def svd_more_card(s):
    """Thẻ dọc gọn cho mục Dịch vụ khác: ảnh trên, số – tên – mô tả – nút."""
    import blocks as B
    from engine import img_h
    im, pos = {"svc-frame": ("svc-frame.jpg", "50% 50%")}.get(s["key"], SVCP_IMG[s["key"]][:2])
    return f'''<article class="svd-more__card">
  <a href="{u(s["key"])}" class="svd-more__img" tabindex="-1" aria-hidden="true"><img src="{img_h(im)}" alt="" loading="lazy" style="object-position:{pos}"></a>
  <div class="svd-more__body">
    <p class="svd-more__num">[ {s["num"]} ]</p>
    <h3 class="svd-more__title"><a href="{u(s["key"])}">{s["name"]}</a></h3>
    <p class="svd-more__desc">{svc_line(s)}</p>
    {B.detail(u(s["key"]))}
  </div>
</article>'''


def make_service(s):
    def render():
        import blocks as B
        from engine import img_h
        d = SVD[s["key"]]
        bimg, bpos = d["banner"]

        def h(label):
            return f'<h2 class="svd-h">{label}</h2>'
        def card(ti, im):
            im, fit = im if isinstance(im, tuple) else (im, "")
            cls = " svd-card__img--contain" if fit == "contain" else ""
            return (f'<li class="svd-card"><div class="svd-card__img{cls}"><img src="{img_h(im)}" alt="{esc(L(ti))}" loading="lazy"></div>'
                    f'<h3 class="svd-card__title">{L(ti)}</h3></li>')
        cards = "".join(card(ti, im) for ti, im in d["cards"])

        def cap(c, side):
            return (f'<li class="svd-cap svd-cap--{side}"><h3 class="svd-cap__title">{L(c[0])}</h3>'
                    f'<p>{L(c[1])}</p><p>{L(c[2])}</p></li>')
        caps_l = "".join(cap(c, "l") for c in d["caps"][:3])
        caps_r = "".join(cap(c, "r") for c in d["caps"][3:])
        main = f'''<section class="svd-banner" aria-hidden="true"><img src="{img_h(bimg)}" alt="" style="object-position:{bpos}"></section>
<section class="svd-intro">
  <h1 class="svd-intro__title">{s["name"]}</h1>
  <p class="svd-intro__lead">{svc_line(s)}</p>
</section>
<section class="svd-sec svd-sec--gray">
  {h(t("Dịch vụ chính", "Our main services"))}
  <ul class="svd-cards">{cards}</ul>
</section>
<section class="svd-sec svd-sec--white">
  {h(t("Năng lực máy &amp; dung sai", "Machine Capacities and Tolerances"))}
  <div class="svd-caps">
    <ul class="svd-caps__col">{caps_l}</ul>
    <div class="svd-caps__img"><img src="{img_h("svd-cube.svg")}" alt="" width="306" height="312" loading="lazy"></div>
    <ul class="svd-caps__col">{caps_r}</ul>
  </div>
</section>
<section class="svd-sec svd-sec--gray">
  {h(t("Sản phẩm", "Product"))}
  {svd_gallery(d["gallery"], s["name"])}
</section>'''
        more = (f'<section class="svp-list svp-list--more"><h2 class="svp-list__title">{t("Dịch vụ khác", "Other services")}</h2>'
                + '<div class="svd-more">' + "".join(svd_more_card(o) for o in SERVICES) + "</div></section>")
        body = (svp_crumbs([(t("Dịch vụ", "Services"), "services"), (s["name"], None)])
                + '<div class="h2 svp svd">' + main + more + B.rfq_section() + "</div>")
        return page(s["name"], L(s["desc"]), "services", body)
    return render


for _s in SERVICES:
    add_route(_s["key"], f'vi/dich-vu/{_s["slug"]}/', f'en/services/{_s["slug"]}/', make_service(_s))


# ========================================================== 03 INDUSTRIES

@route("industries", "vi/nganh/", "en/industries/")
def industries():
    hero = page_hero(t("NGÀNH DỊCH VỤ", "INDUSTRIES"), t("Đối tác của nhà sản xuất thiết bị công nghiệp", "Trusted partner to industrial equipment makers"),
                     t("Hiểu yêu cầu riêng của từng ngành giúp SMCTech gia công đúng ngay từ lần đầu.",
                       "Understanding each industry's needs helps SMCTech get it right first time."),
                     [(t("Ngành dịch vụ", "Industries"), None)])
    tiles = section('<div class="grid-3">' + "".join(industry_tile(i) for i in INDUSTRIES) + "</div>")
    common = section(heading(t("CAM KẾT CHUNG", "OUR COMMITMENT"), t("Điều mọi ngành đều cần", "What every industry needs"))
                     + feature_grid([
                         ("01", t("Chất lượng ổn định", "Consistent quality"), t("QC bốn lớp theo ISO 9001:2015.", "Four-stage QC to ISO 9001:2015.")),
                         ("02", t("Tiến độ chủ động", "Reliable schedules"), t("Toàn bộ công đoạn trong một nhà máy.", "Every process under one roof.")),
                         ("03", t("Hỗ trợ kỹ thuật", "Engineering support"), t("Góp ý DFM để tối ưu chi phí.", "DFM feedback to optimise cost.")),
                     ]), "section--gray")
    body = hero + tiles + common + cta_band()
    return page(t("Ngành dịch vụ", "Industries"),
                t("SMCTech phục vụ ngành thiết bị bán dẫn, tự động hóa và điện – điện tử.",
                  "SMCTech serves semiconductor equipment, automation and electrical industries."), "industries", body)


def make_industry(i):
    def render():
        name = L(i["name"])
        hero = page_hero(t("NGÀNH DỊCH VỤ", "INDUSTRY"), name, L(i["desc"]),
                         [(t("Ngành dịch vụ", "Industries"), "industries"), (name, None)], i["img"],
                         btn(t("Gửi bản vẽ nhận báo giá", "Send a drawing for a quote"), u("rfq")))
        overview = f'''<section class="section"><div class="container layout-aside">
  <div class="layout-aside__main">
    {heading(t("TỔNG QUAN", "OVERVIEW"), t("Hiểu yêu cầu của ngành", "We know what this industry needs"), L(i["intro"]))}
    <h2 class="block-title">{t("Thách thức &amp; cách SMCTech giải quyết", "Challenges &amp; how we solve them")}</h2>
    {feature_grid([(f"{n + 1:02d}", L(a), L(b)) for n, (a, b) in enumerate(i["challenges"])], 3)}
    <h2 class="block-title">{t("Chi tiết tiêu biểu", "Typical parts")}</h2>
    {check_list(L(i["parts"]), "check-list--2col")}
  </div>
  <aside class="layout-aside__side">
    {aside_cta()}
    <div class="aside-card"><h3>{t("Ngành khác", "Other industries")}</h3>
      {"".join(f'<a class="aside-card__link" href="{u(o["key"])}">{arrow(L(o["name"]))}</a>' for o in INDUSTRIES if o is not i)}
    </div>
  </aside>
</div></section>'''
        svcs = section(heading(t("DỊCH VỤ PHÙ HỢP", "RELEVANT SERVICES"), t("Dịch vụ cho ngành này", "Services for this industry"))
                       + '<div class="grid-3">' + "".join(service_card(SVC[k]) for k in i["services"]) + "</div>", "section--gray")
        prj = section(section_head(t("DỰ ÁN LIÊN QUAN", "RELATED PROJECTS"), t("Dự án trong ngành", "Projects in this industry"), None,
                                   btn(t("Xem tất cả dự án", "All projects"), u("projects"), "outline-light"))
                      + '<div class="grid-3">' + "".join(project_card(PRJ[k]) for k in i["projects"]) + "</div>")
        body = hero + overview + svcs + prj + cta_band()
        return page(name, L(i["desc"]), "industries", body)
    return render


for _i in INDUSTRIES:
    add_route(_i["key"], f'vi/nganh/{_i["slug"][0]}/', f'en/industries/{_i["slug"][1]}/', make_industry(_i))
