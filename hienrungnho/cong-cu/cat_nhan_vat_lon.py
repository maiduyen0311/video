"""Cắt Xu 25 tuổi, Đô 27 tuổi (sheet nền trắng) -> studio/public/nv/xl_*.png, dl_*.png
python cong-cu/cat_nhan_vat_lon.py [ảnh xem thử.png]"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as N

GOC = Path(__file__).resolve().parent.parent
SRC, OUT = GOC.parent / "nhân vật", GOC / "studio/public/nv"
PHONG = 2
# tên: (tâm x, tâm y) trên sheet 1024x1024. "nửa người" = cắt ngang hông, phải giấu mép dưới (sau ghế, ngoài khung)
TEN = {
 "Xu-25t": {"xl_gio": (170, 520), "xl_omsach": (440, 520), "xl_di": (690, 520), "xl_dung": (895, 690)},
 "Xu-25t_01": {"xl_chao": (200, 310), "xl_nghe": (520, 300), "xl_ngac": (835, 300), "xl_tim": (205, 790), "xl_tuyet": (530, 770), "xl_nghi": (845, 770)},
 "Xu-25t_02": {"xl_gio2": (190, 290), "xl_ke": (530, 290), "xl_moi": (840, 290), "xl_sach": (200, 800), "xl_anh": (515, 780), "xl_ve": (845, 775)},
 "Do-27t": {"dl_vay": (225, 560), "dl_dung": (510, 540), "dl_khoanh": (885, 440), "dl_laptop": (750, 730)},
 "Do-27t_01": {"dl_chao": (205, 295), "dl_cuoi": (520, 295), "dl_gai": (840, 300), "dl_tim": (180, 770), "dl_mung": (525, 770), "dl_nghi": (840, 770)},
 "Do-27t_02": {"dl_balo": (205, 285), "dl_hat": (510, 290), "dl_ke": (840, 290), "dl_viet": (215, 795), "dl_xe": (520, 770), "dl_chi": (800, 770)},
}
# (x, trên, dưới) vùng mặt trên các tấm _01: răng và tròng mắt trắng, không phải khe
MAT = [(208, 110, 180), (505, 160, 240), (830, 180, 260), (205, 680, 760), (505, 640, 720), (830, 640, 710), (203, 100, 170), (518, 120, 215), (845, 140, 225), (195, 620, 700), (520, 600, 670), (835, 610, 690)]
xem = []
for f, ds in TEN.items():
    a = np.asarray(Image.open(SRC / f"{f}.png").convert("RGB")).astype(int)
    mn, mx = a.min(2), a.max(2)
    nen = (mn > (165 if f.endswith("_01") else 226)) & (mx - mn < 14)      # _01 có đường viền xám nhạt quanh nhãn dán
    bien = np.zeros_like(nen); bien[[0, -1]] = True; bien[:, [0, -1]] = True
    ngoai = N.binary_propagation(bien & nen, mask=nen)
    # khe trắng kẹt giữa tay và thân: trắng tinh; tất, mắt, giấy ngả kem nên giữ lại
    L, q = N.label(nen & ~ngoai)
    if q:
        z = N.sum(L > 0, L, range(1, q + 1)); tb = N.mean(mn, L, range(1, q + 1))
        for j, (cy, cx) in enumerate(N.center_of_mass(L > 0, L, range(1, q + 1))):
            if z[j] > (40 if f.endswith("_01") else 120) and tb[j] > (235.5 if f.endswith("_01") else 249):
                if f.endswith("_01") and any(abs(cx - x) < 32 and y0 < cy < y1 for x, y0, y1 in MAT): continue
                ngoai |= L == j + 1
                if f.endswith("_01"): print("  khe", f, round(cx), round(cy), int(z[j]), round(tb[j]))
    if f == "Do-27t":      # hai người chạm nhau ở bàn tay và chiếc giày
        ngoai[700:, 829:832] = True
    r = N.binary_erosion(~ngoai, iterations=1); L, q = N.label(r); o = N.find_objects(L); z = N.sum(r, L, range(1, q + 1))
    to = [j for j in range(q) if z[j] > 9000]
    for t, (x, y) in ds.items():
        j = min(to, key=lambda j: abs((o[j][1].start + o[j][1].stop) / 2 - x) + abs((o[j][0].start + o[j][0].stop) / 2 - y))
        sl = tuple(slice(max(0, s.start - 3), s.stop + 3) for s in o[j]); m = L[sl] == j + 1; c = a[sl]
        al = np.clip(N.gaussian_filter(m.astype(float), .7) * 1.25 - .12, 0, 1)
        _, (iy, ix) = N.distance_transform_edt(~m, return_indices=True); c = c[iy, ix]
        im = Image.fromarray(np.dstack([c, al * 255]).astype(np.uint8), "RGBA"); im = im.crop(im.getchannel("A").getbbox())
        im = im.resize((im.width * PHONG, im.height * PHONG), Image.LANCZOS); im.save(OUT / f"{t}.png"); xem.append((t, im))
print(len(xem), "tư thế ->", OUT)
if len(sys.argv) > 1:
    from PIL import ImageDraw
    sh = Image.new("RGB", (8 * 250, 4 * 400), (60, 120, 110)); d = ImageDraw.Draw(sh)
    for j, (t, im) in enumerate(xem):
        w, h = im.size; im = im.copy(); im.thumbnail((240, 370)); p = (j % 8 * 250, j // 8 * 400); sh.paste(im, (p[0], p[1] + 16), im); d.text(p, f"{t} {w}x{h}", fill="white")
    sh.save(sys.argv[1])
