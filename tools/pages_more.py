"""Năng lực (4.x), Dự án (5.x), Tài liệu (6.x), Tin tức (7.x), Liên hệ (8), RFQ (9), Khác (10)."""
import engine as E
from engine import (t, L, u, img, esc, btn, link_arrow, heading, section_head, section, page_hero,
                    subnav, cta_band, badges, note, check_list, spec_table, feature_grid, steps, faq,
                    aside_cta, route, add_route, field, select_field, row, upload_box, form_wrap,
                    json_script, PHONE, PHONE_HREF, EMAIL, arrow)
from content_data import SERVICES, INDUSTRIES, EQUIPMENT, PROJECTS, ARTICLES, CATS, NEWS_CATS, DOCS
from pages_main import (page, project_card, article_card, equip_rows, fmt_date, SVC, PRJ, ART,
                        service_card)


def chips(group, items, all_label):
    btns = [f'<button type="button" class="chip is-active" data-filter="all">{all_label}</button>']
    btns += [f'<button type="button" class="chip" data-filter="{k}">{lb}</button>' for k, lb in items]
    return f'<div class="chips" role="group" data-filter-group="{group}">' + "".join(btns) + "</div>"


# ======================================================= 04 CAPABILITIES

def cap_subnav(active):
    return subnav([("capability", t("Danh sách thiết bị", "Equipment list")),
                   ("cap-surface", t("Năng lực xử lý bề mặt", "Surface finishing")),
                   ("cap-qc", t("Thiết bị đo kiểm &amp; QC", "Inspection &amp; QC"))], active)


def CAP():
    return (t("Năng lực &amp; QC", "Capabilities &amp; QC"), "capability")


@route("capability", "vi/nang-luc/", "en/capabilities/")
def capability():
    hero = page_hero(t("NĂNG LỰC THIẾT BỊ &amp; QC", "EQUIPMENT &amp; QC"),
                     t("Máy móc hiện đại, quy trình kiểm soát chặt chẽ", "Modern equipment, tightly controlled processes"),
                     t("Hệ thống thiết bị từ các hãng hàng đầu Nhật Bản, Thụy Sĩ và hệ thống quản lý chất lượng đạt ISO 9001:2015.",
                       "Machines from leading Japanese and Swiss manufacturers, backed by a quality management system that meets ISO 9001:2015."),
                     [(t("Năng lực &amp; QC", "Capabilities &amp; QC"), None)], "capability-laser.jpg",
                     alt=t("Máy cắt laser fiber Bystronic", "Bystronic fiber laser cutter"))
    head = (f'<thead><tr><th>{t("Thiết bị", "Equipment")}</th><th>{t("Hãng / model", "Make / model")}</th>'
            f'<th>{t("Ứng dụng", "Use")}</th><th class="num">{t("Số lượng", "Qty")}</th></tr></thead>')
    groups = [
        (t("Cắt, đột &amp; chấn", "Cutting, punching &amp; bending"), ["laser", "punch", "brake", "pem"]),
        (t("Hàn", "Welding"), ["robot", "welder"]),
        (t("Xử lý bề mặt", "Surface treatment"), ["surface"]),
    ]
    body_rows = ""
    for title, keys in groups:
        body_rows += f'<tr class="data-table__group"><th colspan="4">{title}</th></tr>'
        for k in keys:
            name, model, qty, use = EQUIPMENT[k]
            body_rows += (f'<tr><td><strong>{L(name)}</strong></td><td>{L(model)}</td><td>{L(use)}</td>'
                          f'<td class="num">{qty}</td></tr>')
    table = f'<div class="table-scroll"><table class="data-table">{head}<tbody>{body_rows}</tbody></table></div>'
    equip = section(heading(t("DANH SÁCH THIẾT BỊ", "EQUIPMENT LIST"), t("Thiết bị sản xuất chính", "Main production equipment"))
                    + table + f'<div class="section__more">{btn(t("Tải danh sách thiết bị (PDF)", "Download equipment list (PDF)"), u("doc-request") + "?doc=equipment", "outline-light", False)}</div>')
    gallery = f'''<section class="section section--dark"><div class="container">
  {heading(t("HÌNH ẢNH", "GALLERY"), t("Thiết bị tại nhà máy", "Equipment on the shop floor"))}
  <div class="media-grid">
    <figure><img src="{img("capability-laser.jpg")}" alt="" loading="lazy"><figcaption>Bystronic DNE-1530</figcaption></figure>
    <figure><img src="{img("capability-press.jpg")}" alt="" loading="lazy"><figcaption>Amada HM1003</figcaption></figure>
    <figure><img src="{img("capability-robot.jpg")}" alt="" loading="lazy"><figcaption>Yaskawa Motoman</figcaption></figure>
  </div>
  <p class="section__more">{link_arrow(t("Xem thư viện ảnh &amp; video", "Open photo &amp; video gallery"), u("gallery"), True)}</p>
</div></section>'''
    body = hero + cap_subnav("capability") + equip + gallery + cta_band()
    return page(t("Năng lực thiết bị", "Equipment list"),
                t("Danh sách thiết bị SMCTech: laser Bystronic, đột và chấn Amada, robot hàn Yaskawa, dây chuyền xử lý bề mặt.",
                  "SMCTech equipment: Bystronic laser, Amada punching and bending, Yaskawa welding robot, finishing lines."), "capability", body)


