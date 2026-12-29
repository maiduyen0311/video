# Tập 8 · Chuyến tàu của Xu: làm tiếp ở máy khác

Bản mới nhất: v3 (1 phút 46 giây), giọng Trang do chủ kênh tạo, nhạc Gymnopédie No. 1. Video v3 có sẵn trên git (qua LFS); sửa gì thì dựng lại theo các bước dưới.

## Lấy về
```
git pull
git lfs pull --include="hienrungnho/Tập 8*/**,hienrungnho/studio/public/tap/tap08_tau/**"
cd hienrungnho/studio && npm i
```

## Dựng ra video (chạy trong `hienrungnho/studio`)
```
npx remotion render src/index.ts Tap08 "../Tập 8 - Bước chậm lại giữa thế gian vội vã/Chuyen tau cua Xu - v4.mp4" --crf=21
```
Đã có sẵn tiếng trộn `studio/public/tap/tap08_tau/tieng.wav`, nên chỉ sửa hình hay chữ thì không cần Python.

## Sửa gì ở đâu
| Muốn sửa | File | Chạy lại |
|---|---|---|
| Cảnh, chữ, tên ga | `studio/src/Tap8ChuyenTau.tsx` | render |
| Nhạc, tiếng động | `cong-cu/tap08_tieng.py` | `tron`, rồi render |
| Giọng mới | `giong/Trang_doan1.wav`, `Trang_doan2.wav`; đổi lời thì sửa `CHU` trong `cong-cu/tap08_tieng.py` | `moc`, `tron`, rồi render |

`moc` và `tron` chạy ở thư mục `hienrungnho`, ví dụ `python cong-cu/tap08_tieng.py tron`. Python cần `numpy scipy soundfile librosa faster-whisper imageio-ffmpeg`.

## Còn lại trước khi đăng
- [ ] Thay tên sách bằng ảnh bìa đúng bản đang bán (khối `TenSach`)
- [ ] So với sách in: câu trích, ý đống lửa ở ga 2, ý dịu dàng với bản thân ở ga 5
- [ ] Nghe lại giây 10 (nhạc vào) và giây 94–98 (nhạc lặng rồi lên)
- [ ] Bật nhãn nội dung AI và nhãn nội dung thương mại
