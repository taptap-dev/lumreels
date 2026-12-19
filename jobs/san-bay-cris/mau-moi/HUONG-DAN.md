# Mẫu bài học tình huống — bản Follow

Cảnh HyperFrames ở `scene/index.html`; ví dụ hiện dùng nội dung sân bay. Phần `scenes` chứa chữ, biểu tượng và mốc từng cảnh. Đổi nội dung và điều chỉnh timeline theo thời lượng audio khi dùng cho bài khác. Hàm `build` tạo bố cục và `render(t)` tính chuyển động theo thời gian.

Bản ví dụ dùng `loi-doc.wav`, gồm giọng VieNeu và Kokoro được tạo sẵn; lời kết được đổi sang lời nhắc theo dõi. Bài mới cần tạo lại audio, thay các mốc trong `scenes` và trong bảng `timing`, điều chỉnh `data-duration` và `VideoScene.define` cho khớp thời lượng mới.

Xuất từ thư mục LumReels:

```sh
HYPERFRAMES_BROWSER_PATH=/usr/bin/chromium node engine/render.mjs jobs/san-bay-cris/mau-moi/scene -o jobs/san-bay-cris/mau-moi/video.mp4 --audio jobs/san-bay-cris/mau-moi/loi-doc.wav
```

Mẫu cảnh này chưa được đăng ký vào danh mục chọn template của LumReels; đây là cảnh HTML có thể sửa và render lại.