@route("cap-surface", "vi/nang-luc/xu-ly-be-mat/", "en/capabilities/surface-finishing/")
def cap_surface():
    hero = page_hero(t("NĂNG LỰC XỬ LÝ BỀ MẶT", "SURFACE FINISHING"),
                     t("100% xử lý bề mặt nội bộ", "100% in-house finishing"),
                     t("Ba dây chuyền sơn tĩnh điện, anode và tiền xử lý giúp chủ động tiến độ, đồng đều chất lượng.",
                       "Three lines for powder coating, anodizing and pre-treatment keep schedules in hand and quality consistent."),
                     [CAP(), (t("Năng lực xử lý bề mặt", "Surface finishing"), None)], "service-surface.jpg",
                     alt=t("Dây chuyền sơn tĩnh điện", "Powder coating line"))
    finishes = feature_grid([
        ("01", t("Sơn tĩnh điện", "Powder coating"), t("Lớp phủ bền, đồng màu theo mã RAL cho thép và nhôm.", "Durable, RAL-matched coating for steel and aluminium.")),
        ("02", t("Sơn ướt", "Liquid painting"), t("Cho chi tiết lớn hoặc màu đặc biệt.", "For large parts or special colours.")),
        ("03", "Anode", t("Lớp oxit cứng, thẩm mỹ cho chi tiết nhôm.", "Hard, attractive oxide layer for aluminium.")),
        ("04", "Chromate", t("Chống ăn mòn, giữ khả năng dẫn điện cho nhôm.", "Corrosion protection that keeps aluminium conductive.")),
        ("05", t("In lụa", "Silk screen"), t("In logo, ký hiệu, thông số lên mặt máy.", "Logos, markings and ratings printed on panels.")),
        ("06", t("Tiền xử lý", "Pre-treatment"), t("Tẩy dầu, phốt phát hóa giúp lớp phủ bám chắc.", "Degreasing and phosphating for strong adhesion.")),
    ], 3)
    fin_sec = section(heading(t("CÔNG NGHỆ", "PROCESSES"), t("Sáu công nghệ hoàn thiện", "Six finishing processes")) + finishes)
    flow = section(heading(t("QUY TRÌNH", "PROCESS FLOW"), t("Quy trình sơn tĩnh điện", "Powder coating process"))
                   + steps([(t("Tẩy dầu", "Degreasing"), t("Làm sạch dầu, bụi bẩn bề mặt.", "Removes oil and dirt.")),
                            (t("Phốt phát hóa", "Phosphating"), t("Tạo lớp nền giúp sơn bám chắc.", "Creates a base layer for adhesion.")),
                            (t("Sấy khô", "Drying"), t("Loại bỏ hơi ẩm trước khi sơn.", "Removes moisture before coating.")),
                            (t("Phun sơn", "Spraying"), t("Phun bột sơn tĩnh điện đều bề mặt.", "Even electrostatic powder application.")),
                            (t("Sấy đóng rắn", "Curing"), t("Sấy lò để lớp sơn đóng rắn.", "Oven curing of the coating.")),
                            (t("Kiểm tra", "Inspection"), t("Đo độ dày, độ bám dính, ngoại quan.", "Thickness, adhesion and appearance checks."))]),
                   "section--gray")
    link = section(f'<div class="split split--center"><div class="split__text">{heading(t("DỊCH VỤ", "SERVICE"), "Surface Treatment", L(SVC["svc-surface"]["intro"]))}'
                   f'{btn(t("Xem dịch vụ Surface Treatment", "View Surface Treatment service"), u("svc-surface"), "outline-light")}</div>'
                   f'<div class="split__media"><img class="rounded" src="{img("news-surface.jpg")}" alt="" loading="lazy"></div></div>')
    body = hero + cap_subnav("cap-surface") + fin_sec + flow + link + cta_band()
    return page(t("Năng lực xử lý bề mặt", "Surface finishing"),
                t("SMCTech xử lý bề mặt 100% nội bộ: sơn tĩnh điện, sơn ướt, anode, chromate, in lụa.",
                  "SMCTech finishes 100% in-house: powder coating, liquid painting, anodizing, chromate, silk screen."), "capability", body)


@route("cap-qc", "vi/nang-luc/do-kiem-qc/", "en/capabilities/inspection-qc/")
def cap_qc():
    hero = page_hero(t("THIẾT BỊ ĐO KIỂM &amp; QC", "INSPECTION &amp; QC"),
                     t("Kiểm soát chất lượng theo ISO 9001:2015", "Quality control to ISO 9001:2015"),
                     t("Bốn lớp kiểm tra từ vật liệu đầu vào đến trước khi giao hàng, kết quả lưu theo lô để truy xuất.",
                       "Four inspection stages from incoming material to dispatch, with results stored by batch for traceability."),
                     [CAP(), (t("Thiết bị đo kiểm &amp; QC", "Inspection &amp; QC"), None)])
    qc = section(heading(t("QUY TRÌNH QC", "QC PROCESS"), t("Bốn lớp kiểm tra", "Four inspection stages"))
                 + steps([("IQC", t("Kiểm tra vật liệu đầu vào, chứng chỉ vật liệu.", "Incoming material and mill certificates.")),
                          ("IPQC", t("Kiểm tra mẫu đầu và trong quá trình gia công.", "First-article and in-process checks.")),
                          ("FQC", t("Kiểm tra kích thước, bề mặt thành phẩm.", "Final dimensional and surface checks.")),
                          ("OQC", t("Kiểm tra đóng gói, số lượng trước khi giao.", "Packing and quantity checks before dispatch."))]))
    tools = [
        (t("Thước cặp, panme điện tử", "Digital calipers and micrometers"), t("Đo kích thước chi tiết", "Part dimensions")),
        (t("Thước đo góc, căn lá", "Protractors and feeler gauges"), t("Kiểm tra góc chấn, khe hở", "Bend angles and gaps")),
        (t("Máy đo độ dày lớp phủ", "Coating thickness gauge"), t("Độ dày sơn, lớp anode", "Paint and anodizing thickness")),
        (t("Bộ kiểm tra độ bám dính", "Adhesion test kit"), t("Độ bám dính lớp sơn", "Coating adhesion")),
        (t("Bàn đá chuẩn", "Granite surface plate"), t("Độ phẳng, độ vuông góc", "Flatness and squareness")),
        (t("Dưỡng kiểm tra", "Check fixtures"), t("Kiểm tra nhanh chi tiết hàng loạt", "Fast checks for volume parts")),
    ]
    tools_sec = section(heading(t("THIẾT BỊ ĐO KIỂM", "INSPECTION EQUIPMENT"), t("Dụng cụ và thiết bị đo", "Gauges and instruments"))
                        + spec_table(tools)
                        + note(t("Danh sách thiết bị đo kiểm là nội dung mẫu – cần khách hàng cung cấp danh sách thực tế.",
                                 "Inspection equipment list is sample content – the client to provide the actual list.")), "section--gray")
    docs = section(f'<div class="split split--center"><div class="split__text">{heading(t("HỒ SƠ CHẤT LƯỢNG", "QUALITY RECORDS"), t("Báo cáo kiểm tra theo yêu cầu", "Inspection reports on request"), t("SMCTech có thể cung cấp báo cáo kiểm tra mẫu đầu, chứng chỉ vật liệu và báo cáo độ dày lớp phủ theo yêu cầu của khách hàng.", "SMCTech can supply first-article inspection reports, mill certificates and coating thickness reports on request."))}'
                   f'{btn(t("Xem chứng chỉ &amp; chất lượng", "View certifications &amp; quality"), u("certs"), "outline-light")}</div>'
                   f'<div class="split__media"><img class="rounded" src="{img("project-semiconductor.jpg")}" alt="" loading="lazy"></div></div>')
    body = hero + cap_subnav("cap-qc") + qc + tools_sec + docs + cta_band()
    return page(t("Thiết bị đo kiểm &amp; QC", "Inspection &amp; QC"),
                t("Quy trình QC bốn lớp và thiết bị đo kiểm tại SMCTech theo ISO 9001:2015.",
                  "Four-stage QC and inspection equipment at SMCTech, to ISO 9001:2015."), "capability", body)


