"""Khối giao diện theo style trang chủ mới (.h2-*), dùng lại cho các trang con."""
from engine import t, L, u, img, esc, img_h, ic_arrow, rfq_form_short, PHONE, PHONE_HREF
from content_data import INDUSTRIES, PROJECTS, CATS

IND = {i["key"]: i for i in INDUSTRIES}
PRJ = {p["key"]: p for p in PROJECTS}

SVC_IMG = {"svc-sheet": "svc-sheet.jpg", "svc-frame": "svc-frame.jpg", "svc-surface": "svc-surface.jpg"}
IND_IMG = {"ind-semi": "ind-semi.jpg", "ind-auto": "ind-auto.jpg", "ind-elec": "ind-elec.jpg"}
PRJ_IMG = {"prj-frame": "prj-auto.jpg", "prj-cabinet": "prj-cabinet.jpg", "prj-semi": "prj-worker.jpg"}


def gim(label, light=False):
    cls = "gim gim--light" if light else "gim"
    return f'<p class="{cls}"><span></span>{label}<span></span></p>'


def head(eyebrow, title, lead=None, action="", tag="h2", light=False, center=False):
    lead_html = f'<p class="h2-head__lead">{lead}</p>' if lead else ""
    cls = "h2-head" + (" h2-head--center" if center else "") + (" h2-head--light" if light else "")
    act = f'<div class="h2-head__action">{action}</div>' if action else ""
    return (f'<div class="{cls}"><div class="h2-head__text">{gim(eyebrow, light)}'
            f'<{tag} class="h2-head__title">{title}</{tag}>{lead_html}</div>{act}</div>')


def more(label, href):
    return f'<a href="{href}" class="hbtn hbtn--line-gray">{label}{ic_arrow("gray", "sm")}</a>'


def detail(href, label=None, kind="line-orange"):
    label = label or t("Xem chi tiết", "View details")
    color = "orange" if kind == "line-orange" else "white"
    return f'<a href="{href}" class="hbtn hbtn--{kind}">{label}{ic_arrow(color, "sm")}</a>'


def cta_btn(label=None, href=None, lg=True):
    label = label or t("Gửi bản vẽ nhận báo giá", "Send drawings for a quote")
    return f'<a href="{href or u("rfq")}" class="hbtn hbtn--cta{" hbtn--lg" if lg else ""}">{label}{ic_arrow("white")}</a>'


def carousel_btns():
    chev = f'<img src="{img_h("ic-chevron-right.svg")}" alt="" width="8" height="14">'
    return (f'<button type="button" class="h2-next h2-prev" data-carousel-prev aria-label="{t("Quay lại", "Previous")}">{chev}</button>'
            f'<button type="button" class="h2-next" data-carousel-next aria-label="{t("Xem tiếp", "Next")}">{chev}</button>')


def crumbs(items):
    parts = [f'<a href="{u("home")}">{t("Trang chủ", "Home")}</a>']
    for label, key in items:
        parts.append(f'<a href="{u(key)}">{label}</a>' if key else f'<span aria-current="page">{label}</span>')
    return '<nav class="h2-crumbs" aria-label="Breadcrumb">' + '<span aria-hidden="true">/</span>'.join(parts) + '</nav>'


def page_hero(eyebrow, title, lead, crumb_items, image, actions=""):
    """Banner trang con: ảnh nền + phủ đen 64%, breadcrumb, GIM, tiêu đề lớn."""
    lead_html = f'<p class="h2-phero__lead">{lead}</p>' if lead else ""
    act = f'<div class="h2-actions">{actions}</div>' if actions else ""
    return f'''<section class="h2-phero">
  <div class="h2-phero__bg" aria-hidden="true"><img src="{image}" alt=""></div>
  <div class="h2-phero__shade" aria-hidden="true"></div>
  <div class="h2-phero__inner">
    {crumbs(crumb_items)}
    <div class="h2-phero__content">
      {gim(eyebrow, True)}
      <h1 class="h2-phero__title">{title}</h1>
      {lead_html}
      {act}
    </div>
  </div>
</section>'''


