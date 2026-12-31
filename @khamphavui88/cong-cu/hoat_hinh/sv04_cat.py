"""Tập đáy đại dương: chuẩn bị hình (cắt nền, xóa con robot nhỏ ở H22, tách ngọn núi H17). Chạy một lần:  python sv04_cat.py"""
import os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
GOC = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")); TAP = os.path.join(GOC, "daiduong01"); FL, SAN = TAP + "/flow", TAP + "/san"
os.makedirs(SAN, exist_ok=True)
mo = lambda k: np.asarray(Image.open(f"{FL}/{k}.png").convert("RGB")).astype(np.float32)
def da(size, ds, r=0):
    w, h = size; m = Image.new("L", size); ImageDraw.Draw(m).polygon([(x * w, y * h) for x, y in ds], fill=255); a = np.asarray(m).astype(np.float32) / 255
    return nd.gaussian_filter(a, r) if r else a
def luu(a, al, ten, rong):
    im = Image.fromarray(np.dstack([a, al * 255]).clip(0, 255).astype(np.uint8), "RGBA"); bb = im.getchannel("A").point(lambda v: 255 * (v > 20)).getbbox(); im = im.crop(bb); im.thumbnail((rong, rong), Image.LANCZOS); im.save(f"{SAN}/{ten}.png"); print(ten, bb, im.size)

def cat(k, rong, lo=500):
    a = mo(k); mn = a.min(2); lab, _ = nd.label(mn > 241); v = np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]]); nen = np.isin(lab, v[v > 0])
    vat = ~nen; l2, n = nd.label(vat); s = nd.sum(vat, l2, range(1, n + 1)); vat = np.isin(l2, [i + 1 for i, z in enumerate(s) if z > 60000])
    l3, n = nd.label(vat & (mn > 250)); s = nd.sum(l3 > 0, l3, range(1, n + 1)); cand = []
    for i, z in enumerate(s):
        if z > lo:
            m = l3 == i + 1; cy, cx = nd.center_of_mass(m); cand.append((i + 1, int(z), round(cx / a.shape[1], 3), round(cy / a.shape[0], 3), round(float(a[m].std()), 2)))
    print(k, "lỗ trắng:", cand); return a, vat, l3, cand
def xong(a, vat, k, rong): luu(a, nd.gaussian_filter(nd.binary_erosion(vat, iterations=2).astype(np.float32), 1.1), k, rong)