# ============================================================ 05 PROJECTS

def PRJ_CRUMB():
    return (t("Dự án", "Projects"), "projects")


@route("projects", "vi/du-an/", "en/projects/")
def projects():
    hero = page_hero(t("DỰ ÁN &amp; THƯ VIỆN", "PROJECTS &amp; GALLERY"), t("Dự án tiêu biểu", "Featured projects"),
                     t("Một số dự án SMCTech đã thực hiện cho khách hàng trong ngành tự động hóa, bán dẫn và điện – điện tử.",
                       "A selection of work SMCTech has delivered for automation, semiconductor and electrical customers."),
                     [(t("Dự án", "Projects"), None)])
    grid = section(chips("projects", [(k, L(v)) for k, v in CATS.items()], t("Tất cả", "All"))
                   + '<div class="grid-3" data-filter-items="projects">' + "".join(project_card(p) for p in PROJECTS) + "</div>"
                   + note(t("Nội dung mẫu – thay bằng dự án thực tế của khách hàng.", "Sample content – to be replaced with real client projects."))
                   + f'<p class="section__more">{btn(t("Xem thư viện ảnh &amp; video", "Open photo &amp; video gallery"), u("gallery"), "outline-light")}</p>')
    body = hero + subnav([("projects", t("Danh sách dự án", "All projects")), ("gallery", t("Thư viện ảnh &amp; video", "Photo &amp; video gallery"))], "projects") + grid + cta_band()
    return page(t("Dự án", "Projects"),
                t("Dự án tiêu biểu của SMCTech: khung máy, vỏ tủ điện, chi tiết tấm thiết bị bán dẫn.",
                  "SMCTech featured projects: machine frames, electrical enclosures, semiconductor sheet parts."), "projects", body)


def make_project(p):
    def render():
        title = L(p["title"])
        hero = page_hero(t("DỰ ÁN", "PROJECT"), title, L(p["excerpt"]), [PRJ_CRUMB(), (title, None)], p["img"], alt=title)
        facts = spec_table([(L(k), L(v)) for k, v in p["facts"]])
        gallery = "".join(f'<img src="{img(g)}" alt="" loading="lazy">' for g in p["gallery"])
        main = f'''<section class="section"><div class="container layout-aside">
  <div class="layout-aside__main prose">
    <h2>{t("Yêu cầu", "The challenge")}</h2><p>{L(p["challenge"])}</p>
    <h2>{t("Giải pháp của SMCTech", "Our solution")}</h2><p>{L(p["solution"])}</p>
    <h2>{t("Kết quả", "The result")}</h2><p>{L(p["result"])}</p>
    <div class="gallery gallery--3">{gallery}</div>
    {note(t("Nội dung mẫu – thay bằng dự án thực tế của khách hàng.", "Sample content – to be replaced with a real client project."))}
  </div>
  <aside class="layout-aside__side">
    <div class="aside-card"><h3>{t("Thông tin dự án", "Project facts")}</h3>{facts}
      {link_arrow(t("Dịch vụ: ", "Service: ") + SVC[p["service"]]["name"], u(p["service"]))}</div>
    {aside_cta()}
  </aside>
</div></section>'''
        others = [o for o in PROJECTS if o is not p and o["cat"] == p["cat"]] + [o for o in PROJECTS if o is not p and o["cat"] != p["cat"]]
        rel = section(section_head(t("DỰ ÁN KHÁC", "MORE PROJECTS"), t("Có thể bạn quan tâm", "You may also like"), None,
                                   btn(t("Xem tất cả dự án", "All projects"), u("projects"), "outline-light"))
                      + '<div class="grid-3">' + "".join(project_card(o) for o in others[:3]) + "</div>", "section--gray")
        body = hero + main + rel + cta_band()
        return page(title, L(p["excerpt"]), "projects", body)
    return render


for _p in PROJECTS:
    add_route(_p["key"], f'vi/du-an/{_p["slug"]}/', f'en/projects/{_p["slug"]}/', make_project(_p))


