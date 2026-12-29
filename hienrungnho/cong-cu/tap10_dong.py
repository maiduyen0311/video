"""Tập 10: một tấm hình cậu bé dưới gốc cam -> video 26 giây (gió, cành lá đung đưa, lá rơi, chớp mắt, nước mắt, chữ, tiếng gió).
  python cong-cu/tap10_dong.py                 -> dựng video ra thư mục Tập 10
  python cong-cu/tap10_dong.py xem 2 7 10      -> lưu khung ở giây 2, 7, 10 vào D:/tmp/t10 để xem trước
  python cong-cu/tap10_dong.py ... --nhac f.mp3 -> trộn thêm bài hát
  python cong-cu/tap10_dong.py ... --ke         -> bản v2 có giọng kể (cần ke.wav, ke.json từ tap10_giong.py và tap10_ghep.py)
Tọa độ (x, y) là pixel trên hình gốc 1530x2720. nguoi.png là mặt nạ cậu bé (isnet-anime), tự tạo lần đầu."""
import sys, json, subprocess, numpy as np, cv2, imageio_ffmpeg
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
G = Path(__file__).resolve().parent.parent; P = G / "studio/public/tap/tap10_cam"; TAM = Path("D:/tmp/t10"); TAM.mkdir(parents=True, exist_ok=True)
RA = G / "Tập 10 - Cay cam ngot cua toi/Cau be duoi goc cam - v1.mp4"
W, H, OW, OH, FPS, DAI = 1530, 2720, 1080, 1920, 30, 26.0; pi2 = 2 * np.pi; cv2.setNumThreads(2); FF = imageio_ffmpeg.get_ffmpeg_exe()
muot = lambda v: (lambda c: c * c * (3 - 2 * c))(np.clip(v, 0, 1))
doc = lambda p, c=cv2.IMREAD_COLOR: cv2.imdecode(np.fromfile(p, np.uint8), c)
gio = lambda t: float(np.interp(t, [0, 1.5, 4, 7, 10, 12.5, 15, 18, 20.5, 26], [.35, .8, 1, .55, .6, 1.1, 1.5, 1.2, .5, .25]))   # sức gió
KHUNG = [(0, 5.5, (765, 1360, 1520), (775, 1390, 1410)), (5.5, 9.5, (905, 1650, 700), (900, 1650, 625)),   # từ, đến, (tâm x, tâm y, rộng) đầu và cuối
         (9.5, 12.5, (635, 2284, 488), (640, 2290, 470)), (12.5, 20, (780, 1400, 1370), (765, 1360, 1520)), (20, 26, (765, 1360, 1520), (765, 1360, 1520))]
CHOP = [2.4, 6.4, 13.8, 17.6, 21.6]

LE = [6.9]; KE = "--ke" in sys.argv
if KE:
    sys.argv.remove("--ke"); RA = RA.with_name("Cau be duoi goc cam - v2 co giong ke.mp4"); _k = json.load(open(P / "ke.json", encoding="utf-8")); DAI = _k["dai"]; CAU = _k["cau"]
    _c = [0] + [round(CAU[i][0] - .3, 2) for i in (2, 4, 5, 7, 8, 9, 10, 11, 12)] + [DAI]      # đổi khung theo câu
    KHUNG = [(a, b, *c) for a, b, c in zip(_c, _c[1:], [((765, 1360, 1520), (775, 1390, 1380)), ((905, 1650, 720), (900, 1650, 625)), ((640, 686, 770), (620, 670, 740)), ((900, 1800, 1060), (890, 1790, 940)),
        ((890, 1965, 720), (885, 1950, 690)), ((635, 2284, 488), (640, 2290, 465)), ((900, 1650, 680), (900, 1650, 620)), ((790, 1450, 1250), (765, 1360, 1510)), ((880, 1720, 860), (890, 1690, 740)), ((775, 1390, 1410), (765, 1360, 1520))])]
    CHOP = [x + .4 * np.sin(x * 7) for x in np.arange(2.6, DAI - .8, 3.7)]; LE = [_c[1] + 2.6, _c[6] + .5]
    _g = gio; gio = lambda t: float(np.interp(t, [0, 2, 8, 20, _c[5], _c[5] + 2.5, _c[7], CAU[12][0], CAU[13][1] + 1, DAI], [.4, .9, .7, .8, 1.1, 1.5, .8, 1, .5, .3]))

