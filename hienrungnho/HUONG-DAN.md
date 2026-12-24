# Hiên Rừng Nhỏ: cách làm một tập

```
hienrungnho/
  kich-ban/        00-dinh-huong-kenh.md (công thức, kho đề tài, câu văn) · tapXX-....json (kịch bản máy đọc)
  giong/           me_ref_c.wav (8 giây mẫu giọng của bạn) · cache/ (câu đã đọc)
  cong-cu/         tao_giong.py · tao_nhac.py · cat_nhan_vat.py · xem_thu.py
  studio/          dự án Remotion: src/kit.tsx (đồ vẽ chung), src/canh/<tập>.tsx (cảnh của từng tập), public/nv (Đô, Xu)
  nhan-dien/       logo.png · banner-facebook.png
```

| Bước | Lệnh (chạy trong `hienrungnho`) | Ra gì |
|---|---|---|
| 1. Kịch bản | viết `kich-ban/tapXX-ten.json` (mẫu: `tap03-dem-cup-dien.json`) | |
| 2. Giọng | `D:/DuyenNguyen/venv-tts/Scripts/python.exe cong-cu/tao_giong.py kich-ban/tapXX-ten.json` | `studio/public/tap/tapXX/giong.wav`, `timeline.json` |
| 3. Nhạc | `D:/DuyenNguyen/venv-tts/Scripts/python.exe cong-cu/tao_nhac.py studio/public/tap/tapXX` | `nhac.wav`, tiếng tách/phụt/ting |
| 4. Cảnh | viết `studio/src/canh/<ten>.tsx`, đăng ký trong `BO_CANH` ở `studio/src/Tap.tsx` | |
| 5. Xem thử | `cd studio && npx remotion studio` (mở trình duyệt, kéo thanh thời gian) | |
| 6. Xuất | `cd studio && npx remotion render src/index.ts Tap "../Tap XX - Ten.mp4" --props="{\"id\":\"tapXX\"}" --crf=18` | video 1080×1920 |

- **Giọng:** đổi `"giong"` trong file JSON. `ref` là file mẫu trong `giong/`, `cach_noi` là nhịp đọc mượn từ giọng mẫu (Thục Đoan = kể chuyện giọng Nam). Câu nào đọc chưa hay thì sửa chữ (thêm dấu phẩy, "..." để ngừng), chạy lại bước 2: chỉ câu đã sửa được đọc lại.
- **Nhiều giọng (Mùa 1 "Cánh cửa Hiên"):** mẫu `me_ref.wav`, `ba_ref.wav`, `do_ref.wav`, `xu_ref.wav` trong `giong/`, xem `kich-ban/tap01-ve-ngoi-truoc-hien.json`. Câu của ai thì ghi `{"ai": "xu", "c": "..."}`; câu để trơn là giọng mẹ. Kịch bản 10 tập: `kich-ban/canh-cua-hien-10-tap.md`.
- **Nền tranh 2.5D (Tập 1):** tranh `nhân vật/canh nha xua- *.png` được tách lớp bằng `python cong-cu/tach_lop_nen.py` ra `studio/public/nen/<buổi>/l0..l3.webp` (đường cắt dùng chung cho 3 tranh cùng bố cục; xem đường cắt ở `_thu/tach_lop_*.jpg`). Máy quay, nhân vật bước đi, màu phim xưa: `studio/src/canh/khong-gian.tsx`.
- **Bản 3D (Tập 1):** chỉ dùng 4 clip 3D `studio/public/tap/tap01_3d/canh1..4.mp4`; lời đọc trong `kich-ban/tap01-3d.json` (tạo giọng như bước 2), câu nào đặt ở giây nào sửa trong `CAU`, cú máy cắt từ clip nào sửa trong `CANH` ở `studio/src/Tap3D.tsx`. Nhạc + mưa: `D:/DuyenNguyen/venv-tts/Scripts/python.exe cong-cu/tao_nhac_3d.py studio/public/tap/tap01_3d 76`. Xuất: `cd studio && npx remotion render src/index.ts Tap01-3D "../Tap 1 - Ve ngoi truoc hien (3D).mp4" --crf=18`.
- **Máy ASUS:** thay python ở bước 2, 3 bằng `../.venv-vieneu/Scripts/python.exe`.
- **Ngắt nghỉ:** mỗi cảnh có thể thêm `"nghi": 0.9` (giây nghỉ sau cảnh) cho chỗ cần lắng lại.
- **Tiếp thị:** trường `"tiep_thi"` hiện nhãn sản phẩm ở cảnh cuối; xóa trường đó thì không hiện.
- **Logo/banner:** `cd studio && npx remotion still src/index.ts Logo ../nhan-dien/logo.png` (hoặc `LogoKhongChu`, `Banner`).

## Lấy về máy khác
Kho git là cả thư mục `Video`: `git clone https://github.com/maiduyen0311/video.git Video` (đặt `GIT_LFS_SKIP_SMUDGE=1` trước để bỏ qua video nặng), rồi `npm i` trong `hienrungnho/studio`.
**Không có trên git** (kho công khai): `Voice/`, các mẫu giọng `giong/*.wav`, `giong/cache/`. Chép riêng sang máy mới (USB, Google Drive).
Video thành phẩm cũng không có trên git (trừ 2 bản Tập 2 gốc): dựng lại bằng `tao_giong.py` rồi `npx remotion render`.