STEPS = [
    (("Tiếp nhận &amp; DFM", "Intake &amp; DFM"), ("Review bản vẽ, tư vấn tối ưu thiết kế cho sản xuất.", "Drawing review and design-for-manufacturing advice.")),
    (("Cắt &amp; đột", "Cutting &amp; punching"), ("Laser fiber Bystronic, đột CNC Amada VIPROS.", "Bystronic fiber laser, Amada VIPROS CNC punch.")),
    (("Chấn &amp; Ép PEM", "Bending &amp; PEM"), ("Máy chấn Amada HM1003,<br>ép PEMserter.", "Amada HM1003 press brake,<br>PEMserter insertion.")),
    (("Hàn khung", "Frame welding"), ("Hàn TIG/MIG và robot hàn Yaskawa.", "TIG/MIG welding and Yaskawa welding robots.")),
    (("Xử lý bề mặt", "Surface finishing"), ("Sơn tĩnh điện, anode, chromate,<br>in lụa.", "Powder coating, anodizing,<br>chromate, silk-screen.")),
    (("QC &amp; đóng gói", "QC &amp; packing"), ("Kiểm tra theo ISO 9001:2015,<br>giao hàng.", "Inspection to ISO 9001:2015,<br>then delivery.")),
]


def process_section(title=None, lead=None):
    title = title or t("Toàn bộ quy trình tại SMC Tech", "The whole process at SMC Tech")
    lead = lead or t("Từ bản vẽ đến thành phẩm đóng gói, mọi công đoạn do SMCTech kiểm soát, không phụ thuộc nhà thầu phụ.",
                     "From drawing to packed part, every step is controlled by SMCTech, with no reliance on subcontractors.")
    arrow = f'<span class="h2-step__line" aria-hidden="true"><img src="{img_h("ic-step-arrow.svg")}" alt=""></span>'
    items = "".join(f'''<li class="h2-step">
      <div class="h2-step__top"><span class="h2-step__num">{i + 1:02d}</span>{arrow if i < len(STEPS) - 1 else ""}</div>
      <h3 class="h2-step__title">{t(*a)}</h3>
      <p class="h2-step__text">{t(*b)}</p>
    </li>''' for i, (a, b) in enumerate(STEPS))
    return f'''<section class="h2-process">
  <div class="h2-process__bg" aria-hidden="true"><img src="{img_h("process-bg.jpg")}" alt="" loading="lazy"></div>
  <div class="h2-process__shade" aria-hidden="true"></div>
  <div class="h2-process__inner">
    <div class="h2-process__head"><h2 class="h2-title">{title}</h2><p class="h2-lead">{lead}</p></div>
    <ol class="h2-steps">{items}</ol>
  </div>
</section>'''


IND_NAME = {"ind-semi": ("Thiết bị bán dẫn", "Semiconductor equipment"), "ind-auto": ("Tự động hoá", "Automation"),
            "ind-elec": ("Thiết bị điện - điện tử", "Electrical &amp; electronics")}
IND_DESC = {"ind-semi": ("Chi tiết tấm, khung và vỏ máy độ chính xác cao, bề mặt sạch.", "High-precision sheet parts, frames and covers with clean surfaces."),
            "ind-auto": ("Khung máy, giá đỡ, bảo vệ an toàn cho dây chuyền và robot.", "Machine frames, stands and safety guarding for lines and robots."),
            "ind-elec": ("Tủ điện, vỏ thiết bị, máng cáp, sơn tĩnh điện đồng màu.", "Electrical cabinets, enclosures and cable trays with uniform powder coating.")}


def ind_tile(key):
    src = img_h(IND_IMG[key]) if key in IND_IMG else img(IND[key]["img"])
    name = t(*IND_NAME[key]) if key in IND_NAME else L(IND[key]["name"])
    desc = t(*IND_DESC[key]) if key in IND_DESC else L(IND[key]["desc"])
    return f'''<a href="{u(key)}" class="h2-ind">
      <span class="h2-ind__img"><img src="{src}" alt="" loading="lazy"></span>
      <span class="h2-ind__shade" aria-hidden="true"></span>
      <span class="h2-ind__body">
        <span class="h2-ind__title">{name}</span>
        <span class="h2-ind__desc">{desc}</span>
        <span class="hbtn hbtn--glass h2-ind__btn">{t("Xem chi tiết", "View details")}{ic_arrow("white", "sm")}{ic_arrow("orange", "sm")}</span>
      </span>
    </a>'''


