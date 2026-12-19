# Bài học gọi món tại nhà hàng

Video 30 giây, 1080×1920, 30 fps. Dựng theo hướng dẫn mẫu 011 với nền vở, băng keo, thẻ giấy, nhân vật và minh họa món ăn bằng SVG.

`restaurant-english-011.mp4` là bản hoàn chỉnh có hai giọng đọc tiếng Anh và hiệu ứng giấy nhẹ. `restaurant-english-011.srt` là phụ đề Anh–Việt. Bản trước vẫn được giữ trong `../english-restaurant-30s/`.

`create.py` sinh cảnh và nội dung bài học trong `scene/index.html` và `lesson.json`. `audio.py` tạo hiệu ứng và ghép lời đọc đã có từ bản trước. Không cần gọi lại dịch vụ giọng đọc.

Chạy từ `/workspace/lumreels` để dựng lại

```sh
python3 jobs/english-restaurant-011/create.py
python3 jobs/english-restaurant-011/audio.py
HYPERFRAMES_BROWSER_PATH=/usr/bin/chromium node engine/render.mjs jobs/english-restaurant-011/scene -o jobs/english-restaurant-011/restaurant-english-011.mp4 --audio jobs/english-restaurant-011/audio.wav --quality delivery
```

Chromium cần quyền khởi chạy native sandbox. Toàn bộ kết quả nằm trong thư mục `jobs/` được Git bỏ qua.
