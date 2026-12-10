# SMCTech – Website

Website giới thiệu SMCTech: gia công kim loại tấm & cơ khí chính xác B2B.
Dựng bằng HTML/CSS/JS thuần theo thiết kế Figma "SMC TECH Ai" (trang 02 · Trang chủ, bản VI).

## Cấu trúc

```
index.html        Trang chủ
css/style.css     Toàn bộ style (design tokens ở :root)
js/main.js        Header sticky, menu mobile, upload bản vẽ, kiểm tra form RFQ
assets/img/       Ảnh, logo xuất từ Figma
```

## Chạy thử

Mở `index.html` trực tiếp trên trình duyệt, hoặc chạy server tĩnh:

```bash
python3 -m http.server 8000
```

## Còn cần làm

- Nối form RFQ với backend/email (xem `TODO` trong `js/main.js`).
- Bản tiếng Anh (EN) – đã có thiết kế trong Figma.
- Các trang con theo sitemap.
- Thay nội dung mẫu (dự án, bài viết) và xác nhận quyền dùng logo đối tác.
