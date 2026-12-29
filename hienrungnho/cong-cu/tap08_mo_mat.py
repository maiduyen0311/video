"""Tập 8, ga 1: clip Flow cho Xu hé mắt chỉ thấy tròng trắng. Lấy mắt mở và nụ cười trong bảng nhân vật ghép vào khung đang nhắm mắt.
  python cong-cu/tap08_mo_mat.py <khung nhắm mắt 2160x3840.png> <xu_buocchamlai.png> <thư mục ra>  -> mat0.jpg (nhắm), mat1.jpg (hé), mat2.jpg (mở, cười), mat3.jpg (chớp mắt, cười)"""
import sys, numpy as np
from PIL import Image
B = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(float); X = Image.open(sys.argv[2]).convert("RGB"); ra = sys.argv[3]
K = 280 / 820; TL = 5.857 * .92 * K                       # tỉ lệ bảng nhân vật -> khung hình
b = lambda x, y: (960 + x * K, 2140 + y * K); a = lambda x, y: (1595 + x / 5.857, 1160 + y / 5.857)
def mat_na(rx, ry, w, h, mem=.28, p=2.6):
    y, x = np.mgrid[-h:h + 1, -w:w + 1]; r = (np.abs(x / rx) ** p + np.abs(y / ry) ** p) ** (1 / p); m = np.clip((1 - r) / mem, 0, 1); return (m * m * (3 - 2 * m))[..., None]
def va(A, dich, nguon, rx, ry, dep=1.0):
    cx, cy = map(round, b(*dich)); sx, sy = a(*nguon); rx *= K; ry *= K; w, h = int(rx) + 2, int(ry) + 2
    o = A[cy - h:cy + h + 1, cx - w:cx + w + 1]; m = mat_na(rx, ry, w, h)
    da = np.linspace(0, 1, 2 * h + 1)[:, None, None]; tren, duoi = o[:4].mean(0), o[-4:].mean(0)   # xóa nét cũ: nối màu da trên và dưới
    k = np.ones(15) / 15; mem = lambda v: np.stack([np.convolve(np.pad(v[:, c], 7, "edge"), k, "valid") for c in range(3)], 1)
    nen = mem(tren)[None] * (1 - da) + mem(duoi)[None] * da; o = o * (1 - m) + nen * m
    s = np.asarray(X.transform((2 * w + 1, 2 * h + 1), Image.AFFINE, (1 / TL, 0, sx - w / TL, 0, 1 / (TL * dep), sy - h / (TL * dep)), Image.BICUBIC)).astype(float)
    # chỉ mang nét mực và tròng mắt sang; da giữ màu của khung hình
    vien = np.concatenate([s[:3].reshape(-1, 3), s[-3:].reshape(-1, 3)]); s = s * (np.median(o[[0, 1, -2, -1]].reshape(-1, 3), 0) / np.median(vien, 0))
    A[cy - h:cy + h + 1, cx - w:cx + w + 1] = o * (1 - m) + s.clip(0, 255) * m
def ve(dep, mieng):
    A = B.copy()
    if dep:
        va(A, (208, 350), (245, 366), 76, 62, dep); va(A, (497, 350), (561, 366), 76, 62, dep)
    if mieng: va(A, (357, 588), (417, 622), 104, 60)
    return Image.fromarray(A.clip(0, 255).astype(np.uint8))
for n, h in (("mat0", ve(0, 0)), ("mat1", ve(.5, 1)), ("mat2", ve(1, 1)), ("mat3", ve(0, 1))): h.save(f"{ra}/{n}.jpg", quality=95)