@route("gallery", "vi/du-an/thu-vien/", "en/projects/gallery/")
def gallery():
    hero = page_hero(t("THƯ VIỆN", "GALLERY"), t("Thư viện ảnh &amp; video", "Photo &amp; video gallery"),
                     t("Hình ảnh nhà máy, thiết bị và sản phẩm SMCTech.", "Photos of the SMCTech factory, equipment and products."),
                     [PRJ_CRUMB(), (t("Thư viện ảnh &amp; video", "Photo &amp; video gallery"), None)])
    photos = [
        ("hero.jpg", "factory", t("Cắt kim loại tấm", "Sheet metal cutting")),
        ("capability-laser.jpg", "equipment", "Bystronic DNE-1530"),
        ("capability-press.jpg", "equipment", "Amada HM1003"),
        ("capability-robot.jpg", "equipment", "Yaskawa Motoman"),
        ("service-surface.jpg", "factory", t("Dây chuyền sơn tĩnh điện", "Powder coating line")),
        ("project-machine-frame.jpg", "product", t("Khung máy tự động hóa", "Automation machine frame")),
        ("project-cabinet.jpg", "product", t("Vỏ tủ điện", "Electrical enclosure")),
        ("project-semiconductor.jpg", "product", t("Chi tiết tấm bán dẫn", "Semiconductor sheet part")),
        ("service-sheet-metal.jpg", "product", t("Chi tiết cắt laser", "Laser-cut parts")),
        ("service-machine-frame.jpg", "product", t("Khung hàn sơn trắng", "White welded frame")),
        ("industry-automation.jpg", "factory", t("Khu lắp ráp", "Assembly area")),
        ("industry-electrical.jpg", "product", t("Thiết bị điện", "Electrical equipment")),
    ]
    figs = "".join(f'<figure data-cat="{c}"><a href="{img(i)}" target="_blank" rel="noopener"><img src="{img(i)}" alt="{esc(cap)}" loading="lazy"></a><figcaption>{cap}</figcaption></figure>'
                   for i, c, cap in photos)
    cats = [("factory", t("Nhà máy", "Factory")), ("equipment", t("Thiết bị", "Equipment")), ("product", t("Sản phẩm", "Products"))]
    photo_sec = section(chips("gallery", cats, t("Tất cả", "All"))
                        + f'<div class="media-grid media-grid--4" data-filter-items="gallery">{figs}</div>')
    video = section(heading(t("VIDEO", "VIDEO"), t("Video nhà máy", "Factory video"))
                    + f'<div class="video-placeholder"><span class="video-placeholder__play" aria-hidden="true">▶</span>'
                      f'<p>{t("Video giới thiệu nhà máy – đang cập nhật", "Factory introduction video – coming soon")}</p></div>'
                    + note(t("Cần khách hàng cung cấp link video (YouTube) để nhúng.", "The client to provide a video link (YouTube) to embed.")),
                    "section--gray")
    body = hero + subnav([("projects", t("Danh sách dự án", "All projects")), ("gallery", t("Thư viện ảnh &amp; video", "Photo &amp; video gallery"))], "gallery") + photo_sec + video
    return page(t("Thư viện ảnh &amp; video", "Photo &amp; video gallery"),
                t("Hình ảnh và video nhà máy, thiết bị, sản phẩm của SMCTech.", "Photos and videos of SMCTech's factory, equipment and products."),
                "projects", body)


# =========================================================== 06 DOWNLOADS

@route("downloads", "vi/tai-lieu/", "en/downloads/")
def downloads():
    hero = page_hero(t("TÀI LIỆU TẢI VỀ", "DOWNLOADS"), t("Tài liệu kỹ thuật &amp; hồ sơ năng lực", "Technical documents &amp; company profile"),
                     t("Nhận hồ sơ năng lực, danh sách thiết bị và hướng dẫn DFM qua email.",
                       "Get our company profile, equipment list and DFM guides by email."),
                     [(t("Tài liệu", "Downloads"), None)])
    items = "".join(
        f'<li class="doc"><span class="doc__icon" aria-hidden="true">{d["fmt"]}</span>'
        f'<div class="doc__body"><h3>{L(d["title"])}</h3><p>{L(d["desc"])}</p></div>'
        f'{btn(t("Nhận tài liệu", "Get document"), u("doc-request") + "?doc=" + d["id"], "outline-light")}</li>'
        for d in DOCS)
    lst = section(f'<ul class="docs">{items}</ul>'
                  + note(t("File tài liệu chưa có – cần khách hàng cung cấp bản PDF chính thức.",
                           "Document files are not yet available – the client to provide official PDFs.")))
    body = hero + lst + cta_band()
    return page(t("Tài liệu tải về", "Downloads"),
                t("Tải hồ sơ năng lực, danh sách thiết bị, chứng chỉ ISO và hướng dẫn DFM của SMCTech.",
                  "Download SMCTech's company profile, equipment list, ISO certificate and DFM guides."), "downloads", body)


@route("doc-request", "vi/tai-lieu/nhan-tai-lieu/", "en/downloads/request/")
def doc_request():
    hero = page_hero(t("NHẬN TÀI LIỆU", "REQUEST DOCUMENTS"), t("Nhận tài liệu qua email", "Get documents by email"),
                     t("Điền thông tin, SMCTech sẽ gửi tài liệu bạn chọn tới email công ty.",
                       "Fill in your details and SMCTech will email the documents you choose."),
                     [(t("Tài liệu", "Downloads"), "downloads"), (t("Nhận tài liệu", "Request documents"), None)])
    checks = "".join(
        f'<label class="check"><input type="checkbox" name="docs" value="{d["id"]}"><span>{L(d["title"])}</span></label>'
        for d in DOCS)
    inner = (row(field(t("Họ và tên", "Full name"), "name", "text", t("Nguyễn Văn A", "Your name"), True, "name"),
                 field(t("Công ty", "Company"), "company", "text", t("Tên công ty", "Company name"), True, "organization"))
             + row(field("Email", "email", "email", t("email@congty.com", "name@company.com"), True, "email"),
                   field(t("Số điện thoại", "Phone"), "phone", "tel", "", False, "tel"))
             + f'<fieldset class="checks"><legend class="field__label">{t("Tài liệu cần nhận", "Documents")}</legend>{checks}</fieldset>')
    form = form_wrap(inner, t("Gửi yêu cầu", "Send request"),
                     success=t("Cảm ơn bạn! Tài liệu sẽ được gửi tới email của bạn.", "Thank you! The documents will be sent to your email."))
    main = f'''<section class="section section--gray"><div class="container layout-aside">
  <div class="layout-aside__main">{form}</div>
  <aside class="layout-aside__side"><div class="aside-card"><h3>{t("Bạn sẽ nhận được", "What you get")}</h3>
    {check_list([L(d["title"]) for d in DOCS])}</div></aside>
</div></section>'''
    body = hero + main
    return page(t("Nhận tài liệu", "Request documents"),
                t("Đăng ký nhận hồ sơ năng lực và tài liệu kỹ thuật SMCTech qua email.",
                  "Request SMCTech's company profile and technical documents by email."), "downloads", body)


