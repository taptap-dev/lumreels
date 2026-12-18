# Thử nghiệm VieNeu-TTS

Thư mục này lưu mã và các mẫu giọng đã tạo khi thử VieNeu-TTS. `25-giong/` chứa 25 giọng đọc cùng một đoạn Việt–Anh; `quoc-tuan/` chứa ba mẫu riêng của giọng Quốc Tuấn. Tệp ZIP là bản đóng gói 25 giọng.

Tạo lại môi trường với Python 3.12 và [uv](https://docs.astral.sh/uv/):

```bash
cd vieneu-test
uv venv --python 3.12
uv pip install -r requirements.txt
HF_HOME="$PWD/huggingface" NUMBA_CACHE_DIR="$PWD/numba" .venv/bin/python tao-mau.py
```

Lần đầu chạy cần mạng để tải model. Script giữ nguyên các mẫu đã có; xóa hoặc đổi tên mẫu cần tạo lại trước khi chạy. Môi trường ảo và model tải về không được commit. `tokenizers` được khóa ở bản 0.22.2 vì bản 1.0.0 gây lỗi với phiên bản VieNeu đã thử.
