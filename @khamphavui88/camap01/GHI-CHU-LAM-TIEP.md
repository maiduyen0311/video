# Tập 05 Cá mập: ghi chú làm tiếp (31/12/2026)

**Đã xong**
- Kịch bản đối thoại hai anh em: `kich-ban/sinh-vat/tap05-ca-map.md` (131 câu, khoảng 12 phút). Chờ chủ kênh chốt câu cuối trước khi đọc giọng.
- 37 prompt Flow: `kich-ban/sinh-vat/tap05-flow-prompts.md`. Hình lưu vào `camap01/flow/` theo mã.
- Ảnh mẫu loài thật và nguồn: `camap01/mau/`.

**Hình:** đã vẽ đủ 37 hình, chưa soát dáng từng con so với ảnh mẫu.

**Quy ước đã chốt**
- Hai anh em trò chuyện, xưng anh/em, không gọi tên; "anh hai" chỉ dùng ở câu hợp. Từ ngữ pha trộn Nam Bắc, chọn từ nghe vui, nhẹ. Bớt "thế", "ôi", "quá". Tránh câu quá ngắn vì máy đọc vội.
- Hình khớp hoàn toàn với lời. Hai anh em chỉ lên hình 3 lần: K01, K03, K02.
- Giọng anh: `giong-doc/khai_khang.wav`, mọi tập đều phải giống bản đã duyệt `daiduong01/giong-thu/giong-thu-khai-khang.mp3`. Giọng em: `giong-doc/thuy_trang.wav`. Không chỉnh cao độ, tốc độ, âm sắc.

**Việc tiếp theo**
1. Soát dáng từng con so với ảnh mẫu.
2. Đọc giọng: đặt `DOXU_GIONG=be`, `DOXU_BO=8` và chạy `cong-cu/hoat_hinh/tts_hoathinh.py kich-ban/sinh-vat/tap05-ca-map.md camap01`. Câu ngắn của anh: đọc nhiều lần, chọn lần giống bản đã duyệt nhất. Soát chữ bằng `soat_giong.py`.
3. Dựng video: viết `sv05_camap.py` theo khuôn `cong-cu/hoat_hinh/sv04_daiduong.py`; các biến thể `_a`, `_b` và ghi chú dựng nằm cuối file prompt.

**File giọng (chủ kênh đồng ý đưa lên git 31/12/2026)**
- Bản thu gốc: `giong-doc/khai_khang.wav` (anh), `giong-doc/thuy_trang.wav` (em). Mẫu đã lập: `cong-cu/giong/khai_khang.*`, `thuy_trang.*`, `thuy_trang_b.*`, không cần lập lại.
- Giọng anh chuẩn để so: `daiduong01/giong-thu/giong-thu-khai-khang.mp3` và `.wav`.
- Bản thử đã duyệt: `camap01/giong-thu/hai-anh-em-ban-3.mp3`.

**Công cụ nhỏ** (`camap01/cong-cu/`, chạy ở thư mục `@khamphavui88`)
- `doc_lai_giong_anh.py`, `chon_va_ghep_giong.py`: đọc lại câu của anh nhiều lần, chấm theo giọng đã duyệt rồi ghép. Đang viết cho đoạn thử, đọc cả tập thì đổi đường dẫn timeline.
- `pr2.py` (dùng chung `pr.py`): tạo lại file prompt Flow và đối chiếu từng hình với câu thoại. Chỉ chạy `pr2.py`.

**Không có trên git:** phần còn lại của tập 03 (`cavoi01/`) và tập 04 (`daiduong01/`). Máy ở nhà cần có venv-tts với vieneu, faster-whisper, librosa để đọc giọng; đường dẫn đặt qua biến `DOXU_VENV`.
