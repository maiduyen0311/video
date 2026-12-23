# KHÁM PHÁ VUI: làm video trên máy khác

## 1. Lấy dự án về (không tải video nặng)
Video thành phẩm nằm trong Git LFS (mỗi file 100–250 MB). Gói LFS miễn phí của GitHub giới hạn băng thông tải mỗi tháng, nên lúc lấy về **bỏ qua video**:

```
set GIT_LFS_SKIP_SMUDGE=1        (Windows cmd)    |  $env:GIT_LFS_SKIP_SMUDGE=1  (PowerShell)
git clone https://github.com/maiduyen0311/video.git Video
cd "Video/@khamphavui88"
```
Kho git giờ là cả thư mục `Video` (kênh này nằm trong `@khamphavui88/`).
Cần video nào thì tải riêng: `git lfs pull --include="@khamphavui88/khunglong04/*.mp4"`.

## 2. Cài đặt (Windows, Python 3.11)
```
pip install --user -r requirements.txt
```
- Nếu `pip install skia-python` báo lỗi `WinError 2 ... pybind11-config.exe`, thêm `--user` như trên.
- Chữ trong video dùng font **Segoe UI Black / Semibold** có sẵn của Windows (`C:/Windows/Fonts/seguibl.ttf`, `seguisb.ttf`). Máy Mac/Linux: sửa `FONTS` trong `cong-cu/hoat_hinh/ve.py`.
- ffmpeg đi kèm gói `imageio-ffmpeg`, không cần cài riêng.

## 3. Làm một tập hoạt hình Đô & Xu (từ Tập 2 trở đi)
Chạy trong thư mục `cong-cu/hoat_hinh`:

| Bước | Lệnh | Kết quả |
|---|---|---|
| 1. Viết kịch bản | `kich-ban/khung-long/tapXX-....md` (xem các tập có sẵn làm mẫu) | |
| 2. Giọng đọc | `python tts_hoathinh.py ../../kich-ban/khung-long/tapXX-....md khunglongXX` | `khunglongXX/audio/` (wav, srt, chapters, timeline) |
| 3. Dàn cảnh | viết `tapXX.py` (mẫu: `tap04.py`) | |
| 4. Xem thử | `python dung_phim.py khunglongXX tapXX preview` | ảnh trong `khunglongXX/_preview/` |
| 5. Render | `python dung_phim.py khunglongXX tapXX` | `khunglongXX/khunglongXX-dai-16x9.mp4` + ảnh bìa |

- **Bước 2 chặn lại** nếu kịch bản có tên khoa học lạ hoặc viết sai: thêm tên + cách đọc vào `tu_vung.json` (xem `kich-ban/khung-long/bang-phat-am.md`).
- **Bộ nhớ đệm giọng đọc** ở `cong-cu/cache/`: câu nào đã đọc rồi thì không gọi máy chủ nữa. Muốn dựng lại một tập: chạy lại bước 2 (đoạn nào đã có trong bộ nhớ đệm thì xong ngay) rồi bước 5. Tập 1 khủng long và Tập 1 sinh vật dùng công cụ cũ `cong-cu/tts_episode.py` + `render_episode.py`.
- Máy chủ giọng đọc miễn phí hay ngắt kết nối: công cụ tự thử lại, cứ để chạy.
- Render ~15 phút cho 6–7 phút video (máy 8 nhân).

## 3b. Giọng thật của 2 bé + video 60 hình/giây (Remotion)
**Giọng bé (VieNeu-TTS, miễn phí, chạy offline).** Mẫu giọng: `cong-cu/giong/do.wav` (bé trai) và `cong-cu/giong/xu.wav` (bé gái), cắt từ thư mục `Video/Voice`.
- Cài một lần, venv riêng:
  - `python -m venv d:/DuyenNguyen/venv-tts`
  - `d:/DuyenNguyen/venv-tts/Scripts/python -m pip install vieneu "tokenizers<1" soundfile`
- Đọc kịch bản bằng giọng bé: `python tts_hoathinh.py ../../kich-ban/....md khunglongXX --giong=be`. Không có `--giong=be` thì dùng giọng edge như cũ.
- Đổi file mẫu trong `cong-cu/giong/` thì lần chạy sau tự đọc lại. Venv ở chỗ khác thì đặt biến `DOXU_VENV=<đường dẫn python.exe>`.

**Video 60 hình/giây.** Python vẽ cảnh và nhân vật; Remotion (thư mục `Video/remotion-dox`) vẽ logo, huy hiệu năm, tiêu đề, phụ đề nảy bật và ghép tiếng.
- Cài một lần trong `remotion-dox`:
  - `npm i`
  - `npm install-scripts approve esbuild`
  - `npm rebuild esbuild`
- Render cả tập: `DOXU_FPS=60 DOXU_HUD=0 python dung_phim.py khunglongXX tapXX remotion`
  - Kết quả: `khunglongXX-dai-16x9-60fps.mp4`
  - Thử một đoạn: thêm `<giây đầu> <giây cuối>` vào cuối lệnh.

## 4. Tiêu chuẩn mỗi tập
Mở đầu ≤ 10 giây có câu mồi + đếm ngược · Xu đoán sai, Đô chỉnh lại · `@giong: sau|toi` cho cảnh biển sâu / trời tối · mỗi con số có hình so sánh (`S.vs`, `S.bars`, `S.measure`) · tên loài khóa trong `tu_vung.json` · kết bằng câu đố A/B/C (`outro_quiz`).

## 5. Không có trên git (dựng lại được)
- `*/audio/*.wav|mp3`: chạy lại bước 2 (phần lớn lấy từ bộ nhớ đệm).
- `_preview/`, log, thư mục `khunglong*thu/`.
- `cong-cu/img/`, `cong-cu/vid/`: ảnh/video tải từ Wikimedia Commons cho Tập 1 cũ; tải lại bằng `cong-cu/tim_anh.py`, `tim_video.py`.
- `cong-cu/cache/`: bộ nhớ đệm giọng đọc (có giọng bé nhân bản, không đưa lên kho công khai); tạo lại khi chạy bước 2.
- Video dài Tập 5 (`khunglong05/*.mp4`): vượt hạn mức LFS miễn phí.
- Video Tập 1 "sinh vật" (`tap01/*.mp4`, shorts): quá nặng cho hạn mức LFS.
