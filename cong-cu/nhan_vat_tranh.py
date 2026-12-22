"""Đô & Xu từ tranh 2D nền trong suốt (nhan_vat/do_xu_2d_tach.png): tách từng bé + vẽ đè miệng nhép, chớp mắt.

person(who, mouth, eyes) -> RGBA của riêng một bé (đã cắt sát)
  who  : "do" | "xu"
  mouth: "closed" | "open" | "wide"   (Đô: closed = nguyên bản; Xu: wide = nguyên bản cười tươi)
  eyes : "open" | "blink"              (chỉ Đô; mắt Xu vốn đang cười híp)
python nhan_vat_tranh.py -> nhan_vat_tranh_sheet.png
"""
import os, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "nhan_vat", "do_xu_2d_tach.png")
K = 4
SPLIT = 600          # ranh giới ngang giữa Xu (trái) và Đô (phải)


@functools.lru_cache(None)
def base():
    return Image.open(SRC).convert("RGBA")


def skin_around(im, box):
    x0, y0, x1, y1 = box
    a = np.asarray(im.convert("RGB"), np.float32)
    ring = np.concatenate([a[y1 + 2:y1 + 8, x0:x1].reshape(-1, 3), a[y0:y1, x0 - 8:x0 - 2].reshape(-1, 3),
                           a[y0:y1, x1 + 2:x1 + 8].reshape(-1, 3)])
    return tuple(int(v) for v in np.median(ring, 0))


def patch(im, box, draw_fn, pad=6):
    x0, y0, x1, y1 = box
    X0, Y0, X1, Y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
    w, h = (X1 - X0) * K, (Y1 - Y0) * K
    sk = skin_around(im, box)
    layer = Image.new("RGBA", (w, h), sk + (0,)); d = ImageDraw.Draw(layer)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).ellipse([pad * K, pad * K, w - pad * K, h - pad * K], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(pad * K * 0.6))
    layer.paste(Image.new("RGBA", (w, h), sk + (255,)), (0, 0), m)
    draw_fn(d, lambda x, y: ((x - X0) * K, (y - Y0) * K))
    layer = layer.resize((X1 - X0, Y1 - Y0), Image.LANCZOS)
    out = im.copy(); out.alpha_composite(layer, (X0, Y0)); return out


LIP = (178, 98, 86, 255); IN = (92, 32, 34, 255); TEETH = (250, 247, 240, 255); TONG = (220, 105, 105, 255)
LASH = (52, 34, 30, 255)


def mouth_shape(d, P, cx, cy, w, h, teeth=True):
    d.chord([*P(cx - w / 2, cy - h * 0.35), *P(cx + w / 2, cy + h * 0.65)], 0, 180, fill=IN, outline=LIP, width=int(2.2 * K))
    if teeth:
        d.chord([*P(cx - w * 0.42, cy - h * 0.32), *P(cx + w * 0.42, cy + h * 0.12)], 0, 180, fill=TEETH)
    if h > 12:
        d.chord([*P(cx - w * 0.25, cy + h * 0.25), *P(cx + w * 0.25, cy + h * 0.62)], 180, 360, fill=TONG)


@functools.lru_cache(None)
def bbox(who):
    a = np.asarray(base())[..., 3]
    a = a[:, :SPLIT] if who == "xu" else a[:, SPLIT:]
    ys, xs = np.where(a > 20)
    off = 0 if who == "xu" else SPLIT
    return (int(xs.min()) + off, int(ys.min()), int(xs.max()) + off + 1, int(ys.max()) + 1)


@functools.lru_cache(None)
def person(who="do", mouth="closed", eyes="open"):
    im = base()
    if who == "do":
        if mouth != "closed":
            w, h = (50, 17) if mouth == "open" else (58, 27)
            im = patch(im, (826, 400, 908, 432), lambda d, P: mouth_shape(d, P, 867, 414, w, h))
        if eyes == "blink":
            for (x0, y0, x1, y1) in ((785, 305, 847, 353), (895, 305, 957, 353)):
                def fn(d, P, x0=x0, y0=y0, x1=x1, y1=y1):
                    cy = (y0 + y1) / 2 + 4
                    d.arc([*P(x0 + 2, cy - 12), *P(x1 - 2, cy + 8)], 20, 160, fill=LASH, width=int(3 * K))
                im = patch(im, (x0, y0, x1, y1), fn, pad=5)
    else:
        if mouth != "wide":
            def fn(d, P):
                if mouth == "open":
                    mouth_shape(d, P, 261, 446, 64, 22)
                else:
                    d.arc([*P(226, 430), *P(296, 460)], 15, 165, fill=LIP, width=int(3 * K))
                    d.chord([*P(236, 438), *P(286, 458)], 10, 170, fill=(200, 110, 100, 255))
            im = patch(im, (212, 426, 310, 478), fn, pad=6)
    return im.crop(bbox(who))


if __name__ == "__main__":
    st = [("xu", "wide", "open"), ("xu", "open", "open"), ("xu", "closed", "open"),
          ("do", "closed", "open"), ("do", "open", "open"), ("do", "wide", "blink")]
    ims = [person(*s) for s in st]
    hh = 420
    ims = [i.resize((int(i.width * hh / i.height), hh)) for i in ims]
    sheet = Image.new("RGBA", (sum(i.width for i in ims), hh), (40, 60, 50, 255)); x = 0
    for i in ims: sheet.alpha_composite(i, (x, 0)); x += i.width
    out = os.path.join(HERE, "nhan_vat_tranh_sheet.png"); sheet.save(out); print(out)