# ================================================================ 07 NEWS

@route("news", "vi/tin-tuc/", "en/news/")
def news():
    hero = page_hero(t("TIN TỨC &amp; DFM INSIGHTS", "NEWS &amp; DFM INSIGHTS"), t("Kiến thức thiết kế cho sản xuất", "Design-for-manufacturing know-how"),
                     t("Chia sẻ kinh nghiệm DFM giúp kỹ sư tối ưu chi phí và rút ngắn thời gian gia công.",
                       "Practical DFM tips that help engineers cut costs and shorten production time."),
                     [(t("Tin tức", "News"), None)])
    first = ARTICLES[0]
    featured = f'''<a href="{u(first["key"])}" class="featured">
  <div class="featured__img"><img src="{img(first["img"])}" alt="" loading="lazy"></div>
  <div class="featured__body">
    <p class="article__meta"><span class="article__cat">{L(NEWS_CATS[first["cat"]])}</span><time datetime="{first["date"]}">·&nbsp; {fmt_date(first["date"])}</time></p>
    <h2 class="featured__title">{L(first["title"])}</h2>
    <p class="article__excerpt">{L(first["excerpt"])}</p>
    <span class="link-arrow">{arrow(t("Đọc bài viết", "Read article"))}</span>
  </div>
</a>'''
    grid = section(featured
                   + chips("news", [(k, L(v)) for k, v in NEWS_CATS.items()], t("Tất cả", "All"))
                   + '<div class="grid-3" data-filter-items="news">' + "".join(article_card(a) for a in ARTICLES[1:]) + "</div>"
                   + note(t("Bài viết là nội dung mẫu.", "Articles are sample content.")))
    body = hero + grid + cta_band()
    return page(t("Tin tức &amp; DFM Insights", "News &amp; DFM Insights"),
                t("Tin tức SMCTech và kiến thức DFM về gia công kim loại tấm, khung máy, xử lý bề mặt.",
                  "SMCTech news and DFM insights on sheet metal, machine frames and surface treatment."), "news", body)


def render_blocks(blocks):
    out = []
    for kind, content in blocks:
        c = L(content)
        if kind == "ul":
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in c) + "</ul>")
        else:
            out.append(f"<{kind}>{c}</{kind}>")
    return "".join(out)


def make_article(a):
    def render():
        title = L(a["title"])
        header = f'''<section class="article-hero"><div class="container article-hero__inner">
  {E.breadcrumb([(t("Tin tức", "News"), "news"), (title, None)])}
  <p class="article__meta"><span class="article__cat">{L(NEWS_CATS[a["cat"]])}</span><time datetime="{a["date"]}">·&nbsp; {fmt_date(a["date"])}</time></p>
  <h1 class="article-hero__title">{title}</h1>
  <p class="article-hero__lead">{L(a["excerpt"])}</p>
</div></section>'''
        related = [o for o in ARTICLES if o is not a][:3]
        rel_links = "".join(f'<a class="aside-card__link" href="{u(o["key"])}">{L(o["title"])}</a>' for o in related)
        main = f'''<section class="section section--article"><div class="container layout-aside">
  <article class="layout-aside__main">
    <img class="article-cover" src="{img(a["img"])}" alt="">
    <div class="prose">{render_blocks(a["body"])}</div>
    {note(t("Bài viết là nội dung mẫu.", "This article is sample content."))}
    <p class="article-back">{link_arrow(t("Tất cả bài viết", "All articles"), u("news"))}</p>
  </article>
  <aside class="layout-aside__side">
    <div class="aside-card"><h3>{t("Bài viết liên quan", "Related articles")}</h3>{rel_links}</div>
    {aside_cta()}
  </aside>
</div></section>'''
        body = header + main + cta_band()
        return page(title, L(a["excerpt"]), "news", body)
    return render


for _a in ARTICLES:
    add_route(_a["key"], f'vi/tin-tuc/{_a["slug"][0]}/', f'en/news/{_a["slug"][1]}/', make_article(_a))


# ============================================================= 08 CONTACT

