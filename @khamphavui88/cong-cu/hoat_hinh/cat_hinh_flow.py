"""Hình Flow của một tập -> sẵn sàng dựng phim.
d:/DuyenNguyen/venv-tts/Scripts/python.exe cat_hinh_flow.py <mã tập>      (vd: tacke01)
- n*.png (hình nền): cắt khung 16:9 né dấu ✦ mờ của Flow ở góc phải dưới (2390x1344, giữ mép dưới) -> <mã>/hinh/san/n*.png
- các hình còn lại (nền trắng): bỏ nền trắng nối ra mép hình, giữ chỗ trắng bên trong (mắt, trang sách),
  bỏ mảnh vụn và dấu ✦, cắt sát -> <mã>/hinh/san/*.png (RGBA)"""
import sys, os, glob
import numpy as np
from PIL import Image
from scipy import ndimage

code = sys.argv[1]
SRC = os.path.join(os.path.dirname(__file__), "..", "..", code, "hinh")
OUT = os.path.join(SRC, "san"); os.makedirs(OUT, exist_ok=True)
WM = (2370, 1215, 2560, 1360)          # khung chứa dấu ✦ (ảnh 2720x1530)


def va_nen(a):
    x0, y0, x1, y1 = WM; w, h = x1 - x0, y1 - y0
    src = a[y0:y1, x0 - w - 20:x1 - w - 20].astype(np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    m = np.minimum.reduce([xx, w - 1 - xx, yy, h - 1 - yy]).astype(np.float32)
    m = np.clip(m / 30, 0, 1)[..., None]                      # mép mềm 30 px
    a[y0:y1, x0:x1] = (src * m + a[y0:y1, x0:x1] * (1 - m)).astype(np.uint8)
    return a


def bo_nen_trang(a, lo_trong=False):
    rgb = a[..., :3].astype(np.float32)
    d = 255 - rgb.min(axis=2)                                  # độ "không trắng"
    trang = d < 22
    lab, n = ndimage.label(trang)
    vien = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    nen = np.isin(lab, list(vien))
    if lo_trong:                                               # khoảng trắng lọt giữa bụng và cành cây
        sz = ndimage.sum(np.ones(d.shape), lab, range(1, n + 1))
        nen |= np.isin(lab, [i + 1 for i in range(n) if sz[i] > 1500 and (i + 1) not in vien])
    nen = ndimage.binary_opening(nen, iterations=1) | (nen & ndimage.binary_erosion(nen, iterations=2))
    alpha = np.ones(d.shape, np.float32)
    # rìa: vùng nền giáp nét vẽ -> alpha mềm theo độ trắng
    gan = ndimage.binary_dilation(~nen, iterations=3) & nen
    alpha[nen] = 0
    alpha[gan] = np.clip((d[gan] - 6) / 16, 0, 1)
    # bỏ mảnh vụn (dấu ✦, chấm bẩn): chỉ giữ khối lớn
    lab2, n2 = ndimage.label(alpha > 0.5)
    if n2:
        sz = ndimage.sum(np.ones_like(alpha), lab2, range(1, n2 + 1))
        keep = np.isin(lab2, [i + 1 for i in range(n2) if sz[i] > 0.01 * sz.max()])
        keep = ndimage.binary_dilation(keep, iterations=4)
        alpha *= keep
    # khử viền trắng: tách màu khỏi nền trắng
    al = np.clip(alpha, 1e-3, 1)[..., None]
    col = np.clip((rgb - 255 * (1 - al)) / al, 0, 255)
    out = np.dstack([np.where(alpha[..., None] > 0, col, rgb), alpha * 255]).astype(np.uint8)
    ys, xs = np.nonzero(alpha > 0.05)
    return out[max(0, ys.min() - 4):ys.max() + 5, max(0, xs.min() - 4):xs.max() + 5]


for f in sorted(glob.glob(os.path.join(SRC, "*.png"))):
    name = os.path.basename(f)
    a = np.array(Image.open(f).convert("RGB"))
    if name.startswith("n"):
        Image.fromarray(a[1530 - 1344:, :2390]).save(os.path.join(OUT, name)); print("nền", name)
    else:
        o = bo_nen_trang(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]), lo_trong=name.startswith("t"))
        Image.fromarray(o).save(os.path.join(OUT, name)); print("cắt", name, o.shape[1], "x", o.shape[0])
