# Dựng phim "Bầu trời của mẹ"

Cần Python 3, ffmpeg, fluidsynth, fluid-soundfont-gm và:
`pip install opencv-python-headless numpy scipy skia-python mido`

1. Đặt 6 ảnh chụp màn hình vào `tranh-goc/` (không nằm trong repo), rồi chạy `python3 ext.py`
2. `python3 sprites.py`: tách nhân vật khỏi tranh gốc
3. `python3 music.py`: soạn nhạc và tiếng động vật, ra `mix.wav`
4. `bash r.sh`: dựng `film.mp4`
5. `python3 check.py`: dò khung nháy, khung đứng hình

- `eng.py`: uốn lưới, nét vẽ, hạt tuyết và cánh hoa, giấy
- `film.py`: 30 đoạn dựng của 23 cảnh. Xem thử một cảnh: `python3 film.py sheet a.png 22:8`

Tranh gốc của khongphaiech (Instagram). Cần tác giả đồng ý trước khi đăng công khai.
