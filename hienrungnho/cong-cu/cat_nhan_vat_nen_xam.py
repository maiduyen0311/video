"""Cắt các tư thế từ tấm sheet nền xám có viền trắng (DoXu04-06, BaMe02) -> studio/public/nv/*.png
Chạy ở đâu cũng được: python cong-cu/cat_nhan_vat_nen_xam.py [ảnh xem thử.png]"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as N

GOC = Path(__file__).resolve().parent.parent
SRC, OUT = GOC.parent / "nhân vật", GOC / "studio/public/nv"
PHONG = 2.5      # ảnh gốc nhỏ (~300px) -> phóng to cho nét khi lên hình 1080x1920
# hàng trên rồi hàng dưới, từ trái qua phải; None = bỏ
TEN = {
 "DoXu04": [["xu_ngoihoa", "xu_bo", "xu_sapcuoi", "xu_ngua", "xu_ngu", "xu_an"], ["do_ngoi", "do_bo", "do_docsach", "do_ngu", "do_ngoixom"]],
 "DoXu05": [["xu_vui", "xu_ngoihoa2", "xu_bo2", "xu_sap", "xu_ngua2", "xu_ngu2"], ["do_chao", "do_ngoi2", "do_bo2", "do_docsach2", "do_ngua", "do_ngu2"]],
 "DoXu06": [["xu_duahau", "xu_uong", "xu_choixe", "xu_bo3", "xu_nguchieu", "xu_chongchong"], ["do_bap", "do_uong", "do_choi", "do_bo3", "do_ngu3", "do_chongchong"]],
 "BaMe02": [["ba_quat", "ba_cuoc", "ba_nam", "ba_trong", "ba_ganh", "ba_tra"], ["me_nhatrau", "me_quet", "me_ngu", "me_cay", "me_giat", "me_quat"]],
}
xem = []
for f, hang in TEN.items():
    a = np.asarray(Image.open(SRC / f"{f}.png").convert("RGB")).astype(int)
    trang = a.min(2) > 222
    dac = N.binary_opening(N.binary_fill_holes(N.binary_closing(trang, iterations=2)), iterations=3)
    lab, n = N.label(dac)
    B = [(i + 1, s) for i, s in enumerate(N.find_objects(lab)) if s[0].stop - s[0].start > 110 and s[1].stop - s[1].start > 90]
    giua = a.shape[0] / 2
    for k, ten in enumerate(hang):
        H = sorted([b for b in B if ((b[1][0].start + b[1][0].stop) / 2 < giua) == (k == 0)], key=lambda b: b[1][1].start)
        assert len(H) == len(ten), (f, k, len(H), len(ten))
        for (i, s), t in zip(H, ten):
            if not t: continue
            c = a[s]; m = N.binary_fill_holes(lab[s] == i)
            m = np.pad(m, 2); c = np.pad(c, ((2, 2), (2, 2), (0, 0)))
            # gỡ viền trắng: loang từ ngoài vào qua các điểm gần trắng, dừng ở nét viền đen của hình
            vien = N.binary_propagation(~m, mask=~m | (c.min(2) > 178))
            r = N.binary_erosion(~vien, iterations=1); L, q = N.label(r)
            r = np.isin(L, [j + 1 for j, z in enumerate(N.sum(r, L, range(1, q + 1))) if z > 60])
            # bỏ nhãn chữ nằm dưới chân, và khe nền còn kẹt giữa chân ghế / chân người (chỉ Ba, Mẹ: Đô Xu mang tất trắng)
            L, q = N.label(r); o = N.find_objects(L); z = N.sum(r, L, range(1, q + 1)); to = int(np.argmax(z)); day = o[to][0].stop
            for j in range(q):
                if j != to and o[j][0].start > day - 4: r[L == j + 1] = False
            if f == "BaMe02" and t not in ("me_giat", "me_ngu", "ba_nam"):
                duoi = np.arange(r.shape[0])[:, None] > day * .55
                sang, xam = c.min(2) > 200, (c.max(2) - c.min(2) < 16) & (c.min(2) > 95)
                L2, q2 = N.label(r & duoi & xam)
                for j in range(1, q2 + 1):
                    k2 = L2 == j
                    if k2.sum() > 25 and (k2 & sang).sum() > .12 * k2.sum(): r[N.binary_dilation(k2)] = False
            al = np.clip(N.gaussian_filter(r.astype(float), .7) * 1.25 - .12, 0, 1)
            # màu mép lấy từ điểm trong gần nhất để không còn quầng trắng
            _, (iy, ix) = N.distance_transform_edt(~r, return_indices=True); c = c[iy, ix]
            im = Image.fromarray(np.dstack([c, al * 255]).astype(np.uint8), "RGBA"); im = im.crop(im.getchannel("A").getbbox())
            im = im.resize((round(im.width * PHONG), round(im.height * PHONG)), Image.LANCZOS)
            im.save(OUT / f"{t}.png"); xem.append((t, im))
print(len(xem), "tư thế ->", OUT)
if len(sys.argv) > 1:
    sh = Image.new("RGB", (12 * 160, 4 * 200), (90, 150, 90))
    for j, (t, im) in enumerate(xem):
        im = im.copy(); im.thumbnail((155, 195)); sh.paste(im, (j % 12 * 160, j // 12 * 200), im)
    sh.save(sys.argv[1])
