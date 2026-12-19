# Gọi món tại nhà hàng, phiên bản hoạt hình 60 giây

Video `restaurant-english-011-60s.mp4` dài 60 giây, khung dọc 1080×1920, 30 fps, âm thanh AAC. Phong cách theo mẫu 011, có 11 cảnh và chuyển động SVG tính từ thời gian.

Nội dung gồm vào nhà hàng, xin bàn, xin thực đơn, gọi món, gọi nước, nhận món, cảm ơn, ghép mẫu câu và luyện nói. Khoảng 53,25–57 giây không có lời đọc để người xem trả lời. Có nhạc gảy tự tạo nhẹ, hiệu ứng chuyển giấy, chuông và nước rót.

Bản 30 giây được giữ trong thư mục bên cạnh. Toàn bộ file bản này nằm trong `jobs/`, được Git bỏ qua.

## Các nguồn dựng

- `lesson.py` và `lesson.json` chứa kịch bản cùng thời gian các cảnh.
- `cues.json` chứa các lượt đọc và thời gian phát.
- `frame.html` chứa bố cục trang.
- `scene/design.js` chứa hình vẽ, chuyển động khớp tay chân, chuyển cảnh và hoạt động theo từng thời điểm.
- `build.py` ghép các nguồn thành `scene/index.html`.
- `narrate.py` dùng cache MP3 để ghép lời đọc thành WAV. Chỉ cần dịch vụ giọng đọc khi có câu mới.
- `audio.py` thêm nhạc gảy nguyên bản và hiệu ứng. Các bản 30 giây cũ không bị thay đổi.
- `check.mjs` kiểm tra 13 thời điểm không có lỗi script hoặc phụ đề chồng nhau.
- `validation.json` ghi lại các kết quả kiểm tra của file MP4 cuối.

## Dựng lại

Chạy từ `/workspace/lumreels` với môi trường Node và Chromium hiện có. Cần quyền khởi chạy Chromium bằng native sandbox.

```sh
python3 jobs/english-restaurant-011-60s/build.py
python3 jobs/english-restaurant-011-60s/audio.py
HYPERFRAMES_BROWSER_PATH=/usr/bin/chromium node engine/render.mjs jobs/english-restaurant-011-60s/scene -o jobs/english-restaurant-011-60s/restaurant-english-011-60s.mp4 --audio jobs/english-restaurant-011-60s/audio.wav --quality delivery
```

Engine có cảnh báo lint về đăng ký GSAP trong runtime dùng chung. File MP4 đã được giải mã để kiểm tra hình, thời lượng và độ khớp âm thanh.
