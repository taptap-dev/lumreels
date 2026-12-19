# Bộ cảnh dùng lại cho template 166

Bộ này lấy bố cục, màu, cỡ chữ, icon và chuyển động của bài 2. Nó tạo cảnh HTML từ timeline, và tự trộn **preset âm thanh 166 đã duyệt ở bài 13** khi có `--audio` lời đọc sạch. Nó không tự tạo TTS hay biến văn xuôi thành timeline. Chỉ chọn mã 166 trong giao diện vẫn dùng guidance; để áp đúng bố cục và preset, làm theo luồng dựng dưới đây.

## Tạo và xem mẫu

Chạy từ thư mục gốc LumReels (chọn đường dẫn đầu ra mới; builder từ chối ghi đè):

```sh
node templates/scenes/166/build.mjs templates/scenes/166/example.json jobs/demo-166/scene/index.html
node engine/preview.mjs jobs/demo-166/scene --frame 3.6 -o jobs/demo-166/preview.jpg
```

Dựng video mới với preset (đầu vào WAV/MP3 chỉ có lời, chưa chèn hiệu ứng):

```sh
node templates/scenes/166/build.mjs timeline.json jobs/bai-moi-166/scene/index.html --audio clean-voice.wav
node engine/render.mjs jobs/bai-moi-166/scene -o jobs/bai-moi-166/out.mp4 --audio jobs/bai-moi-166/scene/audio-166.wav
```

Preset chỉ thuộc thư mục 166, không đổi mixer hay mặc định template khác. Đầu ra `audio-166.wav.cues.json` lưu thời gian, loại tiếng và mức âm để kiểm tra. Luôn trộn lại từ lời sạch, không trộn đè lên bản đã có hiệu ứng. Audio phải đủ đến cuối timeline; phần đệm cuối được làm tròn theo khung hình. Các mốc phải tính từ thời lượng giọng và khoảng nghỉ thực tế. Không đổi mốc hình mà giữ nguyên audio cũ. Các câu Việt và Anh có thể tổng hợp riêng bằng VieNeu và Kokoro rồi ghép đúng timeline.

Nếu đã có HTML và chỉ cần âm thanh: `node templates/scenes/166/audio.mjs timeline.json clean-voice.wav new-audio.wav`. Công cụ từ chối ghi đè đầu ra.

## Preset âm thanh và vị trí chèn

- `section`: SoundJay Button 3, cắt khoảng lặng, khoảng 0,16 giây. Đặt `"cue":"section"` ở **dòng đầu group bắt đầu chủ đề mới**, không đánh dấu mọi câu hay mọi lượt nói. Không phát hiệu ứng chuyển phần ở giây 0 khi mở video, kể cả timeline cũ có `cue:section` ở đầu. Nhãn `ÔN TẬP` ở các phần sau tự có tiếng này.
- `question`: tiếng câu hỏi 0,16 giây. `kind:practice` và nhãn `LUYỆN TẬP` tự có; có thể đặt `"cue":"question"` cho nhãn khác. Chỉ chèn khi câu hỏi hiện, không chèn mỗi số đếm ngược.
- `answer`: ding 0,22 giây ở đầu đáp án. Nhãn `ĐÁP ÁN` hoặc group lesson ngay sau practice có pause được nhận tự động; nhãn tùy chỉnh dùng `"cue":"answer"`.
- `kind:recap`: tiếng chạm 0,075 giây theo mốc `a` của từng thẻ câu Anh; không phát lại các thẻ cũ.
- `kind:follow`: ring 0,24 giây ở **đầu group + 1 giây**, dùng cùng thời gian với nút Theo dõi trong scene. Group quá ngắn chưa hiện nút thì không phát.
- `"cue":"none"` ở đầu group tắt tiếng cho group đó. Các giá trị cue phải đúng danh sách trên. Không dùng tiếng mô tả hành động, không suy chuyển chủ đề chỉ từ việc đổi vai BẠN/NHÂN VIÊN.
- Âm lượng bám RMS giọng gần mốc (thấp hơn khoảng 4 dB), có giới hạn đỉnh hiệu ứng; không tăng lời đọc, không normalize toàn bài. Mix lỗi nếu có clipping thay vì âm thầm xuất file vỡ tiếng.

Button 3 được lưu cache cục bộ `.audio-cache/`, loại khỏi Git; máy mới tải đúng mẫu từ SoundJay và kiểm tra SHA-256, cần `curl` và `ffmpeg`. [Điều khoản SoundJay](https://www.soundjay.com/tos.html): dùng trong dự án/video theo điều khoản của họ; không phát hành lại file hiệu ứng riêng như tài sản MIT. Các tiếng question/card/answer/follow được tổng hợp trong `audio.mjs` từ bộ đã duyệt.

## Định dạng timeline

Xem [example.json](example.json). Mỗi phần tử mô tả một đoạn liên tục:

- `a`, `b`: thời gian bắt đầu/kết thúc tính bằng giây; phần tử đầu bắt đầu từ 0, phần sau nối ngay phần trước, `b > a`.
- `group`: ID mục; các đoạn cùng mục phải liền nhau. `label`, `icon` và `kind` phải giống nhau trong cùng mục; icon và nhãn được giữ xuyên suốt.
- `label`: tiêu đề mục. `icon`: `plane`, `checkin`, `passport`, `hand`, `gate`, `clock`, `check` hoặc `question`.
- `cue`: tùy chọn, chỉ ở dòng đầu group: `section`, `question`, `answer`, `none`. Dùng `section` cho chuyển chủ đề theo ý nghĩa kịch bản; đây không phải mốc thời gian cố định của bài 13.
- `kind`: `lesson` (mặc định), `recap`, `practice` hoặc `follow`. Với `recap`/`follow`, `heading` tùy chọn và phải nhất quán trong nhóm. Các tên nhóm cũ của bài 2 `on`, `luyen`, `ket` được hiểu tương ứng là `recap`, `practice`, `follow`.
- `lang`: `vi`, `en` hoặc `pause`; `text`: nội dung lời đọc, có thể rỗng cho `pause`; `meaning`: bản dịch hoặc ghi chú tiếng Việt được hiện trên khung.

Trong `lesson`, câu Anh gần nhất được giữ khi đoạn Việt kế tiếp thêm ghi chú. Với `recap`, các câu Anh xuất hiện và được giữ lần lượt. `practice` hiển thị đếm ngược theo thời lượng thực tế của đoạn `pause`; đáp án nên là mục `lesson` riêng tiếp theo. `follow` hiển thị lời kết và nút Theo dõi.

Kịch bản dài hoặc câu dài có thể tràn khung; tách đoạn và xem các khung trước khi xuất. Các hiệu ứng chỉ bắt đầu theo mốc từng phần tử, không chạy lại khi thêm phần tử mới. Kiểm thử seek và tính ổn định bằng `node test/template-166-check.mjs` (cần Chromium, hoặc đặt `HYPERFRAMES_BROWSER_PATH`). Kiểm tra mốc tiếng theo thời lượng mới, không phát lúc đổi vai, đồng bộ nút follow, mức âm và giữ lời sạch bằng `node test/template-166-audio-check.mjs` (cần ffmpeg/ffprobe; cache Button 3 được tải lần đầu nếu chưa có).
