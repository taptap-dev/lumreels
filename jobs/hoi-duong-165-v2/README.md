# Dựng lại video hỏi đường theo mẫu 165

Video `hoi-duong-165-v2.mp4` là bản đã xuất. Thư mục này chứa cảnh HTML/SVG, dữ liệu cảnh, mã tạo nhạc và lệnh dựng lại. Kịch bản, mã ghép lời và các đoạn MP3 giọng đọc nằm tại `jobs/hoi-duong-165/`.

Cần Node.js và các dependency của dự án (`npm install`), Python 3, FFmpeg/FFprobe và Chromium như trong hướng dẫn LumReels. Từ thư mục gốc dự án chạy:

```sh
python3 jobs/hoi-duong-165-v2/rebuild.py
```

Lệnh ghép các MP3 thành lời đọc, tạo nhạc gốc, trộn âm thanh rồi render cảnh 90 giây ra `jobs/hoi-duong-165-v2/rebuild-output.mp4`. File MP4 mẫu đã lưu không bị ghi đè. Có thể chọn đường dẫn bằng `--output /duong/dan/video.mp4`, chất lượng bằng `--quality draft|looks|delivery` và đặt `HYPERFRAMES_BROWSER_PATH` trỏ tới Chromium khi engine không tự tìm thấy.

Bản dựng sử dụng các MP3 có sẵn nên không cần kết nối dịch vụ TTS. Muốn tạo lại một đoạn thì cài `edge-tts`, xóa hoặc đổi tên MP3 tương ứng và chạy `python3 jobs/hoi-duong-165/voice.py`; việc gọi edge-tts cần mạng. Tiếng Việt dùng `vi-VN-HoaiMyNeural`, tiếng Anh dùng `en-US-AriaNeural`. Thời điểm hiện câu trong `scene/data.js` được căn theo các MP3 hiện tại: nếu thay lời hoặc giọng, cần chỉnh lại thời điểm và kiểm tra các cảnh trước khi xuất.

Engine tự tạo `scene/lib/` từ các thư viện đi kèm dự án khi render. WAV, thư viện sinh ra, ảnh kiểm tra và video xuất lại là file trung gian, không nằm trong bộ source này. Phần code cảnh là một video cụ thể; hướng dẫn mẫu 165 trong `templates/guidance/165.md` dùng cho các job nội dung khác.