@route("contact", "vi/lien-he/", "en/contact/")
def contact():
    hero = page_hero(t("LIÊN HỆ", "CONTACT"), t("Liên hệ SMCTech", "Get in touch"),
                     t("Kỹ sư SMCTech sẵn sàng tư vấn giải pháp gia công cho dự án của bạn.",
                       "SMCTech engineers are ready to advise on manufacturing for your project."),
                     [(t("Liên hệ", "Contact"), None)])
    cards = f'''<div class="contact-cards">
  <a class="contact-card" href="{PHONE_HREF}"><span class="contact-card__label">Hotline</span><strong>{PHONE}</strong></a>
  <a class="contact-card" href="mailto:{EMAIL}"><span class="contact-card__label">Email</span><strong>{EMAIL}</strong></a>
  <div class="contact-card"><span class="contact-card__label">{t("Nhà máy", "Factory")}</span><strong>{t("Nhà xưởng số 3, KCN Bá Thiện – Khu 1, Bình Nguyên, Phú Thọ", "Factory No.3, Ba Thien IP – Section 1, Binh Nguyen, Phu Tho, Viet Nam")}</strong></div>
</div>'''
    info = section(heading(t("THÔNG TIN LIÊN HỆ", "CONTACT DETAILS"), t("Thông tin &amp; bản đồ", "Details &amp; map")) + cards
                   + f'<div class="map map--wide"><iframe title="{t("Bản đồ KCN Bá Thiện", "Map of Ba Thien IP")}" src="https://www.google.com/maps?q=KCN+B%C3%A1+Thi%E1%BB%87n+B%C3%ACnh+Xuy%C3%AAn&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>')
    inner = (row(field(t("Họ và tên", "Full name"), "name", "text", t("Nguyễn Văn A", "Your name"), True, "name"),
                 field(t("Công ty", "Company"), "company", "text", t("Tên công ty", "Company name"), False, "organization"))
             + row(field("Email", "email", "email", t("email@congty.com", "name@company.com"), True, "email"),
                   field(t("Số điện thoại", "Phone"), "phone", "tel", "", False, "tel"))
             + select_field(t("Chủ đề", "Topic"), "topic", [t("Yêu cầu báo giá", "Quote request"), t("Tư vấn kỹ thuật / DFM", "Engineering / DFM advice"),
                                                           t("Thăm nhà máy", "Factory visit"), t("Hợp tác", "Partnership"), t("Khác", "Other")])
             + field(t("Nội dung", "Message"), "message", "textarea", t("Bạn cần SMCTech hỗ trợ gì?", "How can SMCTech help?"), True))
    form = form_wrap(inner, t("Gửi liên hệ", "Send message"))
    form_sec = f'''<section class="section section--gray"><div class="container split split--center">
  <div class="split__text">{heading(t("FORM LIÊN HỆ", "CONTACT FORM"), t("Gửi lời nhắn cho chúng tôi", "Send us a message"),
                                     t("Cần báo giá kèm bản vẽ? Hãy dùng form Yêu cầu báo giá để đính kèm file.", "Need a quote with drawings? Use the Request a quote form to attach files."))}
    {btn(t("Yêu cầu báo giá", "Request a quote"), u("rfq"), "outline-light")}</div>
  <div class="split__media">{form}</div>
</div></section>'''
    body = hero + info + form_sec
    return page(t("Liên hệ", "Contact"),
                t("Liên hệ SMCTech: hotline (+84) 868 208 111, email hello@cnctech.vn, nhà máy KCN Bá Thiện, Phú Thọ.",
                  "Contact SMCTech: hotline (+84) 868 208 111, email hello@cnctech.vn, Ba Thien IP factory, Phu Tho."), "contact", body)


# ================================================================= 09 RFQ

@route("rfq", "vi/bao-gia/", "en/request-a-quote/")
def rfq():
    hero = page_hero(t("YÊU CẦU BÁO GIÁ", "REQUEST A QUOTE"), t("Có bản vẽ? Gửi ngay để nhận báo giá nhanh.", "Have a drawing? Send it for a fast quote."),
                     t("Hỗ trợ file STEP, IGES, DWG, DXF, PDF. Kỹ sư SMCTech sẽ phản hồi kèm góp ý DFM nếu cần.",
                       "We accept STEP, IGES, DWG, DXF and PDF files. SMCTech engineers will reply with DFM feedback where needed."),
                     [(t("Yêu cầu báo giá", "Request a quote"), None)])
    inner = (row(field(t("Họ và tên", "Full name"), "name", "text", t("Nguyễn Văn A", "Your name"), True, "name"),
                 field(t("Công ty", "Company"), "company", "text", t("Tên công ty", "Company name"), True, "organization"))
             + row(field("Email", "email", "email", t("email@congty.com", "name@company.com"), True, "email"),
                   field(t("Số điện thoại", "Phone"), "phone", "tel", "", False, "tel"))
             + row(select_field(t("Dịch vụ", "Service"), "service", [s["name"] for s in SERVICES] + [t("Nhiều dịch vụ", "Multiple services")]),
                   field(t("Số lượng", "Quantity"), "quantity", "text", t("VD: 50 – 500 chiếc", "e.g. 50 – 500 pcs")))
             + row(field(t("Vật liệu &amp; độ dày", "Material &amp; thickness"), "material", "text", t("VD: SPCC 1,5 mm", "e.g. SPCC 1.5 mm")),
                   field(t("Xử lý bề mặt", "Finish"), "finish", "text", t("VD: Sơn tĩnh điện RAL 7035", "e.g. Powder coat RAL 7035")))
             + field(t("Ngày cần hàng", "Required date"), "deadline", "date")
             + field(t("Mô tả yêu cầu", "Project details"), "message", "textarea",
                     t("Dung sai quan trọng, tần suất đặt hàng, yêu cầu đóng gói...", "Critical tolerances, order frequency, packing requirements..."))
             + upload_box())
    form = form_wrap(inner, t("Gửi yêu cầu báo giá", "Send quote request"), "rfq-thanks")
    main = f'''<section class="section section--gray"><div class="container layout-aside">
  <div class="layout-aside__main">{form}</div>
  <aside class="layout-aside__side">
    <div class="aside-card"><h3>{t("Quy trình báo giá", "How quoting works")}</h3>
      <ol class="mini-steps">
        <li><strong>{t("Gửi bản vẽ", "Send drawings")}</strong><span>{t("File 3D, 2D và yêu cầu kỹ thuật.", "3D, 2D files and requirements.")}</span></li>
        <li><strong>{t("Review DFM", "DFM review")}</strong><span>{t("Kỹ sư kiểm tra và góp ý tối ưu.", "Engineers check and suggest improvements.")}</span></li>
        <li><strong>{t("Nhận báo giá", "Get your quote")}</strong><span>{t("Báo giá chi tiết và tiến độ dự kiến.", "Detailed price and expected lead time.")}</span></li>
      </ol>
    </div>
    <div class="aside-card"><h3>{t("Liên hệ trực tiếp", "Contact directly")}</h3>
      <a class="aside-card__link" href="{PHONE_HREF}">Hotline {PHONE}</a>
      <a class="aside-card__link" href="mailto:{EMAIL}">{EMAIL}</a></div>
    <div class="aside-card"><h3>{t("Mẹo chuẩn bị hồ sơ", "Preparation tips")}</h3>
      {link_arrow(t("Chuẩn bị bản vẽ để nhận báo giá nhanh", "Preparing drawings for a fast quote"), u("art-rfq"))}</div>
  </aside>
</div></section>'''
    body = hero + main
    return page(t("Yêu cầu báo giá", "Request a quote"),
                t("Gửi bản vẽ STEP, IGES, DWG, DXF, PDF để nhận báo giá gia công kim loại tấm từ SMCTech.",
                  "Send STEP, IGES, DWG, DXF or PDF drawings for a sheet metal quote from SMCTech."), "", body)