def may(t):
    for a, b, p, q in KHUNG:
        if t < b or b == DAI: k = (t - a) / (b - a); return [u + (v - u) * k for u, v in zip(p, q)]

def mat_na():
    p = P / "nguoi.png"
    if not p.exists():
        import onnxruntime as ort
        im = doc(P / "canh_01.png")[1300:2460, 440:1260]; h, w = im.shape[:2]; s = 1024 / max(h, w); k = np.zeros((1024, 1024, 3), np.float32); r = cv2.resize(im, (round(w * s), round(h * s)))
        k[:r.shape[0], :r.shape[1]] = r[..., ::-1] / 255.; ss = ort.InferenceSession("D:/tmp/model/isnet-anime.onnx"); m = ss.run(None, {ss.get_inputs()[0].name: (k.transpose(2, 0, 1)[None] - .5).astype(np.float32)})[0].squeeze()
        o = np.zeros((H, W), np.uint8); o[1300:2460, 440:1260] = (cv2.resize(m[:r.shape[0], :r.shape[1]], (w, h)).clip(0, 1) * 255).astype(np.uint8); cv2.imencode(".png", o)[1].tofile(p)
    return doc(p, cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255

def la_mau(im):
    """Cắt chiếc lá vàng nằm trên cỏ trong chính bức hình làm lá rơi."""
    d = [(1118, 1388), (1230, 1345), (1300, 1270), (1390, 1200), (1470, 1168), (1580, 1162), (1660, 1190), (1730, 1130), (1770, 1082), (1798, 1105), (1785, 1140), (1735, 1190), (1715, 1270), (1680, 1340), (1600, 1400), (1520, 1445), (1430, 1458), (1370, 1435), (1300, 1420), (1180, 1405)]
    d = np.array([((x - 965) / 5.133 + 5, (y - 965) / 5.133 + 5) for x, y in d]); c = im[2475:2600, 1055:1245].astype(np.float32); m = np.zeros((125 * 4, 190 * 4), np.uint8)
    cv2.fillPoly(m, [(d * 4).astype(np.int32)], 255); m = cv2.resize(m, (190, 125), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    return c, m, d.mean(0)

def ds_la():
    r = np.random.default_rng(12); o = []
    n = round(26 * (DAI + 2) / 28)
    for k in range(n):
        t0 = -5 + (DAI + 2) * (k + r.uniform()) / n; o.append(dict(t0=t0, x=r.uniform(330, 1500), y=r.uniform(150, 560), v=r.uniform(270, 400), dat=r.uniform(2130, 2660), co=r.uniform(.5, .85), ph=r.uniform(), ck=r.uniform(2, 3.2), q=r.uniform(-1, 1), mau=r.uniform(), tr=r.uniform(.7, 1.2)))
    return o
LA = ds_la(); CHINH = dict(x1=655, y1=2495, t1=KHUNG[5][0] + 2.7 if KE else 11.4, co=.72)
TICH = np.cumsum([gio(k / 30 - 5) if k >= 150 else .5 for k in range(int((DAI + 7) * 30))]) / 30
def vi_tri(l, t):
    """Trả về (x, y, góc, dẹt, đã nằm đất)."""
    s = t - l["t0"]
    if s < 0: return None
    T = (l["dat"] - l["y"]) / l["v"]; u = min(s, T); a = TICH[int(np.clip((l["t0"] + u + 5) * 30, 0, len(TICH) - 1))] - TICH[int(np.clip((l["t0"] + 5) * 30, 0, len(TICH) - 1))]
    f = muot((T - u) / .8); w = pi2 * (u / l["ck"] + l["ph"]); x = l["x"] - 125 * l["tr"] * a + 55 * np.sin(w) * muot(u * 2); y = l["y"] + l["v"] * u + 16 * np.cos(2 * w)
    g = l["q"] * 180 + 60 * np.sin(w + .8) + 35 * l["q"] * u; d = f * np.cos(w * .9) + (1 - f) * .55
    h = (g + 90) % 180 - 90; g = g + (np.clip(h, -24, 24) - h) * (1 - f)      # chạm đất thì nằm ngang
    return x, y, g, (abs(d) + .12) / 1.12 * (1 if d >= 0 else -1), s > T
def vi_tri_chinh(t):
    s = CHINH["t1"] - t
    if s > 3: return None
    s = max(0, s); f = muot(s / .7); w = s * 2.3
    return CHINH["x1"] + 95 * np.sin(w) + 60 * s, CHINH["y1"] - 330 * s, -12 + 45 * np.sin(w), f * (.35 + .65 * abs(np.cos(w))) + (1 - f) * .6, s == 0

class gon_anh: pass
def gon(im, m):
    """Chỉ giữ dải hàng có chữ cho nhẹ bộ nhớ."""
    h = np.where(m[..., 0].max(1) > .002)[0]; g = gon_anh(); g.dai = (int(h[0]), int(h[-1]) + 1); c = np.s_[g.dai[0]:g.dai[1]]; g.a = im[c].astype(np.float32).copy(); return g, m[c].astype(np.float32).copy()

class Dung:
    def __init__(s):
        s.im = doc(P / "canh_01.png"); assert s.im.shape[:2] == (H, W); s.nguoi = mat_na(); s.la = la_mau(s.im)
        s.xa = 1 - muot(cv2.GaussianBlur(cv2.dilate(s.nguoi, np.ones((25, 25))), (0, 0), 10) * 1.2)
        k = np.zeros((H, W), np.uint8)          # vùng thân và nhánh to: đứng yên
        cv2.fillPoly(k, [np.array([(1130, 0), (1230, 520), (1300, 760), (1310, 1500), (1180, 2100), (1530, 2300), (1530, 0)], np.int32)], 255); s.than = 1 - cv2.GaussianBlur(k, (0, 0), 28).astype(np.float32) / 255
        r = np.random.default_rng(5); n = cv2.GaussianBlur(r.standard_normal((400, 700)).astype(np.float32), (0, 0), 45); s.may = n / np.abs(n).max(); s.chu = [(a, b, *gon(im, m), *c) for a, b, im, m, *c in tao_chu()]; s.mi(); s.ne = [cv2.GaussianBlur(cv2.dilate(cv2.copyMakeBorder(c[3][..., 0], c[2].dai[0], OH - c[2].dai[1], 0, 0, cv2.BORDER_CONSTANT), np.ones((31, 31))), (0, 0), 14).astype(np.float16) for c in s.chu if len(c) == 4]
    def bien(s, X, Y, t):
        """Trường dịch chuyển tại các điểm (X, Y) của hình gốc."""
        g = gio(t); S = np.sin; o = np.zeros_like(X); dx, dy = o.copy(), o.copy(); lay = lambda m: cv2.remap(m, X, Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        tan = muot((900 - Y) / 160) * lay(s.than)
        if tan.max() > 0:
            w = muot((980 - X) / 850) * tan; sw = S(pi2 * t / 3.1) + .4 * S(pi2 * t / 1.9 + 1); dy += w * 13 * g * sw; dx += w * 6 * g * S(pi2 * t / 2.6 + .6)
            dx += tan * 3.6 * g * S(X / 47 + Y / 71 + t * 5.3); dy += tan * 4.2 * g * S(X / 61 - Y / 53 + t * 6.1 + 1)
        co = muot((Y - 2020) / 160) * lay(s.xa)
        if co.max() > 0: dx += co * 4.5 * g * (S(X / 130 + t * 2.4) + .5 * S(X / 57 + Y / 90 + t * 3.7))
        for x, y, rx, ry, ax, ay, ck, ph, theo in ((850, 1420, 260, 120, 6, 1.5, 2.3, 0, 1), (720, 1580, 75, 150, 7, 1, 1.9, .2, 1), (985, 1400, 90, 60, 7, 2, 1.7, .4, 1), (1085, 1590, 60, 150, 5, 1, 2.1, .6, 1), (880, 1600, 330, 330, 0, 4, 4.2, .1, 0), (1060, 1920, 210, 260, 0, 5, 4.2, 0, 0)):
            if x + rx < X[0, 0] or x - rx > X[0, -1]: continue
            m = muot(1 - np.sqrt(((X - x) / rx) ** 2 + ((Y - y) / ry) ** 2)) * (g if theo else 1); v = S(pi2 * (t / ck + ph)) + .3 * S(pi2 * (t / ck * 1.7 + ph)); dx += m * ax * v; dy += m * ay * v
        return X - dx, Y - dy
    def mi(s):
        """Mí mắt khép: tô da lên con mắt rồi vẽ đường mi cong; trả về hình nhỏ và bờ mi trên/dưới."""
        x0, y0, x1, y1 = s.o = (740, 1610, 960, 1730); a = s.im[y0:y1, x0:x1]; k = 4; h, w = a.shape[:2]; m = np.zeros((h, w), np.uint8); s.mat = [(795, 1676, 23, 18, 4), (904, 1665, 28, 18, -2)]
        for x, y, rx, ry, g in s.mat: cv2.ellipse(m, (x - x0, y - y0), (rx, ry), g, 0, 360, 255, -1)
        da = a.astype(np.float32); mau = lambda u, v: np.median(s.im[v - 4:v + 5, u - 5:u + 6].reshape(-1, 3), 0)
        for (x, y, rx, ry, g), t1, d1 in zip(s.mat, (mau(800, 1651), mau(875, 1645)), (mau(810, 1702), mau(895, 1697))): v = muot((np.arange(h) + y0 - y + ry) / (2 * ry))[:, None, None]; o = np.s_[:, max(0, x - rx - 4 - x0):x + rx + 4 - x0]; da[o] = t1 * (1 - v) + d1 * v
        mm = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None] / 255.; q = np.random.default_rng(1).normal(0, 2.5, (h, w, 1)); da = a * (1 - mm) + (da + cv2.GaussianBlur(q, (0, 0), .8)[..., None] * 1.5) * mm
        net = np.zeros((h * k, w * k), np.uint8)
        for x, y, rx, ry, g in s.mat:
            u = np.linspace(-1, 1, 60); xs = x - x0 + u * rx * .74; ys = y - y0 + 6 + 6.5 * (1 - u ** 2) + np.tan(np.deg2rad(g)) * u * rx * .74
            for a1, b1, e in zip(xs, ys, u): cv2.circle(net, (int(a1 * k), int(b1 * k)), max(2, int(k * (1.9 - 1.1 * abs(e) ** 2))), 255, -1)
        net = cv2.resize(net, (w, h), interpolation=cv2.INTER_AREA)[..., None] / 255. * .92; s.da = da; s.nham = da * (1 - net) + np.array([28, 42, 62.]) * net; s.mm = m
    def hinh(s, t):
        """Hình gốc tại giây t, kể cả lúc chớp mắt."""
        c = max(float(np.interp(t - l, [0, .12, .22, .42], [0, 1, 1, 0])) for l in CHOP)
        if c <= 0: return s.im
        x0, y0, x1, y1 = s.o; im = s.im.copy(); yy = np.mgrid[y0:y1, x0:x1][0].astype(np.float32); m = np.zeros(yy.shape, np.float32)
        xx = np.mgrid[y0:y1, x0:x1][1].astype(np.float32); vien = np.zeros(yy.shape, np.float32)
        for x, y, rx, ry, g in s.mat:
            e = np.clip((xx - x) / rx, -1, 1); mep = y - ry * .75 + c * (6 + ry * .75) + (2 * c - 1) * 6.5 * (1 - e ** 2) + np.tan(np.deg2rad(g)) * e * rx; tr = np.abs(xx - x) < rx + 3
            m = np.maximum(m, muot((mep + 2 - yy) / 3) * tr); vien = np.maximum(vien, np.exp(-((yy - mep) / 1.7) ** 2) * muot((1 - np.abs(e)) * 4) * tr)
        if c >= 1: m[:] = 1; vien[:] = 0
        m = (m * cv2.GaussianBlur(s.mm, (0, 0), 1.5) / 255.)[..., None]; q = im[y0:y1, x0:x1]; n = (vien * .9)[..., None] * min(1, (1 - c) * 6 + (c < 1)); im[y0:y1, x0:x1] = ((q * (1 - m) + (s.nham if c >= 1 else s.da) * m) * (1 - n) + np.array([28, 42, 62.]) * n).clip(0, 255).astype(np.uint8); return im
    def la_ve(s, o, che, cam, vt, co, mau):
        x, y, g, d, nam = vt; cx, cy, w = cam; z = OW / w; ox, oy = (x - cx) * z + OW / 2, (y - cy) * z + OH / 2; R = int(110 * co * z) + 3; x0, y0, x1, y1 = max(0, int(ox) - R), max(0, int(oy) - R), min(OW, int(ox) + R), min(OH, int(oy) + R)
        if x1 - x0 < 4 or y1 - y0 < 4: return
        c, m, tam = s.la; a = np.deg2rad(g); r = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) @ np.diag([1, d]) * co * z
        if nam: r = np.diag([1, .6]) @ np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) * co * z
        A = np.hstack([r, (np.array([ox - x0, oy - y0]) - r @ tam)[:, None]]).astype(np.float32); kt = (x1 - x0, y1 - y0); q = o[y0:y1, x0:x1]; ch = che[y0:y1, x0:x1]
        if nam: B = A.copy(); B[:, 2] += (5 * z, 9 * z); q *= 1 - (cv2.GaussianBlur(cv2.warpAffine(m, B, kt), (0, 0), 2.5 * z) * .32 * ch)[..., None]
        k = (cv2.warpAffine(m, A, kt, flags=cv2.INTER_AREA) * ch)[..., None]; l = cv2.warpAffine(c, A, kt, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * np.array([1, .93 + .1 * mau, 1.06 - .22 * mau]); q += (l - q) * k
    def le(s, o, cam, t):
        """Giọt nước mắt mới lăn xuống má (cận mặt)."""
        u = max([(t - l) / 2.1 for l in LE if t > l] or [0], key=lambda q: 0 < q < 1)
        if not 0 < u < 1: return
        v = u ** 1.5; x, y = np.interp(v, [0, .3, 1], [930, 937, 929]), np.interp(v, [0, .3, 1], [1682, 1712, 1775]); cx, cy, w = cam; z = OW / w; ox, oy = (x - cx) * z + OW / 2, (y - cy) * z + OH / 2
        a = float(min(1, u * 8, (1 - u) * 7)); r = 5.2 * z; k = int(r * 4); i, j = int(ox), int(oy); yy, xx = np.mgrid[-k:k, -k:k].astype(np.float32); xx -= ox - i; yy -= oy - j
        d = np.sqrt((xx / np.where(yy < 0, 1 - .55 * np.clip(-yy / (2.1 * r), 0, 1), 1)) ** 2 + (yy / np.where(yy < 0, 2.1, 1.1)) ** 2) / r; q = o[j - k:j + k, i - k:i + k]
        q += (np.array([228, 236, 244.]) - q) * (muot((1 - d) * 3) * .78 * a)[..., None]; q += (np.array([105, 125, 165.]) - q) * (np.exp(-((d - .95) / .13) ** 2) * .55 * a)[..., None]; q += (255 - q) * (np.exp(-((xx + r * .3) ** 2 + (yy - r * .1) ** 2) / (r * .3) ** 2) * .9 * a)[..., None]
    def __call__(s, t):
        cam = cx, cy, w = may(t); z = w / OW; X, Y = np.meshgrid((np.arange(OW, dtype=np.float32) - OW / 2 + .5) * z + cx, (np.arange(OH, dtype=np.float32) - OH / 2 + .5) * z + cy)
        mx, my = s.bien(X, Y, t); mx, my = mx.astype(np.float32), my.astype(np.float32); o = cv2.remap(s.hinh(t), mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32); ng = cv2.remap(s.nguoi, mx, my, cv2.INTER_LINEAR); sau = 1 - muot(ng * 1.6)
        for (a, b, *_), n in zip(s.chu, s.ne): sau *= 1 - .85 * muot((t - a + .4) / .7) * muot((b - t) / .5) * np.minimum(n * 1.3, 1)     # lá tránh chữ
        s.le(o, cam, t)
        for l in LA:
            v = vi_tri(l, t)
            if v:
                cu = t - l["t0"] - (l["dat"] - l["y"]) / l["v"] - 14      # lá nằm lâu thì mờ dần, cỏ không bị kín lá
                if cu < 2: s.la_ve(o, sau if cu < 0 else sau * (1 - cu / 2), cam, v, l["co"], l["mau"])
        v = vi_tri_chinh(t)
        if v: s.la_ve(o, np.ones((OH, OW), np.float32), cam, v, CHINH["co"], .5)
        b = cv2.remap(s.may, X / 9 + 40 + t * 9, Y / 9 + 30, cv2.INTER_LINEAR); am = muot((t - (CAU[13][0] - 1 if KE else 18.5)) / 4)    # bóng mây lướt nhẹ, cuối ấm dần
        o *= (1 + .05 * b * (1 - .5 * am))[..., None] * np.array([1 - .05 * am, 1, 1 + .035 * am], np.float32)
        for a, b, im, m, *nhanh in s.chu:
            k = muot((t - a) / (.12 if nhanh else .7)) * muot((b - t) / (.1 if nhanh else .5))
            if k > 0: y0, y1 = im.dai; q = o[y0:y1]; q += (im.a - q) * (m * k)
        return o.clip(0, 255).astype(np.uint8)

def tao_chu():
    f = lambda co, dam=600: (lambda q: (q.set_variation_by_axes([dam]), q)[1])(ImageFont.truetype(str(G / "studio/public/fonts/Lora-Italic.ttf"), co)); ra = []
    ds = [(.5, 5.5, "“Mẹ ơi, đáng lẽ con", 590, 76, 0), (1.3, 5.5, "không nên được sinh ra", 690, 76, 0), (2.1, 5.5, "trên đời này.", 790, 76, 0),
          (13, 22.3, "Ai đã ở trên đời", 545, 72, 0), (14, 22.3, "tức là người đó xứng đáng", 637, 72, 0), (15, 22.3, "được sinh ra con ạ.", 729, 72, 0), (18.3, 22.3, "Con cũng thế.”", 838, 84, 1),
          (22.8, 99, "Cây cam ngọt của tôi", 640, 84, 1), (23.4, 99, "José Mauro de Vasconcelos", 755, 50, 0)]
    if KE:
        a0, a1, a12, a13 = CAU[0], CAU[1], CAU[12], CAU[13]; h = a1[0] - .1; q = a13[1] + 1.0; d0 = a0[1] - a0[0]; d2 = a12[1] - a12[0]
        ds = [(a0[0] - .3, h, "“Mẹ ơi, đáng lẽ con", 590, 76, 0), (a0[0] + d0 * .33, h, "không nên được sinh ra", 690, 76, 0), (a0[0] + d0 * .7, h, "trên đời này.", 790, 76, 0),
              (a1[0] + (a1[1] - a1[0]) * .55, CAU[2][0] - .35, "Cây cam ngọt của tôi", 640, 84, 1), (a1[0] + (a1[1] - a1[0]) * .7, CAU[2][0] - .35, "José Mauro de Vasconcelos", 755, 50, 0),
              (a12[0] - .2, q, "Ai đã ở trên đời", 545, 72, 0), (a12[0] + d2 * .3, q, "tức là người đó xứng đáng", 637, 72, 0), (a12[0] + d2 * .66, q, "được sinh ra con ạ.", 729, 72, 0), (a13[0] - .2, q, "Con cũng thế.”", 838, 84, 1),
              (q + .5, 999, "Cây cam ngọt của tôi", 640, 84, 1), (q + .9, 999, "José Mauro de Vasconcelos", 755, 50, 0)]
    for a, b, c, y, co, nhan in ds:
        ft = f(co, 700 if nhan else 600); im = Image.new("L", (OW, OH)); d = ImageDraw.Draw(im); r = d.textlength(c, ft); assert r < 880, (c, r)
        d.text((475 - r / 2, y), c, 255, ft); sang = np.minimum(np.asarray(im.filter(ImageFilter.GaussianBlur(14)), np.float32) / 255 * 1.5, .85); chu = np.asarray(im, np.float32) / 255
        mau = np.array((30, 62, 150) if nhan else (28, 44, 72), np.float32); m = 1 - (1 - chu) * (1 - sang); nen = np.array((232, 244, 250), np.float32)
        ra.append((a, b, (mau * chu[..., None] + nen * ((1 - chu) * sang)[..., None]) / np.maximum(m, 1e-4)[..., None], m[..., None]))
    if KE: ra += phu_de()
    return ra

NGAT = ["Nói ra câu ấy,|là một cậu bé mới năm, sáu tuổi,|trong cuốn sách|Cây cam ngọt của tôi.", "Nhà nghèo,|cậu lại nghịch ngợm,|nên hay bị đòn.", "Người lớn gọi cậu là con quỷ nhỏ.|Nghe mãi,|cậu cũng tin là thật.",
    "Cậu chẳng biết tâm sự cùng ai,|ngoài một cây cam bé xíu|ở sân sau.", "Rồi một ngày,|cậu gặp ông Bồ.", "Ông không thấy con quỷ nào cả.|Ông chỉ thấy một đứa trẻ|giàu tình cảm,|và thương cậu như con.", "Nhờ ông, cậu mới hiểu,|thế nào là được yêu thương.",
    "Nhưng rồi, một tai nạn|mang ông đi mãi.|Cây cam nhỏ, cũng không còn.", "Cậu bé đau lòng, đến ngã bệnh.", "Vậy mà sự dịu dàng ông để lại,|vẫn theo cậu suốt cả cuộc đời.", "Còn bạn, nếu có lúc nào|bạn cũng nghĩ như cậu bé ấy,|thì trong sách,|có một câu trả lời dành cho bạn."]
def phu_de():
    """Phụ đề 3-7 chữ một dòng, chữ trắng viền nâu, chạy theo giọng."""
    ft = ImageFont.truetype(str(G / "studio/public/fonts/Baloo2.ttf"), 60); ft.set_variation_by_axes([700]); ra = []
    for (a, b, l), z in zip(CAU[1:12], NGAT):
        assert z.replace("|", " ") == l, z; nh = [q.split() for q in z.split("|")]
        dau = 0.; tl = [len(c) + (.9 if c[-1][-1] in ".:" else .45 if c[-1][-1] == "," else 0) for c in nh]; tl[-1] = len(nh[-1]); T = sum(tl)
        for c, n in zip(nh, tl):
            x = " ".join(c).rstrip(","); s0, s1 = a + (b - a) * dau / T, a + (b - a) * (dau + n) / T; dau += n; im = Image.new("L", (OW, OH)); v = Image.new("L", (OW, OH)); r = ft.getlength(x); assert r < 960, (x, r)
            for k, sw in ((im, 0), (v, 7)): ImageDraw.Draw(k).text((OW / 2 - r / 2, 1390), x, 255, ft, stroke_width=sw)
            m = np.asarray(v, np.float32)[..., None] / 255; q = np.asarray(im, np.float32)[..., None] / 255; ra.append((s0 - .06, s1 + (.25 if c is nh[-1] else -.06), 255 * q + np.array([28, 42, 66.], np.float32) * (1 - q), m, 1))
    return ra

def tieng(p):
    from scipy.signal import butter, sosfilt; import soundfile as sf
    sr = 48000; n = int(DAI * sr); r = np.random.default_rng(8); t = np.arange(n) / sr; g = np.interp(t, np.arange(0, DAI, .1), [gio(k) for k in np.arange(0, DAI, .1)]); k = []
    loc = lambda x, a, b: sosfilt(butter(2, [a, b], "band", fs=sr, output="sos"), x)
    for c in range(2):
        x = r.standard_normal(n); u = 1 + .35 * np.sin(pi2 * t / 3.7 + c) + .2 * np.sin(pi2 * t / 1.9 + 2 * c); thoi = (loc(x, 90, 420) * 1.6 + loc(x, 400, 1100) * .35 * g) * g * u
        hat = np.convolve((r.uniform(size=n) < 260 / sr) * r.uniform(.2, 1, n) ** 3, np.exp(-np.arange(1400) / 260), "full")[:n]; la = loc(r.standard_normal(n) * hat, 2200, 8500) * g ** 1.6 * u; k.append(thoi * .5 + la * 1.1)
    y = np.stack(k, 1); y *= np.minimum(np.minimum(t / .8, (DAI - t) / 1.5), 1)[:, None]; sf.write(p, y / np.abs(y).max() * .6, sr)

def doan(i, n):
    d = Dung(); F = round(DAI * FPS); ff = subprocess.Popen([FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-threads", "2", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(TAM / f"_{i}.mp4")], stdin=subprocess.PIPE)
    for f in range(F * i // n, F * (i + 1) // n): ff.stdin.write(d(f / FPS).tobytes())
    ff.stdin.close(); assert ff.wait() == 0

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "xem":
        d = Dung(); [cv2.imencode(".jpg", d(float(t)))[1].tofile(TAM / f"k{float(t):05.2f}.jpg") for t in a[1:]]
    elif a and a[0] == "doan": doan(int(a[1]), int(a[2]))
    elif a and a[0] == "tieng": pass
    else:
        mat_na(); n = 9; from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(3) as ex: assert all(p.returncode == 0 for p in ex.map(lambda i: subprocess.run([sys.executable, __file__, "doan", str(i), str(n)] + ["--ke"] * KE), range(n)))
        (TAM / "ds.txt").write_text("".join(f"file '_{i}.mp4'\n" for i in range(n))); tieng(TAM / "gio.wav"); nh = a[a.index("--nhac") + 1] if "--nhac" in a else None
        loc = "[1:a]loudnorm=I=-27:TP=-3[g];[2:a]afade=t=in:d=1,afade=t=out:st=%g:d=2,loudnorm=I=-15:TP=-1.5[n];[g][n]amix=2:normalize=0[a]" % (DAI - 2) if nh else "[1:a]loudnorm=I=-20:TP=-2[a]"
        if KE: nh = str(P / "ke.wav"); loc = "[1:a]volume=%s[g];[2:a]acompressor=threshold=-20dB:ratio=1.6:attack=15:release=200,loudnorm=I=-15:TP=-2:LRA=11,aresample=48000[n];[g][n]amix=2:normalize=0:duration=first[a]" % .16
        subprocess.run([FF, "-y", "-v", "error", "-f", "concat", "-i", str(TAM / "ds.txt"), "-i", str(TAM / "gio.wav"), *(["-i", nh] if nh else []), "-filter_complex", loc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(DAI), "-movflags", "+faststart", str(RA)], check=True); print("xong", RA)
