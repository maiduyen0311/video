"""Xóa cành cây vẽ sẵn dưới chân con vật (ảnh nền trong suốt), giữ thân + chân + đuôi theo màu thân.
python bo_canh.py <vào.png> <ra.png> <y_bắt_đầu> [h_min h_max]   (hue PIL 0-255, mặc định 34..150 = vàng chanh..xanh lam)"""
import sys
import numpy as np
from PIL import Image

src, dst, y0 = sys.argv[1], sys.argv[2], int(sys.argv[3])
hmin, hmax = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (34, 150)
im = Image.open(src).convert("RGBA"); a = np.asarray(im).copy()
hsv = np.asarray(im.convert("RGB").convert("HSV")).astype(int)
body = (hsv[..., 0] >= hmin) & (hsv[..., 0] <= hmax) & (hsv[..., 1] > 60) & (hsv[..., 2] > 110) & (a[..., 3] > 0)


def dilate(m, r):
    out = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dx * dx + dy * dy > r * r: continue
            out |= np.roll(np.roll(m, dy, 0), dx, 1)
    return out


body = ~dilate(~body, 4); body = dilate(body, 4)   # bỏ chấm màu lẻ trên cành (mở hình thái)
keep = dilate(body, 9)                    # viền nét đen quanh chân
band = np.zeros_like(keep); band[y0:] = True
a[..., 3] = np.where(band & ~keep, 0, a[..., 3])
Image.fromarray(a).save(dst)
print("xong", dst)