if __name__ == "__main__":
    for k in ("R01", "R02", "R03", "R04", "K01"):
        a, vat, l3, c = cat(k, 1700)
        for i, z, x, y, sd in c: vat &= ~nd.binary_dilation(l3 == i, iterations=2)
        xong(a, vat, k, 1700)
    # K02: chỉ giữ hai bé, bỏ lan can (lan can vẽ lại bằng nét cho dài hết khung)
    a = mo("K02"); mn, mx = a.min(2), a.max(2); nhat = (mn > 168) & (mx - mn < 26); lab, _ = nd.label(nhat); v = np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]]); nen = np.isin(lab, v[v > 0])
    vat = nd.binary_opening(~nen, iterations=3); l2, n = nd.label(vat); s = nd.sum(vat, l2, range(1, n + 1)); vat = np.isin(l2, [i + 1 for i, z in enumerate(s) if z > 60000])
    l3, n = nd.label(vat & nhat); s = nd.sum(l3 > 0, l3, range(1, n + 1)); bo = np.zeros_like(vat)
    for i, z in enumerate(s):
        if z < 300: continue
        y, x = nd.center_of_mass(l3 == i + 1)
        m = l3 == i + 1
        if y > 1290 or mn[m].mean() < 215 or (880 < x < 1275 and 690 < y < 1235 and z < 4000): continue
        bo |= m
    bo[850:900, 1262:1392] |= ((mn > 160) & (mx - mn < 30))[850:900, 1262:1392]; bo[600:740, 1060:1160] = False                    # mẩu lan can giữa hai bé; bông hoa trên váy
    vat &= ~nd.binary_dilation(bo, iterations=4); moi = nd.binary_opening(vat, iterations=7); l2, n = nd.label(moi); s = nd.sum(moi, l2, range(1, n + 1)); moi = np.isin(l2, [i + 1 for i, z in enumerate(s) if z > 20000]); vat &= nd.binary_dilation(moi, iterations=5)
    xong(a, vat, "K02", 1300)
    # H22: xóa con robot nhỏ và luồng đèn của nó
    a = mo("H22"); h, w = a.shape[:2]; x0, x1 = int(.31 * w), int(.60 * w); b = a.copy(); t, p = a[:, x0 - 60:x0].mean(1), a[:, x1:x1 + 60].mean(1)
    t, p = nd.gaussian_filter1d(t, 8, axis=0), nd.gaussian_filter1d(p, 8, axis=0); q = np.linspace(0, 1, x1 - x0)[None, :, None]
    hat = a - nd.gaussian_filter(a, (12, 12, 0)); hat = np.roll(hat, int(.32 * w), 1)[:, x0:x1]; b[:, x0:x1] = t[:, None] * (1 - q) + p[:, None] * q + hat
    m = da((w, h), [(.345, .24), (.47, .24), (.50, .45), (.575, .60), (.36, .60), (.36, .4)], 22)[..., None]; Image.fromarray((a * (1 - m) + b * m).clip(0, 255).astype(np.uint8)).save(f"{SAN}/H22.png")
    # H17: tách ngọn núi khỏi cái rãnh
    a = mo("H17-2"); h, w = a.shape[:2]; vung = da((w, h), [(.5, .225), (.56, .30), (.63, .47), (.70, .64), (.762, .83), (.70, .862), (.42, .872), (.30, .85), (.222, .79), (.27, .70), (.33, .56), (.41, .40), (.455, .28)]) > .5
    xanh = a[..., 2] - a[..., 0]; nui = vung & ((xanh < 34) | (a.min(2) > 150)); nui = nd.binary_closing(nui, iterations=8); nui = nd.binary_fill_holes(nui); nui = nd.binary_opening(nui, iterations=5); l, n = nd.label(nui); nui = l == 1 + np.argmax(nd.sum(nui, l, range(1, n + 1)))
    bb = np.nonzero(nui.any(0))[0], np.nonzero(nui.any(1))[0]; print("núi", bb[0][0] / w, bb[1][0] / h, bb[0][-1] / w, bb[1][-1] / h); luu(a, nd.gaussian_filter(nd.binary_erosion(nui, iterations=1).astype(np.float32), 1.1), "NUI", 1600)
    vo = nd.gaussian_filter(nd.binary_dilation(nui, iterations=26).astype(np.float32), 10); b = a.copy()
    cat_ = nd.gaussian_filter(nd.binary_opening((xanh < 12) & ~nd.binary_dilation(nui, iterations=3), iterations=2).astype(np.float32), 2); fx = np.arange(w)[None] / w; cat_ = cat_ * ((fx < .27) | (fx > .73)); vo *= 1 - np.clip(cat_ * 1.3, 0, 1)      # chừa vách cát
    f = 8; hh, ww = h // f, w // f; nho = np.asarray(Image.fromarray(a.astype(np.uint8)).resize((ww, hh), Image.BOX)).astype(np.float32); m = np.asarray(Image.fromarray((nd.binary_dilation(nui, iterations=22) * 255).astype(np.uint8)).resize((ww, hh), Image.BOX)) > 8
    for c in range(3): nho[..., c] = np.where(m, np.nan, nho[..., c])
    xau = (nho[..., 2] - nho[..., 0] < 25) & ~np.isnan(nho[..., 0]) & (np.arange(hh)[:, None] > .2 * hh); m |= xau; nho[xau] = np.nan
    for y in range(1, hh):
        if m[y].all(): nho[y], m[y] = nho[y - 1], m[y - 1]
    hang = np.array([[np.interp(np.arange(ww), np.nonzero(~m[y])[0], nho[y, ~m[y], c]) for c in range(3)] for y in range(hh)]).transpose(0, 2, 1); nho = np.where(m[..., None], hang, nho)
    for _ in range(1500): k = (np.roll(nho, 1, 0) + np.roll(nho, -1, 0) + np.roll(nho, 1, 1) + np.roll(nho, -1, 1)) / 4; nho = np.where(m[..., None], k, nho)      # loang màu nước chung quanh vào chỗ ngọn núi
    van = nd.gaussian_filter(np.random.default_rng(2).standard_normal((h, w)), (10, 40)); b = np.stack([np.asarray(Image.fromarray(nho[..., c]).resize((w, h), Image.BICUBIC)) for c in range(3)], -1) + (van / van.std() * 5 + np.random.default_rng(3).standard_normal((h, w)) * 2.5)[..., None]
    k = np.clip((np.arange(h) / h - .50) / .26, 0, 1)[:, None, None]; b = b * (1 - k) + (np.array([9, 20, 46], np.float32) + (van / van.std() * 2)[..., None]) * k      # đáy rãnh tối dần
    Image.fromarray((a * (1 - vo[..., None]) + b * vo[..., None]).clip(0, 255).astype(np.uint8)).save(f"{SAN}/H17.png")
    # nước sâu trống: lấy từ H01 (dưới tàu), kéo dọc cho mượt
    a = mo("H01"); h, w = a.shape[:2]; im = Image.fromarray(a.astype(np.uint8)).crop((0, int(.30 * h), int(.86 * w), int(.80 * h))).resize((2400, 1350), Image.BICUBIC); im.save(f"{SAN}/NUOC.png")
    a = mo("H22"); im = Image.fromarray(a.astype(np.uint8)).crop((int(.62 * w), 0, w, int(.38 * h))).resize((2400, 1350), Image.BICUBIC); im.save(f"{SAN}/TOI.png")
