"""Tách tranh nền "cảnh nhà xưa" thành các lớp có độ sâu cho máy quay 2.5D.

Ba tranh (chiều, sáng sớm, tối) cùng bố cục nên dùng chung một bộ đường cắt (toạ độ theo tranh gốc 1152x864).
Lớp:  l0 trời núi rặng cây (xa)  ·  l1 nhà, rơm, sân (mặt phẳng nhân vật)  ·  l2 hàng rào, giếng, vườn, đường đá  ·  l3 cây bông vàng sát máy.
Phần bị lớp trước che được vá bằng màu loang từ xung quanh, để khi máy lệch đi không lộ hình lặp.

Chạy (trong hienrungnho):  python cong-cu/tach_lop_nen.py
Ra:  studio/public/nen/{chieu,sang,toi}/l0..l3.webp  và  _thu/tach_lop_<buoi>.jpg để xem đường cắt.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

GOC = os.path.join(os.path.dirname(__file__), '..', '..', 'nhân vật')
RA = os.path.join(os.path.dirname(__file__), '..', 'studio', 'public', 'nen')
THU = os.path.join(os.path.dirname(__file__), '..', '_thu')
TRANH = {'chieu': 'canh nha xua- chiều.png', 'sang': 'canh nha xua- sáng sớm.png', 'toi': 'canh nha xua- tối.png'}
K = 2  # phóng tranh gốc lên 2 lần (2304x1728)

# Đường cắt theo toạ độ tranh gốc
NHA = [(0, 864), (0, 520), (40, 520), (55, 440), (70, 360), (110, 290), (148, 248), (160, 262), (200, 300), (225, 325), (262, 325),
       (262, 282), (322, 203), (332, 196), (640, 194), (700, 232), (712, 228), (900, 236), (990, 184), (1060, 215), (1078, 248),
       (1152, 292), (1152, 864)]
RAO = [(0, 560), (200, 576), (240, 572), (345, 560), (425, 574), (432, 656), (624, 656), (626, 584), (700, 572), (800, 557),
       (900, 548), (985, 548), (995, 610), (1040, 640), (1152, 690), (1152, 864), (0, 864)]
CAY = [(0, 425), (70, 425), (140, 440), (195, 470), (245, 520), (262, 600), (258, 690), (215, 710), (160, 720), (118, 780),
       (112, 864), (55, 864), (40, 800), (0, 780)]


def mat_na(poly, size, mo):
    m = Image.new('L', size, 0)
    ImageDraw.Draw(m).polygon([(x * K, y * K) for x, y in poly], fill=255)
    return m.filter(ImageFilter.GaussianBlur(mo)) if mo else m


def no(m, r):
    """Nới rộng vùng mặt nạ r điểm ảnh."""
    return m.filter(ImageFilter.MaxFilter(r * 2 + 1))


def va(rgb, lo):
    """Vá vùng lo (True) bằng màu loang từ các điểm ảnh xung quanh (kéo-đẩy theo tháp ảnh)."""
    a = rgb.astype(np.float64)
    w = (~lo).astype(np.float64)
    tang = []
    c, ww = a * w[..., None], w
    while min(ww.shape) > 4:
        tang.append((c, ww))
        h, wd = ww.shape[0] // 2 * 2, ww.shape[1] // 2 * 2
        c = c[:h, :wd].reshape(h // 2, 2, wd // 2, 2, 3).sum((1, 3))
        ww = ww[:h, :wd].reshape(h // 2, 2, wd // 2, 2).sum((1, 3))
    mau = c / np.maximum(ww, 1e-6)[..., None]
    for c, ww in reversed(tang):
        len_ = np.repeat(np.repeat(mau, 2, 0), 2, 1)
        len_ = np.pad(len_, ((0, ww.shape[0] - len_.shape[0]), (0, ww.shape[1] - len_.shape[1]), (0, 0)), mode='edge')
        co = ww > 0
        mau = np.where(co[..., None], c / np.maximum(ww, 1e-6)[..., None], len_)
        # làm mịn phần vá cho khỏi thành ô vuông
        mm = Image.fromarray(np.clip(mau, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
        mau = np.where(co[..., None], mau, np.asarray(mm, np.float64))
    out = np.where(lo[..., None], mau, a)
    return np.clip(out, 0, 255).astype(np.uint8)


def lam(buoi, ten):
    im = Image.open(os.path.join(GOC, ten)).convert('RGB')
    im = im.resize((im.width * K, im.height * K), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    size = im.size
    rgb = np.asarray(im)
    nha, rao, cay = (mat_na(p, size, 0) for p in (NHA, RAO, CAY))
    mo = 2.5 * K
    lop = [
        (None, no(nha, 6)),                 # l0: trời, vá chỗ nhà
        (nha, no(Image.fromarray(np.maximum(np.asarray(rao), np.asarray(cay))), 6)),  # l1: nhà sân, vá chỗ rào, cây
        (rao, no(cay, 6)),                  # l2: rào vườn, vá chỗ cây
        (cay, None),                        # l3: cây bông vàng
    ]
    d = os.path.join(RA, buoi)
    os.makedirs(d, exist_ok=True)
    xem = []
    for i, (giu, lo) in enumerate(lop):
        mau = va(rgb, np.asarray(lo) > 0) if lo is not None else rgb
        alpha = np.asarray(giu.filter(ImageFilter.GaussianBlur(mo))) if giu is not None else np.full(rgb.shape[:2], 255, np.uint8)
        out = Image.fromarray(np.dstack([mau, alpha]), 'RGBA')
        out.save(os.path.join(d, f'l{i}.webp'), quality=90, method=6)
        xem.append(out)
    # ảnh xem thử: 4 lớp trên nền ca-rô
    th = [x.resize((576, 432)) for x in xem]
    tam = Image.new('RGB', (576 * 2, 432 * 2), (90, 90, 90))
    for i, t in enumerate(th):
        nen = Image.new('RGBA', t.size, (255, 0, 255, 255) if i else (0, 0, 0, 255))
        nen.alpha_composite(t)
        tam.paste(nen.convert('RGB'), ((i % 2) * 576, (i // 2) * 432))
    os.makedirs(THU, exist_ok=True)
    tam.save(os.path.join(THU, f'tach_lop_{buoi}.jpg'), quality=85)
    print(buoi, 'xong')


if __name__ == '__main__':
    for b, t in TRANH.items():
        lam(b, t)
