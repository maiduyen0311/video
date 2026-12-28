"""Cắt từng tư thế Đô/Xu (hình vẽ tay của chủ kênh, thư mục Video/nhân vật) -> cong-cu/nhan_vat_ve/*.png"""
import numpy as np
from PIL import Image
from scipy import ndimage
SRC = "D:/DuyenNguyen/Video/nhân vật/"
OUT = "D:/DuyenNguyen/Video/@khamphavui88/cong-cu/nhan_vat_ve/"
names = {
 "Do-Xu":   ["xu_cuoi","xu_nhay","xu_tinhnghich","xu_tomo","xu_ngacnhien","do_cuoi","do_nhay","do_tinhnghich","do_suynghi","do_ngacnhien"],
 "Do-Xu02": ["xu_cuoi2","xu_nhay2","xu_ngai","xu_cui","xu_ngacnhien2","do_vaytay","do_nhay2","do_ok","do_rut","do_ngacnhien2"],
 "Do-Xu01": ["xu_dung","do_dung"],
}
for f, labels in names.items():
    im = Image.open(SRC + f + ".webp").convert("RGBA"); a = np.array(im)
    mask = a[..., 3] > 20
    lab, n = ndimage.label(ndimage.binary_dilation(mask, iterations=9))
    objs = ndimage.find_objects(lab)
    sizes = ndimage.sum(mask, lab, range(1, n + 1))
    boxes = [(objs[i], sizes[i]) for i in range(n) if sizes[i] > 3000]
    boxes.sort(key=lambda b: (b[0][0].start // (a.shape[0] // 3 if len(labels) > 2 else 9999), b[0][1].start))
    # hàng trên = xu, hàng dưới = đô: sắp theo hàng rồi cột
    rows = sorted(boxes, key=lambda b: b[0][0].start)
    if len(labels) > 2:
        top = sorted([b for b in boxes if (b[0][0].start + b[0][0].stop) / 2 < a.shape[0] / 2], key=lambda b: b[0][1].start)
        bot = sorted([b for b in boxes if (b[0][0].start + b[0][0].stop) / 2 >= a.shape[0] / 2], key=lambda b: b[0][1].start)
        boxes = top + bot
    else:
        boxes = sorted(boxes, key=lambda b: b[0][1].start)
    print(f, len(boxes))
    for (sl, s), name in zip(boxes, labels):
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        crop = Image.fromarray(a[y0:y1, x0:x1])
        crop.save(OUT + name + ".png"); print("  ", name, crop.size)
