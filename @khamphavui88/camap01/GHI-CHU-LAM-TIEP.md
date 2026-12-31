# Tập 05 Cá mập: ghi chú làm tiếp (31/12/2026)

**Đã xong**
- Kịch bản đối thoại hai anh em: `kich-ban/sinh-vat/tap05-ca-map.md` (131 câu, khoảng 12 phút). Chờ chủ kênh chốt câu cuối trước khi đọc giọng.
- 37 prompt Flow: `kich-ban/sinh-vat/tap05-flow-prompts.md`. Hình lưu vào `camap01/flow/` theo mã.
- Ảnh mẫu loài thật và nguồn: `camap01/mau/`.

**Hình còn thiếu lúc ghi chú này:** H28, H31, H32, H33, H34, H35

**Quy ước đã chốt**
- Hai anh em trò chuyện, xưng anh/em, không gọi tên; "anh hai" chỉ dùng ở câu hợp. Từ ngữ pha trộn Nam Bắc, chọn từ nghe vui, nhẹ. Bớt "thế", "ôi", "quá". Tránh câu quá ngắn vì máy đọc vội.
- Hình khớp hoàn toàn với lời. Hai anh em chỉ lên hình 3 lần: K01, K03, K02.
- Giọng anh: `giong-doc/khai_khang.wav`, mọi tập đều phải giống bản đã duyệt `daiduong01/giong-thu/giong-thu-khai-khang.mp3`. Giọng em: `giong-doc/thuy_trang.wav`. Không chỉnh cao độ, tốc độ, âm sắc.

**Việc tiếp theo**
1. Vẽ đủ hình, soát dáng từng con so với ảnh mẫu.
2. Đọc giọng: lập mẫu bằng `cong-cu/hoat_hinh/lap_mau_giong.py`, rồi đặt `DOXU_GIONG=be`, `DOXU_BO=8` và chạy `cong-cu/hoat_hinh/tts_hoathinh.py kich-ban/sinh-vat/tap05-ca-map.md camap01`. Câu ngắn của anh: đọc nhiều lần, chọn lần giống bản đã duyệt nhất. Soát chữ bằng `soat_giong.py`.
3. Dựng video: viết `sv05_camap.py` theo khuôn `cong-cu/hoat_hinh/sv04_daiduong.py`; các biến thể `_a`, `_b` và ghi chú dựng nằm cuối file prompt.

**Không có trên git:** các file giọng (`giong-doc/`, `camap01/giong-thu/`, `cong-cu/giong/`) và toàn bộ tập 04 (`daiduong01/`).
