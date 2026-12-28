# Tắc kè hoa (tacke01): dựng video ở máy khác

Đã xong hết phần chuẩn bị: kịch bản, giọng đọc, hình và dàn cảnh. Chỉ còn bước dựng video.

## Trạng thái (28/12/2026)
- Tiếng đã ghép xong: `audio/tacke01-dai.wav`, dài 8 phút 15 giây. Mốc thời gian nằm trong `audio/timeline.json`.
- Hình Flow gốc ở `hinh/`. Hình đã cắt nền ở `hinh/san/`, gồm cả `t2c.png` (tắc kè hoa đã bỏ cành) và `do_chi.png`, `xu_chi.png` (hai bé chỉ tay lên tường).
- Dàn cảnh: `cong-cu/hoat_hinh/sv02_tacke.py`, chạy trên bộ máy vẽ `phim_ve.py`.
- Đã sửa theo góp ý ngày 28/12:
  - con trên tường là thằn lằn (nhỏ, xám nhạt, kêu "chắc chắc"), hai bé quay vô tường chỉ lên nó;
  - tắc kè hoa trốn bám trên cành lớn của hình n2;
  - bỏ hai hình Xu tay trên nón;
  - không zoom, chuyển cảnh bằng hòa dần;
  - Đô đọc các câu giải thích bằng giọng kể (`A>:`);
  - bỏ chữ thoại, bỏ tiếng "phù";
  - con vật nhỏ lại 25%.
- `noi-dung-dang.txt` (tiêu đề, mô tả, mốc chương) và ảnh bìa đã cập nhật.

## Cài đặt (một lần)
Làm theo mục 2 và 3b trong `@khamphavui88/HUONG-DAN.md`:
- `pip install --user -r requirements.txt`
- Trong `Video/remotion-dox`: `npm i`

**Không cần** cài bộ đọc giọng (venv-tts), vì tiếng đã đọc sẵn.

## Dựng video
```bash
cd "@khamphavui88/cong-cu/hoat_hinh"

# 1) Xem thử vài khung hình trước (ảnh ra ở tacke01/_preview/), ví dụ giây 15, 75 và 300:
DOXU_HUD=0 python dung_phim.py tacke01 sv02_tacke preview 15 75 300

# 2) Dựng bản 60 hình/giây (máy 8 nhân mất khoảng 1 tiếng):
DOXU_FPS=60 DOXU_HUD=0 python dung_phim.py tacke01 sv02_tacke remotion
#    Ra file: tacke01/tacke01-dai-16x9-60fps.mp4

# Muốn nhanh gấp đôi thì dựng 30 hình/giây (vẫn đủ đẹp để đăng):
DOXU_FPS=30 DOXU_HUD=0 python dung_phim.py tacke01 sv02_tacke remotion
```
Dòng cuối của bản ghi in ra `XONG ... 495.x` là xong. Video dài khoảng 8:15.

Trên PowerShell, đặt biến trước rồi mới chạy lệnh:
```powershell
$env:DOXU_FPS=60; $env:DOXU_HUD=0; python dung_phim.py tacke01 sv02_tacke remotion
```

## Nếu cần sửa lời thoại
Lời thoại nằm trong `kich-ban/sinh-vat/tap02-tac-ke-hoa.md`. Muốn đọc lại giọng thì cần:
- mẫu giọng trong `cong-cu/giong/` (`do_moi.wav`, `xu_moi.wav`, `do_ke.wav`), cắt từ `Video/Voice/Do_moi.wav` và `Xu_moi.wav`;
- bộ đọc giọng VieNeu.

Hai thứ này chỉ có ở máy cũ, không đưa lên git. Cách cắt mẫu giọng:
- `do_ke.wav` = Do_moi.wav từ giây 23,6 tới 28,95;
- `do_moi.wav` = Do_moi.wav từ giây 0 tới 9,5;
- `xu_moi.wav` = Xu_moi.wav từ giây 37,3 tới 44,5;
- cả ba lọc `highpass=f=70`, `loudnorm=I=-18`, 24 kHz, mono.

Sau đó chạy:
```bash
DOXU_GAP_SEG=3.4 python tts_hoathinh.py ../../kich-ban/sinh-vat/tap02-tac-ke-hoa.md tacke01 --giong=be
```