@route("rfq-thanks", "vi/bao-gia/cam-on/", "en/request-a-quote/thank-you/")
def rfq_thanks():
    body = f'''<section class="section center-block"><div class="container">
  <span class="center-block__icon" aria-hidden="true">✓</span>
  <h1 class="center-block__title">{t("Cảm ơn bạn đã gửi yêu cầu!", "Thank you for your request!")}</h1>
  <p class="center-block__lead">{t("Kỹ sư SMCTech đã nhận được thông tin và sẽ liên hệ với bạn sớm nhất. Nếu cần gấp, vui lòng gọi hotline.", "SMCTech engineers have received your details and will be in touch shortly. For urgent requests, please call our hotline.")}</p>
  <div class="hero__actions center-block__actions">
    {btn(t("Về trang chủ", "Back to home"), u("home"))}
    <a href="{PHONE_HREF}" class="btn btn--outline-light">Hotline {PHONE}</a>
  </div>
  <div class="center-block__next">
    <h2>{t("Trong lúc chờ, bạn có thể", "While you wait")}</h2>
    <div class="grid-3">
      <a class="next-card" href="{u("capability")}"><strong>{t("Xem năng lực thiết bị", "See our equipment")}</strong>{arrow("")}</a>
      <a class="next-card" href="{u("projects")}"><strong>{t("Xem dự án tiêu biểu", "Browse projects")}</strong>{arrow("")}</a>
      <a class="next-card" href="{u("news")}"><strong>{t("Đọc DFM Insights", "Read DFM Insights")}</strong>{arrow("")}</a>
    </div>
  </div>
</div></section>'''
    return page(t("Cảm ơn bạn", "Thank you"), t("SMCTech đã nhận yêu cầu báo giá của bạn.", "SMCTech has received your quote request."), "", body)


# ================================================================ 10 OTHER

@route("search", "vi/tim-kiem/", "en/search/")
def search():
    hero = page_hero(t("TÌM KIẾM", "SEARCH"), t("Kết quả tìm kiếm", "Search results"), None, [(t("Tìm kiếm", "Search"), None)])
    form = f'''<form class="search-box" id="searchForm" role="search" action="">
  <input type="search" name="q" id="searchInput" placeholder="{t("Nhập từ khóa: laser, khung máy, anode...", "Search: laser, machine frame, anodizing...")}" aria-label="{t("Từ khóa", "Keyword")}">
  <button type="submit" class="btn btn--primary">{t("Tìm", "Search")}</button>
</form>
<p class="search-count" id="searchCount" data-empty="{t("Không tìm thấy kết quả phù hợp.", "No matching results.")}" data-found="{t("kết quả cho", "results for")}" data-hint="{t("Nhập từ khóa để tìm trong toàn bộ website.", "Enter a keyword to search the whole site.")}"></p>
<ul class="search-results" id="searchResults"></ul>'''
    # chỉ mục được build.py điền vào sau khi render xong mọi trang
    body = hero + section(form + "<!--SEARCH_INDEX-->")
    return page(t("Tìm kiếm", "Search"), t("Tìm kiếm trên website SMCTech.", "Search the SMCTech website."), "", body)


def legal_page(title, crumb, blocks, desc):
    hero = page_hero(t("PHÁP LÝ", "LEGAL"), title, t("Cập nhật lần cuối: 14/12/2026", "Last updated: Dec 14, 2026"), [(crumb, None)])
    content = section(f'<div class="prose prose--narrow">{render_blocks(blocks)}'
                      f'{note(t("Nội dung tham khảo – cần bộ phận pháp chế của khách hàng rà soát trước khi công bố.", "Reference text – to be reviewed by the client legal team before publishing."))}</div>')
    return page(title, desc, "", hero + content)


@route("privacy", "vi/chinh-sach-bao-mat/", "en/privacy-policy/")
def privacy():
    blocks = [
        ("p", ("SMCTech tôn trọng quyền riêng tư của khách hàng. Chính sách này mô tả cách chúng tôi thu thập, sử dụng và bảo vệ thông tin bạn cung cấp qua website.",
               "SMCTech respects your privacy. This policy explains how we collect, use and protect the information you provide through this website.")),
        ("h2", ("1. Thông tin chúng tôi thu thập", "1. Information we collect")),
        ("ul", (["Họ tên, công ty, email, số điện thoại bạn nhập vào form.", "Bản vẽ và tài liệu kỹ thuật bạn gửi kèm yêu cầu báo giá.", "Dữ liệu truy cập cơ bản (trình duyệt, thời gian truy cập)."],
                ["Name, company, email and phone number entered in our forms.", "Drawings and technical documents attached to quote requests.", "Basic access data (browser, time of visit)."])),
        ("h2", ("2. Mục đích sử dụng", "2. How we use it")),
        ("p", ("Thông tin được dùng để phản hồi yêu cầu, báo giá, gửi tài liệu và cải thiện dịch vụ. SMCTech không bán thông tin cho bên thứ ba.",
               "We use your information to respond to enquiries, prepare quotes, send documents and improve our services. SMCTech does not sell your information to third parties.")),
        ("h2", ("3. Bảo mật bản vẽ kỹ thuật", "3. Confidentiality of drawings")),
        ("p", ("Bản vẽ và tài liệu kỹ thuật của khách hàng chỉ được sử dụng cho mục đích báo giá và sản xuất, được bảo mật theo thỏa thuận giữa hai bên.",
               "Customer drawings and technical documents are used only for quoting and production, and are kept confidential under the agreement between both parties.")),
        ("h2", ("4. Quyền của bạn", "4. Your rights")),
        ("p", (f"Bạn có thể yêu cầu xem, chỉnh sửa hoặc xóa thông tin cá nhân bằng cách liên hệ {EMAIL}.",
               f"You may ask to access, correct or delete your personal information by contacting {EMAIL}.")),
    ]
    return legal_page(t("Chính sách bảo mật", "Privacy Policy"), t("Chính sách bảo mật", "Privacy Policy"), blocks,
                      t("Chính sách bảo mật thông tin khách hàng của SMCTech.", "SMCTech's privacy policy."))