def industries_section(keys, eyebrow=None, title=None, gray=False):
    return f'''<section class="h2-sec{" h2-sec--gray" if gray else ""}">
  {head(eyebrow or t("NGÀNH DỊCH VỤ", "INDUSTRIES"), title or t("Phục vụ các ngành", "Industries served"), None,
        more(t("Xem tất cả ngành", "View all industries"), u("industries")))}
  <div class="h2-grid3">{"".join(ind_tile(k) for k in keys)}</div>
</section>'''


def project_card(p):
    src = img_h(PRJ_IMG[p["key"]]) if p["key"] in PRJ_IMG else img(p["img"])
    return f'''<article class="h2-card h2-card--wide">
      <a href="{u(p["key"])}" class="h2-card__img" tabindex="-1"><img src="{src}" alt="{esc(L(p["title"]))}" loading="lazy"></a>
      <div class="h2-card__body">
        <p class="h2-tags"><span class="h2-tag">{L(CATS[p["cat"]])}</span><span class="h2-tag">{p["badge2"]}</span></p>
        <h3 class="h2-card__title"><a href="{u(p["key"])}">{L(p["title"])}</a></h3>
        <p class="h2-card__desc h2-clamp">{L(p["excerpt"])}</p>
        {detail(u(p["key"]))}
      </div>
    </article>'''


def projects_section(keys=None, eyebrow=None, title=None, gray=True):
    items = [PRJ[k] for k in keys] if keys else PROJECTS
    return f'''<section class="h2-sec{" h2-sec--gray" if gray else ""} h2-sec--carousel">
  {head(eyebrow or t("DỰ ÁN &amp; THƯ VIỆN", "PROJECTS &amp; GALLERY"), title or t("Dự án tiêu biểu", "Featured projects"), None,
        more(t("Tất cả dự án", "All projects"), u("projects")))}
  <div class="h2-carousel is-start" data-carousel>
    <div class="h2-track">{"".join(project_card(p) for p in items)}</div>
    {carousel_btns()}
  </div>
</section>'''


def faq_section(items, gray=False):
    plus = '<span class="h2-faq__ic" aria-hidden="true"></span>'
    rows = "".join(f'<details class="h2-faq__item"{" open" if i == 0 else ""}><summary>{q}{plus}</summary>'
                   f'<div class="h2-faq__a"><p>{a}</p></div></details>' for i, (q, a) in enumerate(items))
    return f'''<section class="h2-sec{" h2-sec--gray" if gray else ""}">
  {head(t("CÂU HỎI THƯỜNG GẶP", "FAQ"), t("Giải đáp nhanh", "Quick answers"), None,
        more(t("Xem tất cả câu hỏi", "See all FAQs"), u("faq")))}
  <div class="h2-faq">{rows}</div>
</section>'''


def rfq_section():
    """Khối Yêu cầu báo giá (video nền) dùng chung trang chủ + chi tiết dịch vụ."""
    return f'''<section class="h2-rfq" id="rfq">
  <div class="h2-rfq__bg" aria-hidden="true"><video src="{img_h("rfq-bg.mp4")}" poster="{img_h("rfq-poster.jpg")}" autoplay muted loop playsinline preload="metadata"></video></div>
  <div class="h2-rfq__shade" aria-hidden="true"></div>
  <div class="h2-rfq__inner">
    <div class="h2-rfq__text">
      {gim(t("YÊU CẦU BÁO GIÁ", "REQUEST A QUOTE"), light=True)}
      <h2 class="h2-title">{t("Bạn có bản vẽ?<br>Gửi ngay để nhận báo giá nhanh", "Have a drawing?<br>Send it for a fast quote")}</h2>
      <p class="h2-lead">{t("Hỗ trợ file STEP, IGES, DWG, DXF, PDF. Kỹ sư SMCTech sẽ phản hồi kèm góp ý DFM nếu cần.", "We accept STEP, IGES, DWG, DXF and PDF files. SMCTech engineers will reply with DFM feedback where needed.")}</p>
      <a href="{PHONE_HREF}" class="hbtn hbtn--white hbtn--lg"><img src="{img_h("ic-call-orange.svg")}" alt="" width="20" height="20">{PHONE}</a>
    </div>
    <div class="h2-rfq__form">{rfq_form_short()}</div>
  </div>
</section>'''
