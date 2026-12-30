# Series 8 video: Học đầu tư 4 tuần

Series video ngắn tiếng Việt cho người mới học đầu tư ở Úc. Mỗi video dài 2–3 phút, có một ý chính và ví dụ bằng AUD.

- **Phong cách:** hoạt hình 3D khối đồ chơi, khung ngang 16:9, Full HD, 30 khung/giây.
- **Lời giảng:** giọng AI Nam Minh, phụ đề sáng theo từng từ.
- **Lưu ý:** các con số là ví dụ giả định, không phải lời khuyên đầu tư.

## Tiến độ

| # | Chủ đề | Trạng thái |
|---|---|---|
| 1 | Cổ phiếu là gì | Có kịch bản, lời giảng và cảnh 3D. Chờ dựng bản đầy đủ và duyệt |
| 2 | Cách mua bán | Chưa làm |
| 3 | ETF | Chưa làm |
| 4 | Phí | Chưa làm. Cần đối chiếu số liệu với Moneysmart |
| 5 | Rủi ro khi danh mục giảm 30% | Chưa làm |
| 6 | Thuế ở Úc | Chưa làm. Cần đối chiếu số liệu với ATO |
| 7 | Danh mục giả định 10.000 AUD | Chưa làm |
| 8 | Kế hoạch đầu tư một trang | Chưa làm |

## Cấu trúc

- `video-1/kich-ban-video-1.md`: kịch bản, phép tính và nguồn. File này do `v1.py` tạo ra.
- `dung-phim/v1.py`: lời giảng từng cảnh, thu giọng và tạo kịch bản.
- `dung-phim/data.py`: ghép mốc thời gian từng từ vào `v1.data.json`.
- `dung-phim/kit.js`: nhân vật, quán cà phê, thành phố, tiền, máy quay.
- `dung-phim/v1.js`: chín cảnh của video 1.
- `dung-phim/main.js`: phụ đề, nhãn, thước giá.
- `dung-phim/render.cjs`, `full.sh`: xuất khung hình và ghép MP4.
- `dung-phim/sfx.py`: hiệu ứng tiếng và trộn âm thanh.
- `dung-phim/glitch.py`: tìm khung hình lỗi sau khi dựng.

## Dựng lại video 1

Cần Node.js, Python 3, ffmpeg và Playwright kèm Chromium. Chạy trong thư mục `dung-phim`:

```bash
npm install
pip install -r requirements.txt
python v1.py                # thu giọng; nếu báo thiếu đoạn thì chạy lại
python data.py v1           # cập nhật mốc thời gian
npm run build
python sfx.py               # trộn âm thanh
bash full.sh v1             # dựng v1.mp4, khoảng 12 phút trên máy 4 nhân
python glitch.py v1.mp4     # kiểm tra khung lỗi
```

File âm thanh và video không nằm trong repo vì tạo lại được. Giọng đọc lấy qua `edge-tts`, một công cụ không chính thức. Hãy kiểm tra điều khoản của Microsoft trước khi đăng video công khai.