@route("terms", "vi/dieu-khoan-su-dung/", "en/terms-of-use/")
def terms():
    blocks = [
        ("p", ("Khi truy cập website SMCTech, bạn đồng ý với các điều khoản dưới đây.",
               "By using the SMCTech website you agree to the terms below.")),
        ("h2", ("1. Nội dung website", "1. Website content")),
        ("p", ("Thông tin trên website mang tính giới thiệu. Thông số kỹ thuật, tiến độ và giá cụ thể được xác nhận trong báo giá chính thức.",
               "Website content is for general information. Specifications, lead times and prices are confirmed in our formal quotations.")),
        ("h2", ("2. Sở hữu trí tuệ", "2. Intellectual property")),
        ("p", ("Hình ảnh, logo và nội dung thuộc quyền sở hữu của SMCTech hoặc đối tác, không được sao chép khi chưa có sự đồng ý.",
               "Images, logos and content belong to SMCTech or its partners and may not be copied without permission.")),
        ("h2", ("3. Giới hạn trách nhiệm", "3. Limitation of liability")),
        ("p", ("SMCTech không chịu trách nhiệm cho thiệt hại phát sinh từ việc sử dụng thông tin trên website mà chưa có xác nhận chính thức.",
               "SMCTech is not liable for losses arising from use of website information without formal confirmation.")),
        ("h2", ("4. Liên hệ", "4. Contact")),
        ("p", (f"Mọi thắc mắc vui lòng liên hệ {EMAIL} hoặc hotline {PHONE}.",
               f"For any questions please contact {EMAIL} or call {PHONE}.")),
    ]
    return legal_page(t("Điều khoản sử dụng", "Terms of use"), t("Điều khoản sử dụng", "Terms of use"), blocks,
                      t("Điều khoản sử dụng website SMCTech.", "Terms of use for the SMCTech website."))


@route("faq", "vi/faq/", "en/faq/")
def faq_page():
    hero = page_hero("FAQ", t("Câu hỏi thường gặp", "Frequently asked questions"),
                     t("Giải đáp nhanh về báo giá, gia công và giao hàng.", "Quick answers about quoting, manufacturing and delivery."),
                     [("FAQ", None)])
    groups = [
        (t("Báo giá", "Quoting"), [
            (t("Tôi cần gửi file gì để nhận báo giá?", "What files do I need to send?"),
             t("File 3D (STEP/IGES) kèm bản vẽ 2D (PDF/DWG) có dung sai, vật liệu, số lượng và yêu cầu bề mặt.", "A 3D file (STEP/IGES) plus a 2D drawing (PDF/DWG) with tolerances, material, quantity and finish.")),
            (t("Bao lâu tôi nhận được báo giá?", "How quickly will I get a quote?"),
             t("Kỹ sư SMCTech phản hồi sớm nhất có thể; chi tiết phức tạp có thể cần thêm thời gian review DFM.", "Our engineers reply as soon as possible; complex parts may need extra DFM review time.")),
            (t("Bản vẽ của tôi có được bảo mật không?", "Will my drawings be kept confidential?"),
             t("Có. Bản vẽ chỉ dùng cho báo giá và sản xuất, có thể ký NDA theo yêu cầu.", "Yes. Drawings are used only for quoting and production, and we can sign an NDA on request.")),
        ]),
        (t("Gia công", "Manufacturing"), [
            (t("SMCTech có nhận đơn hàng số lượng nhỏ không?", "Do you accept small orders?"),
             t("Có, từ mẫu thử đến hàng loạt.", "Yes, from prototypes to volume production.")),
            (t("Lead time gia công là bao lâu?", "What is the production lead time?"),
             t("Thông thường 1–3 ngày cho công đoạn gia công, tùy độ phức tạp và số lượng.", "Typically 1–3 days for fabrication, depending on complexity and quantity.")),
            (t("SMCTech gia công những vật liệu nào?", "Which materials do you work with?"),
             t("Thép SPCC/SECC, thép mạ kẽm, inox SUS304/316, nhôm AL5052/6061.", "SPCC/SECC steel, galvanized steel, SUS304/316 stainless, AL5052/6061 aluminium.")),
        ]),
        (t("Chất lượng &amp; giao hàng", "Quality &amp; delivery"), [
            (t("SMCTech có chứng chỉ chất lượng nào?", "Which quality certifications do you hold?"),
             t("Hệ thống quản lý chất lượng đạt ISO 9001:2015.", "Our quality management system is certified to ISO 9001:2015.")),
            (t("Tôi có thể thăm nhà máy không?", "Can I visit the factory?"),
             t("Có. Vui lòng đặt lịch qua trang Liên hệ.", "Yes. Please book a visit through the Contact page.")),
        ]),
    ]
    content = "".join(f'<div class="faq-group"><h2 class="block-title">{g}</h2>{faq(items)}</div>' for g, items in groups)
    main = section(f'<div class="prose--narrow">{content}</div>'
                   + f'<p class="section__more">{t("Chưa tìm thấy câu trả lời?", "Still have questions?")} {link_arrow(t("Liên hệ với chúng tôi", "Contact us"), u("contact"))}</p>')
    return page(t("Câu hỏi thường gặp", "FAQ"), t("Câu hỏi thường gặp về báo giá, gia công và giao hàng tại SMCTech.",
                                                  "FAQs about quoting, manufacturing and delivery at SMCTech."), "", hero + main + cta_band())
