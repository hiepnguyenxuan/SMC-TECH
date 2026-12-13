# SMCTech – Website

Website giới thiệu SMCTech: gia công kim loại tấm & cơ khí chính xác B2B.
HTML/CSS/JS thuần, song ngữ tách riêng **Tiếng Việt (`/vi/`)** và **English (`/en/`)**.
Trang chủ theo thiết kế Figma "SMC TECH Ai" (02 · Trang chủ); các trang con dựng theo sitemap v1.0
và dùng chung hệ thiết kế của trang chủ (Figma chưa có thiết kế trang con).

## Cấu trúc

```
index.html            Chuyển hướng tới /vi/ hoặc /en/ (theo lựa chọn đã lưu / ngôn ngữ trình duyệt)
404.html              Trang 404 (song ngữ)
vi/ , en/             Trang đã sinh – KHÔNG sửa tay, sửa trong tools/ rồi build lại
css/style.css         Toàn bộ style (design tokens ở :root)
js/main.js            Menu, form, upload bản vẽ, bộ lọc, tìm kiếm
assets/img/           Ảnh, logo
tools/                Bộ sinh trang (Python 3, không cần thư viện ngoài)
  engine.py           Layout, header/footer, component dùng chung
  content_data.py     Dữ liệu song ngữ: dịch vụ, ngành, thiết bị, dự án, bài viết, tài liệu
  pages_main.py       Trang chủ, Giới thiệu, Dịch vụ, Ngành phục vụ
  pages_more.py       Năng lực, Dự án, Tài liệu, Tin tức, Liên hệ, RFQ, Khác
  build.py            Sinh toàn bộ trang + chỉ mục tìm kiếm
```

## Sửa nội dung và build

Mỗi chuỗi viết một lần dạng `t("Tiếng Việt", "English")` hoặc cặp `("VI", "EN")` trong `content_data.py`.

```bash
python3 tools/build.py
```

## Danh sách trang (theo mã sitemap)

| Mã | Trang | VI | EN |
|---|---|---|---|
| 00 | Trang chủ | `/vi/` | `/en/` |
| 1.1–1.6 | Câu chuyện, Hệ sinh thái CNCTech, Nhà máy, Chứng chỉ, Khách hàng, Tuyển dụng | `/vi/gioi-thieu/…` | `/en/about/…` |
| 2.1–2.4 | Danh sách dịch vụ + 3 trang chi tiết | `/vi/dich-vu/…` | `/en/services/…` |
| 3.1–3.4 | Danh sách ngành + 3 trang chi tiết | `/vi/nganh/…` | `/en/industries/…` |
| 4.1–4.3 | Thiết bị, Xử lý bề mặt, Đo kiểm & QC | `/vi/nang-luc/…` | `/en/capabilities/…` |
| 5.1–5.3 | Danh sách dự án, 6 trang chi tiết, Thư viện | `/vi/du-an/…` | `/en/projects/…` |
| 6.1–6.2 | Danh sách tài liệu, Form nhận tài liệu | `/vi/tai-lieu/…` | `/en/downloads/…` |
| 7.1–7.2 | Danh sách tin, 6 bài chi tiết | `/vi/tin-tuc/…` | `/en/news/…` |
| 8 | Liên hệ (thông tin, bản đồ, form) | `/vi/lien-he/` | `/en/contact/` |
| 9.1–9.2 | Form RFQ, Trang cảm ơn | `/vi/bao-gia/…` | `/en/request-a-quote/…` |
| 10.1–10.5 | 404, Tìm kiếm, Chính sách bảo mật, FAQ, Điều khoản | `/404.html`, `/vi/…` | `/en/…` |

## Chạy thử

```bash
python3 -m http.server 8000
```

Mở http://localhost:8000/ . Trang 404 tự nhận đường dẫn gốc: `/SMC-TECH/` trên GitHub Pages, `/` trên Vercel hoặc tên miền riêng.

## Deploy

- GitHub Pages: nhánh `main`, thư mục gốc.
- Vercel: import repo, Framework Preset **Other**, không cần build command, Output Directory để mặc định (thư mục gốc).

## Còn cần làm

- Nối các form (RFQ, liên hệ, nhận tài liệu) với backend/email (xem `TODO` trong `js/main.js`).
- Thay nội dung mẫu: dự án, bài viết, vị trí tuyển dụng, mốc lịch sử, thiết bị đo kiểm, thành viên CNCTech.
- Khách hàng xác nhận thông số kỹ thuật, quyền dùng logo đối tác, nội dung pháp lý; cung cấp file PDF tài liệu và video nhà máy.
