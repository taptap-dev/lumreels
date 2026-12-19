# Bộ cảnh dùng lại cho template 166

Bộ này lấy bố cục, màu, cỡ chữ, icon và chuyển động của bài 2. Nó tạo một cảnh HTML hợp lệ cho HyperFrames từ timeline đã có thời gian; **không tự biến kịch bản văn xuôi thành timeline, không tự tạo TTS hay hiệu ứng âm thanh**. Mặc định LumReels chọn template 166 vẫn dùng guidance để AI viết cảnh; nó không tự gọi bộ dựng này. Để có bố cục ổn định, gọi builder theo các bước dưới đây.

## Tạo và xem mẫu

Chạy từ thư mục gốc LumReels (chọn đường dẫn đầu ra mới; builder từ chối ghi đè):

```sh
node templates/scenes/166/build.mjs templates/scenes/166/example.json jobs/demo-166/scene/index.html
node engine/preview.mjs jobs/demo-166/scene --frame 3.6 -o jobs/demo-166/preview.jpg
```

Có thể render video cùng một file WAV hoặc MP3 đã trộn lời và hiệu ứng, với âm thanh bắt đầu tại giây 0:

```sh
node engine/render.mjs jobs/demo-166/scene -o jobs/demo-166/out.mp4 --audio /duong-dan/loi-doc-va-hieu-ung.wav
```

Độ dài file audio phải đủ đến cuối cảnh; engine dùng `-shortest`. Các mốc phải được tính từ thời lượng giọng đã tạo và khoảng nghỉ thực tế. Không đổi mốc hình mà giữ nguyên audio cũ. Để render khi không có âm thanh, bỏ `--audio`; để có hiệu ứng chuyển mục, tạo và trộn hiệu ứng vào file audio trước. Các câu Việt và Anh có thể được tổng hợp riêng bằng VieNeu và Kokoro rồi ghép đúng timeline.

## Định dạng timeline

Xem [example.json](example.json). Mỗi phần tử mô tả một đoạn liên tục:

- `a`, `b`: thời gian bắt đầu/kết thúc tính bằng giây; phần tử đầu bắt đầu từ 0, phần sau nối ngay phần trước, `b > a`.
- `group`: ID mục; các đoạn cùng mục phải liền nhau. `label`, `icon` và `kind` phải giống nhau trong cùng mục; icon và nhãn được giữ xuyên suốt.
- `label`: tiêu đề mục. `icon`: `plane`, `checkin`, `passport`, `hand`, `gate`, `clock`, `check` hoặc `question`.
- `kind`: `lesson` (mặc định), `recap`, `practice` hoặc `follow`. Với `recap`/`follow`, `heading` tùy chọn và phải nhất quán trong nhóm. Các tên nhóm cũ của bài 2 `on`, `luyen`, `ket` được hiểu tương ứng là `recap`, `practice`, `follow`.
- `lang`: `vi`, `en` hoặc `pause`; `text`: nội dung lời đọc, có thể rỗng cho `pause`; `meaning`: bản dịch hoặc ghi chú tiếng Việt được hiện trên khung.

Trong `lesson`, câu Anh gần nhất được giữ khi đoạn Việt kế tiếp thêm ghi chú. Với `recap`, các câu Anh xuất hiện và được giữ lần lượt. `practice` hiển thị đếm ngược theo thời lượng thực tế của đoạn `pause`; đáp án nên là mục `lesson` riêng tiếp theo. `follow` hiển thị lời kết và nút Theo dõi.

Kịch bản dài hoặc câu dài có thể tràn khung; tách đoạn và xem các khung trước khi xuất. Các hiệu ứng chỉ bắt đầu theo mốc từng phần tử, không chạy lại khi thêm phần tử mới. Kiểm thử seek và tính ổn định bằng `node test/template-166-check.mjs` (cần Chromium, hoặc đặt `HYPERFRAMES_BROWSER_PATH`).
