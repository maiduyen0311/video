"""Tập đáy đại dương (daiduong01): Robot Cá Mập lặn từ mặt nước xuống 10.935 m. Dựng từ hình tĩnh Flow, một giọng kể.
python sv04_cat.py                           cắt nền, chuẩn bị hình (một lần)
python sv04_daiduong.py xem [giây ...]       bảng xem thử ở daiduong01/_preview/xem*.jpg
python sv04_daiduong.py dung [a b] [tiep]    ra daiduong01/daiduong01-dai-16x9.mp4   ·   bia: ảnh bìa
Không phóng to dần, không chữ thoại, chuyển cảnh hòa dần. Giọng đọc giữ nguyên bản: chỉ chỉnh to nhỏ đều cả bài, không nén, không lọc."""
import sys, os, math, json, random, subprocess, functools
from concurrent.futures import ProcessPoolExecutor
import numpy as np, skia
from PIL import Image, ImageDraw
import imageio_ffmpeg
from ve import text, text_w, fill, stroke, rrect, clamp, smooth, eback, lerp, to_array, radgrad, lingrad

GOC = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")); TAP = os.path.join(GOC, "daiduong01")
FL, SAN, PV = (os.path.join(TAP, x) for x in ("flow", "san", "_preview"))
FF = imageio_ffmpeg.get_ffmpeg_exe(); W, H, FPS, SR = 1920, 1080, 30, 44100
TL = json.load(open(os.path.join(TAP, "audio", "timeline.json"), encoding="utf-8")); L = TL["lines"]; DUR = TL["dur"]
t0 = lambda i: L[i]["t0"]
t1 = lambda i: L[i]["t1"]
def tu(i, chu, d=0.0, n=1):
    """Thời điểm chữ `chu` (lần thứ n) được đọc trong câu i."""
    for a, _, w in L[i]["words"]:
        if w.lower().strip(".,!?") == chu:
            n -= 1
            if n == 0: return a + d
    raise KeyError((i, chu, [w for *_, w in L[i]["words"]]))
VANG, DAM, TRANG = (255, 212, 96), (18, 52, 78), (255, 255, 255)

# ---------------------------------------------------------------- hình
@functools.lru_cache(20)
def anh(k):
    if k == "CV21": p = os.path.join(GOC, "cavoi01", "flow", "H21.png")
    elif k == "THAT": p = f"{TAP}/mau/bach-tuoc-that-1.jpg"
    else: p = f"{SAN}/{k}.png"; p = p if os.path.exists(p) else f"{FL}/{k}.png"
    im = Image.open(p).convert("RGBA"); dac = k[0] not in "KR" and k != "NUI"
    if dac and im.width > 2400: im = im.resize((2400, 1350), Image.LANCZOS)
    a = np.asarray(im)[..., [2, 1, 0, 3]].copy()
    if not dac: a[..., :3] = (a[..., :3].astype(np.uint16) * a[..., 3:] + 127) // 255
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.ColorType.kBGRA_8888_ColorType, alphaType=skia.AlphaType.kOpaque_AlphaType if dac else skia.AlphaType.kPremul_AlphaType).withDefaultMipmaps()
LIN1 = skia.SamplingOptions(skia.FilterMode.kLinear)
LIN = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
MO = lambda r: skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r)
def chu(cv, s, x, y, co, c=TRANG, a=255, align="c"): text(cv, s, x, y, co, c, outline=max(5, co // 9), oc=DAM, a=a, align=align)

# thân uốn / khớp xoay (tọa độ 0..1 của ảnh gốc), như tập cá voi
BOI = {"H18": [((.17, .70), (.61, .44), .020, .16)], "CV21": [((.09, .58), (.93, .385), .028, .2)], "H19": [((.40, .55), (.75, .27), .010, .12)], "H10": [((.35, .50), (.86, .47), .012, .3)], "H11": [((.36, .45), (.72, .62), .008, .2)]}
KHOP = {"H02": [((.415, .425), (.468, .345), .035, 9, 3.2, 0)], "H04": [((.18, .55), (.15, .86), .05, 5, 1.8, 0)], "H06": [((.17, .62), (.13, .88), .05, 4, 1.4, 0)],
        "H16": [((.395, .385), (.52, .45), .06, 13, 2.6, 0), ((.225, .345), (.16, .36), .03, 13, 2.6, 3.14)], "H18": [((.31, .67), (.38, .72), .05, 11, 2.2, 0)],
        "H19": [((.44, .47), (.355, .28), .10, 8, 1.7, 0), ((.60, .52), (.69, .62), .09, 8, 1.7, 3.0), ((.62, .42), (.74, .27), .05, 7, 1.2, 1)],
        "H10": [((.72, .50), (.85, .47), .10, 7, 2.3, 0), ((.355, .28), (.225, .27), .06, 6, 1.9, 1), ((.545, .46), (.62, .47), .06, 9, 2.5, 2)],
        "CV21": [((.31, .57), (.41, .69), .05, 8, 1.8, 1)]}
def bien_dang(k, fx, fy, t):
    X, Y = fx, fy * 9 / 16; dx = np.zeros_like(X); dy = np.zeros_like(X); q = lambda p: (p[0], p[1] * 9 / 16)
    for d, c, A, r in BOI.get(k, ()):
        (x0, y0), (x1, y1) = q(d), q(c); vx, vy = x1 - x0, y1 - y0; l = math.hypot(vx, vy); vx, vy = vx / l, vy / l
        u = ((X - x0) * vx + (Y - y0) * vy) / l; v = (Y - y0) * vx - (X - x0) * vy; g = np.exp(-(v / (r * 9 / 16)) ** 4) * np.clip((u + .25) / .25, 0, 1) * np.clip((1.3 - u) / .22, 0, 1)
        b = A * (.10 + .90 * np.clip(u, 0, 1.1) ** 2) * np.sin(t * 1.9 - 2.2 * u) * g; dx += -vy * b; dy += vx * b
    for a, b, r, do_, nhip, pha in KHOP.get(k, ()):
        (x0, y0), (x1, y1) = q(a), q(b); vx, vy = x1 - x0, y1 - y0; l = math.hypot(vx, vy); vx, vy = vx / l, vy / l
        u = ((X - x0) * vx + (Y - y0) * vy) / l; v = (Y - y0) * vx - (X - x0) * vy; g = np.clip(u / .35, 0, 1) * np.clip((1.45 - u) / .35, 0, 1) * np.exp(-(v / r) ** 4)
        th = math.radians(do_) * math.sin(t * nhip + pha) * g; dx += -(Y - y0) * th; dy += (X - x0) * th
    return dx, dy

def tam_giac(cv, im, gx, gy, sx, sy, p):
    ny, nx = gx.shape[0] - 1, gx.shape[1] - 1; v = np.stack([gx, gy], -1).reshape(-1, 2); q = np.stack([sx, sy], -1).reshape(-1, 2); n = nx + 1
    i = (np.arange(ny)[:, None] * n + np.arange(nx)).ravel(); idx = np.stack([i, i + 1, i + n, i + 1, i + n + 1, i + n], -1).ravel()
    ve = skia.Vertices(skia.Vertices.kTriangles_VertexMode, [skia.Point(*map(float, a)) for a in v], [skia.Point(*map(float, a)) for a in q], None, idx.tolist())
    p.setShader(im.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, LIN if im.width() < 2000 else LIN1)); cv.drawVertices(ve, p, skia.BlendMode.kDst)

def luoi(cv, im, o, t, u, ma, k):
    """Vẽ hình phủ khung qua lưới điểm: trôi chậm + gợn nước + quẫy."""
    cx, cy, z = o.get("khung", (.5, .5, 1.0)); z *= 1.07; w, h = im.width(), im.height(); s = max(W / w, H / h) * z
    rx, ry = w - W / s, h - H / s; huong = 1 if ma % 2 else -1
    x0 = clamp(cx * w - W / s / 2, 0, rx); y0 = clamp(cy * h - H / s / 2, 0, ry)
    if not o.get("yen"): x0 = clamp(x0 + huong * (u - .5) * .045 * W / s, 0, rx); y0 = clamp(y0 + math.sin(u * 3 + ma) * .008 * H / s, 0, ry)
    cv.save(); cv.scale(s, s); cv.translate(-x0, -y0); cv.drawImage(im, 0, 0, LIN1); cv.restore()
    dong = k in BOI or k in KHOP; A = o.get("nuoc", 0)
    if not (A or dong): return x0, y0, s
    nx, ny = (64, 36) if dong else (32, 18)
    gx, gy = np.meshgrid(np.linspace(-24, W + 24, nx + 1), np.linspace(-24, H + 24, ny + 1)); sx = gx / s + x0; sy = gy / s + y0
    if dong: dx, dy = bien_dang(k, sx / w, sy / h, t); gx = gx + dx * w * s; gy = gy + dy * w * s
    gx = gx + A * np.sin(gy / 170 + t * 1.1) + A * .5 * np.sin(gx / 260 - t * .8); gy = gy + A * np.sin(gx / 230 + t * .9)
    tam_giac(cv, im, gx, gy, sx, sy, skia.Paint()); return x0, y0, s

# ---------------------------------------------------------------- Robot Cá Mập
ROB = {"R01": (.135, (.885, .80)), "R02": (.13, (.775, .81)), "R03": (.14, (.885, .70)), "R04": (.145, (.925, .56))}      # khớp đuôi, đèn
def robot(cv, k, x, y, w, t, flip=False, rot=0, toi=0, den=False, a=1.0, dai=900, chuc=.16):
    """(x, y): giữa thân. den: luồng đèn trước mũi; chuc: độ chúc của luồng đèn."""
    im = anh(k); iw, ih = im.width(), im.height(); s = w / iw; khop, (lx, ly) = ROB[k]; cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(-s if flip else s, s); cv.translate(-iw / 2, -ih / 2)
    if a < 1: cv.saveLayerAlpha(None, int(255 * a))
    if den:
        nx, ny = lx * iw + 20, ly * ih; d = dai / s; c = skia.Path(); c.moveTo(nx, ny - 26); c.lineTo(nx + d, ny + d * (chuc - .30)); c.lineTo(nx + d, ny + d * (chuc + .30)); c.lineTo(nx, ny + 26); c.close(); g = 1 + .04 * math.sin(t * 7)
        cv.drawPath(c, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus, MaskFilter=MO(24 / s), Shader=skia.GradientShader.MakeRadial((nx, ny), d, [skia.ColorSetARGB(int(135 * g), 255, 236, 176), skia.ColorSetARGB(0, 255, 232, 160)])))
    fx, fy = np.meshgrid(np.r_[np.linspace(0, khop, 7)[:-1], np.linspace(khop, 1, 20)], np.linspace(0, 1, 13)); q = .5 * (1 - math.cos(t * 4.6))
    px = np.where(fx < khop, khop + (fx - khop) * (1 - .45 * q), fx); py = fy + .012 * np.sin(t * 2.3 - 3 * fx) * (1 - fx)
    p = skia.Paint(AntiAlias=True)
    if toi > .01: p.setColorFilter(skia.ColorFilters.Blend(skia.ColorSetARGB(int(255 * toi), 6, 22, 44), skia.BlendMode.kSrcATop))
    tam_giac(cv, im, px * iw, py * ih, fx * iw, fy * ih, p)
    if den: cv.drawCircle(lx * iw, ly * ih, 60, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus, Color=skia.ColorSetARGB(110, 255, 236, 170), MaskFilter=MO(30)))
    if a < 1: cv.restore()
    cv.restore()

def diem(k, x, y, w, fx, fy, flip=False):
    """Điểm (fx, fy) trên hình robot -> tọa độ khung."""
    im = anh(k); return x + (fx - .5) * w * (-1 if flip else 1), y + (fy - .5) * w * im.height() / im.width()

# ---------------------------------------------------------------- hiệu ứng nhỏ
def bot(cv, t, n):
    r = random.Random(5)
    for _ in range(int(16 * n)):
        x, v, q, z, pha = r.random() * W, r.uniform(40, 120) * (1 + .3 * n), r.random() * 1300, r.uniform(3, 13), r.random() * 6
        y = H + 60 - (q + v * t) % 1240; xx = x + 14 * math.sin(t * 1.7 + pha)
        cv.drawCircle(xx, y, z, stroke((235, 250, 255), 2, 130)); cv.drawCircle(xx - z * .35, y - z * .35, z * .25, fill(TRANG, 150))
def tuyet(cv, t, n=1.0):
    """Tuyết biển: hạt li ti rơi chậm trong vùng tối."""
    r = random.Random(9)
    for _ in range(int(60 * n)): x, y, z, p = r.random(), r.random(), r.uniform(.35, 1), r.random() * 6; cv.drawCircle((x * 2000 + 16 * math.sin(t * .5 + p)) % 2000 - 40, (y * 1140 + 26 * z * t) % 1140 - 30, 1.2 + 2.2 * z, fill((225, 240, 250), int(110 * z)))
def mui_ten(cv, x0, y0, x1, y1, c=VANG, w=12, a=255):
    g = math.atan2(y1 - y0, x1 - x0); d = w * 2.6; p = skia.Path(); p.moveTo(x1, y1); p.lineTo(x1 - d * math.cos(g - .55), y1 - d * math.sin(g - .55)); p.lineTo(x1 - d * math.cos(g + .55), y1 - d * math.sin(g + .55)); p.close(); q = (x1 - d * .7 * math.cos(g), y1 - d * .7 * math.sin(g))
    for cc, ww in ((DAM, 8), (c, 0)):
        cv.drawLine(x0, y0, *q, stroke(cc, w + ww, a)); cv.drawPath(p, fill(cc, a)); (cv.drawPath(p, stroke(cc, ww, a)) if ww else None)
def ep(cv, cx, cy, rx, ry, t, n=10, vao=True, a=255, dai=80):
    """Vòng mũi tên ép vô (hoặc đẩy ra) quanh một vật."""
    for i in range(n):
        g = 2 * math.pi * i / n + .3; q = 14 * math.sin(t * 4); u, v = math.cos(g), math.sin(g); xa, ya, xb, yb = cx + u * (rx + dai + q), cy + v * (ry + dai + q), cx + u * (rx + q), cy + v * (ry + q)
        mui_ten(cv, xa, ya, xb, yb, a=a) if vao else mui_ten(cv, xb, yb, xa, ya, (150, 226, 240), a=a)
def chi(cv, t, ts, x, y, lx, ly, s, co=40):
    """Chú thích có đường chỉ: (x, y) điểm chỉ, (lx, ly) chỗ đặt chữ."""
    q = smooth((t - ts) / .35)
    if q <= 0: return
    a = int(255 * q); cv.drawLine(x, y, lerp(x, lx, q), lerp(y, ly, q), stroke(DAM, 10, a)); cv.drawLine(x, y, lerp(x, lx, q), lerp(y, ly, q), stroke(TRANG, 4, a)); cv.drawCircle(x, y, 12, fill(DAM, a)); cv.drawCircle(x, y, 8, fill(VANG, a))
    w = text_w(s, co) / 2 + 26; cv.drawPath(rrect(lx - w, ly - co * .78, lx + w, ly + co * .72, 20), fill((12, 44, 68), int(235 * q))); cv.drawPath(rrect(lx - w, ly - co * .78, lx + w, ly + co * .72, 20), stroke(VANG, 4, a)); text(cv, s, lx, ly + co * .33, co, TRANG, a=a)
def tron(cv, x, y, r, ve_, z=1.0):
    """Khung tròn viền trắng, bên trong vẽ bằng hàm ve_(cv) với gốc ở tâm."""
    if z <= .02: return
    cv.save(); cv.translate(x, y); cv.scale(z, z); p = skia.Path(); p.addCircle(0, 0, r); cv.save(); cv.clipPath(p, True); ve_(cv); cv.restore(); cv.drawCircle(0, 0, r, stroke(TRANG, 12)); cv.drawCircle(0, 0, r + 8, stroke(DAM, 5)); cv.restore()
def cat_tron(k, fx, fy, z):
    """Nội dung khung tròn: cắt từ ảnh k quanh (fx, fy), nửa bề ngang cắt = z (theo bề ngang ảnh)."""
    def f(cv, r=160): im = anh(k); s = r / (z * im.width()); cv.scale(s, s); cv.drawImage(im, -fx * im.width(), -fy * im.height(), LIN)
    return f

def chai(cv, t, mo_):
    """Chai nước ngọt: chưa mở thì yên, mở nắp thì sủi bọt trào ra."""
    cv.drawRect(skia.Rect(-300, -300, 300, 300), fill((250, 241, 220))); cv.drawOval(skia.Rect(-90, 178, 90, 206), skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(60, 90, 60, 30), MaskFilter=MO(8)))
    cv.save(); cv.rotate(0 if mo_ else 7 * math.sin(t * 24)); p = skia.Path(); p.moveTo(-26, -120); p.lineTo(26, -120); p.lineTo(26, -80); p.cubicTo(30, -40, 72, -36, 72, 10); p.lineTo(72, 170); p.quadTo(72, 192, 50, 192); p.lineTo(-50, 192); p.quadTo(-72, 192, -72, 170); p.lineTo(-72, 10); p.cubicTo(-72, -36, -30, -40, -26, -80); p.close()
    cv.drawPath(p, lingrad((-72, 0), (72, 0), (224, 122, 52), (180, 78, 30))); cv.save(); cv.clipPath(p, True); r = random.Random(3)
    for _ in range(46 if mo_ else 12): x, v, q, z = r.uniform(-64, 64), r.uniform(60, 200) * (1 if mo_ else .25), r.random() * 300, r.uniform(3, 9); cv.drawCircle(x, 190 - (q + v * t) % 300, z, fill((255, 240, 214), 190))
    cv.drawRect(skia.Rect(-80, 40, 80, 110), fill((250, 246, 236))); text(cv, "NƯỚC NGỌT", 0, 82, 21, (180, 78, 30)); cv.drawRect(skia.Rect(-58, -20, -44, 180), fill(TRANG, 90)); cv.restore(); cv.drawPath(p, stroke((74, 46, 28), 6))
    if mo_:
        r = random.Random(4)
        for _ in range(40):
            g, v, q = r.uniform(-.55, .55), r.uniform(.8, 1.5), r.random(); u = (q + v * t) % 1; cv.drawCircle(math.sin(g) * 210 * u, -120 - 190 * u * math.cos(g) + 150 * u * u, 13 * (1 - u) + 4, fill((255, 248, 232), int(235 * (1 - u * u)))); 
    else: cv.drawPath(rrect(-32, -146, 32, -112, 8), fill((206, 58, 48))); cv.drawPath(rrect(-32, -146, 32, -112, 8), stroke((74, 46, 28), 5))
    cv.restore()
def lon(cv, t, q):
    """Lon nước ngọt bị bóp lại; q: 0 nguyên, 1 móp."""
    cv.drawRect(skia.Rect(-300, -300, 300, 300), fill((250, 241, 220))); cv.drawOval(skia.Rect(-90, 146, 90, 174), skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(60, 90, 60, 30), MaskFilter=MO(8)))
    m = lambda y: 78 - q * (34 * math.exp(-((y + 30) / 34) ** 2) + 26 * math.exp(-((y - 62) / 30) ** 2)); ds = np.linspace(-130, 150, 30); p = skia.Path(); p.moveTo(-60, -146)
    p.lineTo(60, -146); [p.lineTo(m(y) + q * 7 * math.sin(y * .16), y) for y in ds]; p.lineTo(58, 160); p.lineTo(-58, 160); [p.lineTo(-m(y) + q * 9 * math.sin(y * .13 + 1), y) for y in ds[::-1]]; p.close()
    cv.drawPath(p, lingrad((-78, 0), (78, 0), (232, 84, 66), (170, 40, 40))); cv.save(); cv.clipPath(p, True); cv.drawRect(skia.Rect(-90, -20, 90, 50), fill((250, 246, 236))); cv.drawRect(skia.Rect(-52, -150, -36, 170), fill(TRANG, 90)); cv.drawRect(skia.Rect(-90, -150, 90, -128), fill((206, 210, 216))); cv.drawRect(skia.Rect(-90, 146, 90, 170), fill((206, 210, 216)))
    if q > .3: [cv.drawLine(x0, y0, x1, y1, stroke((74, 46, 28), 4, int(200 * q))) for x0, y0, x1, y1 in ((-40, -46, 6, -24), (6, -24, 44, -44), (-46, 70, -4, 56), (-4, 56, 40, 74))]
    cv.restore(); cv.drawPath(p, stroke((74, 46, 28), 6)); [mui_ten(cv, s * 170, y, s * (92 - 22 * q + 8 * math.sin(t * 5)), y, w=10) for s in (-1, 1) for y in (-40, 60)]
def may_bay(cv, x, y, s):
    cv.save(); cv.translate(x, y); cv.scale(s, s); f, v = fill((248, 248, 244)), stroke((60, 78, 96), 4)
    for ds, c in (([(-10, 4), (30, 4), (-34, 52), (-58, 52)], (206, 220, 230)), ([(-104, -10), (-78, -10), (-104, -46), (-122, -46)], (226, 92, 72))): p = skia.Path(); p.addPoly([skia.Point(*d) for d in ds], True); cv.drawPath(p, fill(c)); cv.drawPath(p, v)
    p = skia.Path(); p.moveTo(-120, -8); p.quadTo(-60, -24, 60, -24); p.quadTo(106, -22, 116, 0); p.quadTo(100, 16, 50, 16); p.lineTo(-60, 14); p.quadTo(-110, 8, -120, -8); p.close(); cv.drawPath(p, f); cv.drawPath(p, v); [cv.drawCircle(i * 22 - 50, -6, 5, fill((86, 146, 180))) for i in range(6)]; cv.restore()

# ---------------------------------------------------------------- boong tàu: hai anh em coi màn hình / vẫy tay
def lan_can(cv, y0, cao, w=20):
    for y in (y0, y0 + cao * .36, y0 + cao * .68): cv.drawLine(-20, y, W + 20, y, stroke((108, 124, 138), w if y == y0 else w * .6)); cv.drawLine(-20, y - 2, W + 20, y - 2, stroke((244, 246, 244), (w if y == y0 else w * .6) - 6))
    for x in range(110, W, 420): cv.drawLine(x, y0 + 6, x, y0 + cao, stroke((108, 124, 138), w * .9)); cv.drawLine(x - 2, y0 + 6, x - 2, y0 + cao, stroke((244, 246, 244), w * .9 - 6))
def san_go(cv, y0):
    cv.drawRect(skia.Rect(0, y0, W, H), lingrad((0, y0), (0, H), (178, 132, 88), (212, 168, 118))); cx = W / 2
    for i in range(-16, 17): cv.drawLine(cx + i * 90, y0, cx + i * 190, H, stroke((120, 82, 50), 3, 150))
    r = random.Random(2)
    for _ in range(40): x, y = r.random() * W, r.uniform(y0 + 12, H); l = r.uniform(20, 90); k = (x - cx) / 900; cv.drawLine(x, y, x + k * l * .8, y + l * .5, stroke((146, 102, 64), 2, 90))
    cv.drawRect(skia.Rect(0, y0 - 14, W, y0 + 6), fill((232, 236, 234))); cv.drawLine(0, y0 + 6, W, y0 + 6, stroke((100, 92, 84), 3))
MANH = [(1234, 313), (1583, 308), (1542, 639), (1189, 705)]                     # bốn góc màn hình trên K01
def coi(cv, t, man, chieu=None):
    """K01 ngồi coi màn hình trên boong. man: (ảnh, cx, cy, z) hoặc hàm vẽ khung 1920x1080."""
    lan_can(cv, 560, 250); san_go(cv, 810); im = anh("K01"); s = .80; x, y = 300, 1040 - im.height() * s
    cv.drawOval(skia.Rect(x + 20, 985, x + im.width() * s, 1062), skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(80, 70, 44, 24), MaskFilter=MO(14)))
    cv.save(); cv.translate(x, y); cv.scale(s, s * (1 + .003 * math.sin(t * 1.9))); cv.drawImage(im, 0, 0, LIN)
    p = skia.Path(); p.addPoly([skia.Point(*d) for d in MANH], True); dung = skia.Path(); dung.addPoly([skia.Point(*d) for d in [(1356, 615), (1450, 612), (1476, 760), (1340, 760)]], True)
    cv.save(); cv.clipPath(p, True); cv.clipPath(dung, skia.ClipOp.kDifference, True); m = skia.Matrix(); m.setPolyToPoly([skia.Point(0, 0), skia.Point(W, 0), skia.Point(W, H), skia.Point(0, H)], [skia.Point(*d) for d in MANH]); cv.concat(m)
    if callable(man): man(cv, t)
    else:
        k, cx, cy, z = man[:4]; luoi(cv, anh(k), dict(khung=(cx, cy, z), nuoc=5), t, .5, 0, k)
        if len(man) > 4: robot(cv, t=t, den=man[4].get("den", False), **{q: v for q, v in man[4].items() if q != "den"})
    cv.restore(); cv.drawPath(p, stroke((26, 34, 48), 6)); cv.restore()

# ---------------------------------------------------------------- bảng đua: thước sâu thật (tỉ lệ thẳng)
DUA = [("Lặn\ndu lịch", 40, (120, 210, 190)), ("Nín\nmột hơi", 253, (120, 210, 190)), ("Tàu ngầm\nKi lô", 300, (168, 184, 200)), ("Đeo\nbình hơi", 332, (120, 210, 190)), ("Thợ lặn\nchuyên nghiệp", 534, (120, 210, 190)), ("Tàu ngầm\nsâu nhất", 1020, (168, 184, 200)), ("Robot\nKaiko", 10911, (255, 196, 60)), ("Tàu lặn\nđặc biệt", 10934, (255, 150, 110))]
so = lambda v: f"{round(v):,}".replace(",", ".")
def bang(cv, t, ts, n, ten="AI XUỐNG SÂU TỚI ĐÂU?", ngan=.32):
    cv.drawRect(skia.Rect(0, 0, W, H), lingrad((0, 150), (0, H), (34, 120, 160), (4, 14, 34))); cv.drawRect(skia.Rect(0, 0, W, 236), fill((236, 244, 242))); y0, y1 = 236, 1000; Y = lambda m: y0 + (y1 - y0) * m / 10935
    p = skia.Path(); p.moveTo(0, y0); [p.lineTo(x, y0 + 5 * math.sin(x / 60 + t * 1.6)) for x in range(0, W + 20, 20)]; p.lineTo(W, y0 + 30); p.lineTo(0, y0 + 30); p.close(); cv.drawPath(p, fill((70, 160, 190))); cv.drawRect(skia.Rect(0, y1, W, H), fill((126, 104, 76))); cv.drawLine(0, y1, W, y1, stroke((214, 186, 140), 6))
    text(cv, ten, W / 2, 70, 54, (20, 70, 104))
    for m in range(2000, 10001, 2000): cv.drawLine(150, Y(m), W - 40, Y(m), stroke(TRANG, 2, 60)); text(cv, so(m) + " m", 136, Y(m) + 10, 28, (214, 232, 240), align="r")
    text(cv, "ĐÁY  10.935 m", W / 2, 1052, 36, (255, 244, 220))
    for i, (s, m, c) in enumerate(DUA[:n]):
        x = 262 + i * 212; q = smooth((t - ts - .25 - i * ngan) / (.5 if m < 2000 else 1.3)); a = int(255 * smooth((t - ts - .15 - i * ngan) / .3)); d = max(m * q, 1)
        ds = s.split("\n"); [text(cv, v, x, (140 if len(ds) > 1 else 160) + 38 * j, 31, (24, 60, 88), a=a) for j, v in enumerate(ds)]
        if a: cv.drawPath(rrect(x - 34, y0, x + 34, Y(d) + 6, 6), fill(c, a)); cv.drawPath(rrect(x - 34, y0, x + 34, Y(d) + 6, 6), stroke(DAM, 4, a)); chu(cv, so(m) + " m", x, Y(d) + (46 if m < 2000 else -44), 40, TRANG if m > 9000 else VANG, int(255 * q))
    if n < 8: q = smooth((t - ts - 1.6) / 2.6); robot(cv, 'R01', 1640, lerp(330, 760, q), 250, t, False, 14, den=True, dai=300)

# ---------------------------------------------------------------- cảnh
# canh(lúc bắt đầu, hình, khung=(cx, cy, tỉ lệ), nuoc=gợn, toi=số | hàm t, rb=robot, vao=(dx, dy) chỗ bơi vào, sau/tren=hàm vẽ thêm dưới/trên robot, dh=0 giấu đồng hồ)
C = []
def canh(t, hinh, **o): C.append((t, hinh, o))
R = lambda k="R01", x=1500, y=800, w=560, flip=True, rot=0, den=True, **q: dict(k=k, x=x, y=y, w=w, flip=flip, rot=rot, den=den, **q)
TU = (520, 60)                                                                # bơi vào từ mép phải
hien = lambda t, a, b=1e9, d=.35: smooth((t - a) / d) * (1 - smooth((t - b) / d))

def s_may_bay(cv, t, ts, px):
    q = hien(t, t0(1) - .2, tu(1, "con", -.4))
    if q <= 0: return
    a = int(255 * q); cv.saveLayerAlpha(None, a); x = 980 + 60 * (t - t0(1)); may_bay(cv, x, 86, 1.0); y = 215; cv.drawLine(1500, y, 1500, 960, stroke(DAM, 14)); mui_ten(cv, 1500, y, 1500, 985, w=10); chu(cv, "gần 11 KM", 1500 + 190, 620, 66, VANG); cv.restore()
def s_ba_ban(cv, t, ts, px):
    for i, (k, n, z, w_) in enumerate((("H04", "CON NGƯỜI", (.27, .33, .17), "người"), ("H05", "TÀU NGẦM", (.42, .46, .275), "ngầm"), (None, "ROBOT", 0, "robot"))):
        q = eback((t - tu(1, w_, -.25)) / .4) if t > tu(1, w_, -.25) else 0
        if q <= .02: continue
        def rb(cv): cv.drawRect(skia.Rect(-200, -200, 200, 200), fill((38, 112, 152))); robot(cv, "R01", 0, 6, 330, t)
        x = 420 + 540 * i; tron(cv, x, 620, 190, (lambda cv, k=k, z=z: cat_tron(k, *z)(cv, 190)) if k else rb, q); chu(cv, n, x, 880, max(1, int(56 * min(q, 1))))
def s_pin(cv, t, ts, px):
    x, y = diem("R01", 960, 580, 1250, .60, .66); q = eback((t - tu(4, "pin", -.2)) / .4) if t > tu(4, "pin", -.2) else 0
    if q > .02:
        cv.save(); cv.translate(x - 60, y - 10); cv.scale(q, q); cv.drawPath(rrect(-110, -52, 110, 52, 14), fill((36, 60, 78), 240)); cv.drawPath(rrect(110, -20, 126, 20, 5), fill((36, 60, 78))); cv.drawPath(rrect(-110, -52, 110, 52, 14), stroke(TRANG, 6))
        for i in range(4): cv.drawPath(rrect(-96 + i * 49, -38, -55 + i * 49, 38, 7), fill((112, 222, 118), 255 if (t * 3) % 5 > i or t > tu(4, "pin") + 1.2 else 70))
        cv.restore(); chu(cv, "CỤC PIN", x - 60, y + 300, max(1, int(60 * min(1, q)))); mui_ten(cv, x - 60, y + 240, x - 60, y + 66, w=9)
def s_mon(cv, t, ts, px):
    D = lambda fx, fy: diem("R01", 960, 580, 1200, fx, fy); a, d = t0(5) + 1.1, .55
    for i, (fx, fy, lx, ly, s) in enumerate(((.475, .475, 420, 260, "BANH TITAN"), (.60, .24, 1230, 150, "XỐP NỔI"), (.80, .47, 1650, 300, "MẮT MÁY QUAY"), (.885, .80, 1660, 860, "ĐÈN"), (.80, .93, 1330, 985, "TAY MÁY"), (.40, .84, 560, 960, "CỤC SẮT NẶNG"))): chi(cv, t, a + i * d, *D(fx, fy), lx, ly, s)
def s_lao(cv, t, ts, px):
    q = clamp((t - tu(6, "lặn", -.3)) / 2.4); e = q * q * (3 - 2 * q); x, y = px(.33, .19); im = lerp(150, 430, e); xx, yy = lerp(x + 130, 1250, e), lerp(y + 40, 880, e); robot(cv, "R01", xx, yy, im, t, False, 38 * math.sin(math.pi * min(1, e * 1.1)) ** .6 if e > 0 else 0, den=False)
    if 0 < q < 1:
        r = random.Random(8)
        for i in range(24): u = (r.random() + t * .8) % 1; cv.drawCircle(xx - 60 * u + r.uniform(-40, 40), yy - 40 - 240 * u, r.uniform(3, 10) * (1 - u) + 2, stroke((240, 252, 255), 3, int(200 * (1 - u))))
def s_lop(cv, t, ts, px):
    for i in range(4):
        a = tu(9, "thêm", -.3) + i * .85; q = smooth((t - a) / .5); y = 220 + i * 175
        if q <= 0: continue
        cv.drawRect(skia.Rect(0, lerp(y - 60, y, q), W, lerp(y - 60, y, q) + 175), fill((4, 30, 66), int(46 * (i + 1) * .7 * q))); cv.drawLine(420, y + 172, W - 60, y + 172, stroke(TRANG, 4, int(150 * q))); chu(cv, f"{(i + 1) * 10} m", 520, y + 90, 54, a=int(255 * q)); chu(cv, "+1 bầu trời", 900, y + 90, 50, VANG, int(255 * smooth((t - tu(9, "bằng") - i * .3) / .4)))
def s_mau(cv, t, ts, px):
    if t < t0(12) - .2: return
    q = smooth((t - tu(12, "nắng", -.2)) / .4); mau = [((226, 60, 50), .22), ((240, 142, 48), .38), ((246, 212, 70), .52), ((92, 190, 104), .74), ((60, 134, 226), .97)]
    for i, (c, sau) in enumerate(mau):
        x = 1430 + i * 84; dai = 830 * smooth((t - tu(12, "nắng") - .1 * i) / 1.6); d = min(dai, 830 * sau)
        if d > 2: cv.drawRect(skia.Rect(x - 26, 90, x + 26, 90 + d), lingrad((0, 90), (0, 90 + 830 * sau), c, c, 235, 30 if d >= 830 * sau - 2 else 235))
    a = int(255 * smooth((t - tu(12, "nuốt", -.2)) / .3))
    if a: chu(cv, "MÀU ĐỎ", 1320, 400, 50, (255, 130, 110), a); chu(cv, "tắt trước tiên", 1320, 456, 34, a=a)
def s_hai_thoi_gian(cv, t, ts, px):
    for i, (s, v, w_) in enumerate((("XUỐNG", "12 PHÚT", "mười"), ("LÊN", "GẦN 15 TIẾNG", "lên"))):
        a = tu(19, w_, -.2); q = smooth((t - a) / .3); y = 380 + 330 * i
        if q > 0: xx = 1320; b = 60 if i == 0 else 60 + 640 * smooth((t - a) / 1.6); chu(cv, f"{s}: {v}", xx, y, 74, VANG, int(255 * q)); cv.drawPath(rrect(xx - 360, y + 60, xx - 360 + b, y + 92, 14), fill((120, 220, 200) if i == 0 else (255, 150, 110), int(255 * q))); cv.drawPath(rrect(xx - 360, y + 60, xx - 360 + b, y + 92, 14), stroke(DAM, 4, int(255 * q)))
def s_chai(cv, t, ts, px): tron(cv, 1510, 560, 290, lambda cv: (cv.scale(1.35, 1.35), chai(cv, t, t > tu(20, "mở"))), eback((t - tu(20, "y", -.5)) / .45) * (1 - smooth((t - tu(20, "nguy", .8)) / .3)) if t > tu(20, "y", -.5) else 0)
def s_lon(cv, t, ts, px):
    if tu(26, "nước") < t < tu(26, "vỏ", .4): x, y = px(.53, .425); ep(cv, x, y, .43 * 1920, 170, t, 14, a=int(255 * hien(t, tu(26, "nước"), tu(26, "vỏ"))), dai=70)
    tron(cv, 960, 800, 220, lambda cv: (cv.scale(1.15, 1.15), lon(cv, t, smooth((t - tu(26, "bóp", .1)) / .7))), eback((t - tu(26, "vỏ", .1)) / .45) if t > tu(26, "vỏ", .1) else 0)
def s_loi_den(cv, t, ts, px):
    """Che tối cả con cá, chỉ chừa đốm sáng; lại gần mới hiện ra."""
    q = smooth((t - tu(31, "lại", 0, 2)) / 2.6)
    if q >= 1: return
    x, y = px(.226, .285); x += 14 * math.sin(t * 2.2); r = lerp(210, 1900, q * q); cv.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((x, y), r, [0x00020A14, skia.ColorSetARGB(int(250 * (1 - q * q)), 2, 10, 20)], [.25, 1])))
def s_ep_robot(cv, t, ts, px): ep(cv, 960, 560, 640, 330, t, 14, a=int(255 * smooth((t - tu(43, "nước", -.2)) / .4)))
def s_banh(cv, t, ts, px):
    x, y = diem("R01", 960, 560, 1500, .475, .475); q = .5 + .5 * math.sin(t * 3); cv.drawCircle(x, y, 118, skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(int(90 + 90 * q), 255, 244, 190), MaskFilter=MO(26), BlendMode=skia.BlendMode.kPlus)); chi(cv, t, tu(46, "banh", -.3), x, y, 560, 190, "TRÁI BANH TITAN", 50)
def s_tron_vuong(cv, t, ts, px):
    x, y = px(.273, .505); ep(cv, x, y, 285, 285, t, 12, a=int(255 * hien(t, tu(46, "sức", -.3), tu(46, "còn", .4))), dai=70); x2, y2 = px(.727, .52); a = int(255 * hien(t, tu(46, "hộp", -.3), tu(46, "có", -.2)))
    if a: chu(cv, "MÓP!", x2, y2 - 360, 84, (255, 140, 120), a)
    a = int(255 * hien(t, tu(46, "vách", -.2)))
    if a: mui_ten(cv, x - 440, y + 60, x - 312, y + 34, w=10, a=a); chu(cv, "vách dày 9 PHÂN", x + 40, y + 380, 66, VANG, a)
def s_xop(cv, t, ts, px):
    x, y = 960, 600; r = random.Random(6); D = lambda fx, fy: diem("R01", x, y, 1400, fx, fy); a = smooth((t - tu(47, "xốp", -.3)) / .5)
    for i in range(110):
        u = r.uniform(.26, .70); d = r.uniform(.02, .115); lung = np.interp(u, [.26, .38, .50, .62, .72, .80], [.36, .275, .245, .25, .285, .33]); X, Y = D(u, lung + d); q = a * clamp((t - tu(47, "vô", -.2)) * 2.4 - i * .012 + .3)
        if q > 0: cv.drawCircle(X, Y, r.uniform(5, 11), fill((244, 252, 255), int(200 * q))); cv.drawCircle(X, Y, 11, stroke((120, 170, 190), 2, int(140 * q)))
    chi(cv, t, tu(47, "xốp", -.2), *D(.56, .30), 1330, 130, "XỐP CÓ HẠT THỦY TINH", 44); a = hien(t, tu(47, "nhẹ", -.2))
    if a > 0: [mui_ten(cv, 480 + 480 * i, 1010, 480 + 480 * i, 925 - 14 * math.sin(t * 4), w=11, c=(150, 226, 240), a=int(255 * a)) for i in (0, 2)]
def s_sat(cv, t, ts, px):
    tha = tu(48, "thả", -.05); D = lambda fx, fy: diem("R01", 960, 480, 1150, fx, fy); x, y = D(.40, .84)
    if t < tha: chi(cv, t, tu(48, "sắt", -.2), x, y, 420, 930, "CỤC SẮT NẶNG", 46)
    else:
        for i in range(3): u = t - tha - i * .12; v = max(0, u); cv.save(); cv.translate(x - 50 + i * 50, y + 40 + 330 * v + 130 * v * v); cv.rotate(v * 40 * (1 - i)); cv.drawPath(rrect(-42, -30, 42, 30, 8), fill((104, 98, 96))); cv.drawPath(rrect(-42, -30, 42, 30, 8), stroke((44, 30, 34), 5)); cv.drawLine(-28, -14, 22, -14, stroke((168, 162, 158), 5)); cv.restore()
def s_that(cv, t, ts, px):
    q = eback((t - tu(50, "thật", -.2)) / .5) if t > tu(50, "thật", -.2) else 0
    if q <= .02: return
    im = anh("THAT"); cv.save(); cv.translate(1450, 620); cv.rotate(3); cv.scale(q, q); cv.drawPath(rrect(-345, -245, 345, 285, 8), skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(120, 0, 0, 0), MaskFilter=MO(18))); cv.drawPath(rrect(-350, -255, 350, 275, 8), fill((250, 248, 240))); cv.drawImageRect(im, skia.Rect(600, 60, 1280, 660), skia.Rect(-325, -230, 325, 200), LIN); text(cv, "Ảnh chụp thật · NOAA", 0, 248, 34, (50, 60, 72)); cv.restore()
def s_nui(cv, t, ts, px):
    a = tu(53, "lấy", -.1); b = tu(53, "đây", .15); q = clamp((t - a) / (b - a)); im = anh("NUI"); x0, y0 = px(.22892, .24349); x1, y1 = px(.76017, .87109)
    dy = -(1 - q * q) * 1050 if q < 1 else 0; cv.save(); cv.clipRect(skia.Rect(0, 0, W, H)); cv.drawImageRect(im, skia.Rect(0, 0, im.width(), im.height()), skia.Rect(x0, y0 + dy, x1, y1 + dy), LIN); cv.restore()
    s = smooth((t - tu(53, "đỉnh", -.1)) / .4)
    if s > 0:
        x, yt = px(.5, .112); yn = y0 + 6; mui_ten(cv, x, (yt + yn) / 2, x, yt + 4, w=9, a=int(255 * s)); mui_ten(cv, x, (yt + yn) / 2, x, yn - 4, w=9, a=int(255 * s)); chu(cv, "còn hơn 2.000 M nước", x + 350, (yt + yn) / 2 + 4, 56, VANG, int(255 * s)); chu(cv, "núi cao 8.849 m", x, y1 - 170, 54, a=int(255 * s))
def s_can_bang(cv, t, ts, px):
    x, y = px(.38, .61); a = hien(t, tu(56, "ngoài", -.3)); b = hien(t, tu(56, "bên", -.3))
    if a > 0: ep(cv, x, y, 560, 300, t, 12, a=int(255 * a), dai=70)
    if b > 0: ep(cv, x, y, 330, 130, t, 8, False, a=int(255 * b), dai=70)
def s_am_thanh(cv, t, ts, px):
    x, ya = px(.33, .22); yb = 985; a = tu(68, "gọi", -.1); q = clamp((t - a) / (t1(68) + .35 - a)); robot(cv, "R01", x + 10, 950, 250, t, False, 0, .1); s = skia.Path()
    cv.save(); cv.clipRect(skia.Rect(0, ya, W, H)); y = lerp(ya, yb - 60, q)
    if 0 < q < 1:
        for i in range(5):
            yy = y - i * 34; r = 60 + i * 6 + 90 * q
            if yy > ya: cv.drawArc(skia.Rect(x - r, yy - r * .6, x + r, yy + r * .1), 25, 130, False, stroke((255, 236, 150), 9 - i, 235 - i * 42))
    cv.restore(); cv.drawPath(rrect(1120, 330, 1720, 590, 34), fill((10, 40, 64), 225)); cv.drawPath(rrect(1120, 330, 1720, 590, 34), stroke(VANG, 5)); text(cv, "TIẾNG GỌI ĐI XUỐNG ĐÁY", 1420, 395, 36, VANG); text(cv, f"{7.3 * q:.1f}".replace(".", ",") + " giây", 1420, 520, 124)
def s_nereus(cv, t, ts, px):
    tat = tu(80, "vỡ", .1); a = 1 - smooth((t - tat) / .8); x, y = 1330 + 20 * math.sin(t * .8), 470 + 26 * (t - ts)
    if a > 0: cv.drawCircle(x, y, 190, radgrad((x, y), 190, (210, 236, 255), (120, 190, 230), int(150 * a), 0)); cv.drawCircle(x, y, 20, fill((250, 253, 255), int(255 * a)))
    if t > tat:
        r = random.Random(12)
        for i in range(26): u = t - tat; cv.drawCircle(1330 + r.uniform(-90, 90) * (1 + u * .5), 640 - 70 * u * r.uniform(.6, 1.5) + r.uniform(-40, 40), r.uniform(3, 9), stroke((220, 240, 250), 3, int(170 * max(0, 1 - u / 6))))
def s_vay(cv, t, ts, px):
    """Vây cá mập rẽ sóng, rồi cả con robot trồi lên."""
    noi = smooth((t - tu(83, "còn", -.2)) / 1.2); q = clamp((t - ts) / 5.2); x = lerp(1840, 1240, 1 - (1 - q) ** 1.6); mn = 740; w = 760; im = anh("R01"); h = w * im.height() / im.width(); yc = mn + h * .5 - .20 * h - noi * .36 * h + 6 * math.sin(t * 2.2)
    cv.save(); p = skia.Path(); p.moveTo(0, 0); p.lineTo(0, mn); [p.lineTo(u, mn + 7 * math.sin(u / 46 + t * 3)) for u in range(0, W + 20, 20)]; p.lineTo(W, 0); p.close(); cv.clipPath(p, True); robot(cv, "R01", x, yc, w, t, True, 4 * noi, den=False); cv.restore()
    r = lerp(150, 400, noi); cx = x - lerp(4, 0, noi)
    for i in range(3): cv.drawArc(skia.Rect(cx - r - i * 46, mn - 16 - i * 5, cx + r + i * 90, mn + 34 + i * 16), 0, 180, False, stroke(TRANG, 9 - 2 * i, 200 - 55 * i))
    rr = random.Random(5)
    for i in range(20): u = (rr.random() + t * 1.4) % 1; s_ = -1 if i % 2 else 1; cv.drawCircle(cx + s_ * r * (.75 + .35 * u), mn - 60 * u * (1 - u) * 3 * rr.uniform(.4, 1), rr.uniform(3, 7), fill(TRANG, int(220 * (1 - u))))
@functools.lru_cache(1)
def o_vuong():
    r = np.random.default_rng(1); a = np.zeros((480, 1875, 4), np.uint8); a[..., 3] = 255; a[...] = (30, 14, 6, 255); m = r.uniform(.55, 1.6, (160, 625)); m = np.kron(m, np.ones((3, 3))); g = np.ones((3, 3)); g[2] = g[:, 2] = 0; g = np.tile(g, (160, 625)) > 0
    for c, v in enumerate((134, 84, 26)): a[..., c] = np.where(g, np.clip(m * v, 0, 255), a[..., c])
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.ColorType.kBGRA_8888_ColorType)
def s_o(cv, t, ts, px):
    q = smooth((t - tu(84, "chia", -.2)) / 1.4); x0, y0 = 22, 250
    if q > 0: cv.save(); cv.clipRect(skia.Rect(x0, y0, x0 + 1875 * q, y0 + 480)); cv.drawImage(o_vuong(), x0, y0); cv.restore()
    chu(cv, "100.000 Ô ĐÁY BIỂN SÂU", 1080, 150, 74, VANG, int(255 * smooth((t - tu(84, "trăm", -.2)) / .3)))
    z = eback((t - tu(84, "mới", -.2)) / .5) if t > tu(84, "mới", -.2) else 0; gx, gy = x0 + 3 * 402 + 1, y0 + 3 * 96 + 1
    if z > .02:
        cv.drawRect(skia.Rect(gx - 3, gy - 3, gx + 3, gy + 3), fill((255, 214, 70))); cv.drawCircle(gx, gy, 15, stroke(VANG, 4)); lx, ly = 1560, 800; cv.drawLine(gx + 11, gy + 11, lx - 130, ly - 130, stroke(VANG, 5))
        def kinh(cv):
            cv.drawRect(skia.Rect(-240, -240, 240, 240), fill((6, 14, 30))); [cv.drawPath(rrect(i * 130 - 60, j * 130 - 60, i * 130 + 60, j * 130 + 60, 6), fill((26 + 6 * ((i * 3 + j) % 3), 84, 134))) for i in range(-2, 3) for j in range(-2, 3)]
            cv.save(); cv.clipRect(skia.Rect(-60, -60, 60, 60)); f = .86 * smooth((t - tu(84, "chưa", -.3)) / 1.0); cv.drawRect(skia.Rect(-60, 60 - 120 * f, 60, 60), fill((255, 212, 84))); cv.restore(); cv.drawPath(rrect(-60, -60, 60, 60, 6), stroke(VANG, 6))
        tron(cv, lx, ly, 185, kinh, z); chu(cv, "đã nhìn tận mắt:", 1000, 825, 50, a=int(255 * min(1, z))); chu(cv, "CHƯA HẾT 1 Ô", 1000, 930, 78, VANG, int(255 * smooth((t - tu(84, "chưa", -.2)) / .3)))
def s_ten(cv, t, ts, px):
    z = eback((t - tu(86, "tên", -.2)) / .45) if t > tu(86, "tên", -.2) else 0
    if z > .02: cv.save(); cv.translate(960, 930); cv.scale(z, z); cv.drawPath(rrect(-420, -72, 420, 72, 26), fill((250, 244, 226))); cv.drawPath(rrect(-420, -72, 420, 72, 26), stroke((90, 58, 30), 7)); text(cv, "TÊN ROBOT: . . . . . . . ?", 0, 20, 56, (24, 90, 130)); cv.restore()
def s_vay_tay(cv, t, ts, px):
    lan_can(cv, 520, 470, 24); san_go(cv, 985); im = anh("K02"); h = 860; s = h / im.height(); x = 330; y = 1062; cv.drawOval(skia.Rect(x + 10, y - 26, x + im.width() * s - 60, y + 14), skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(90, 70, 44, 24), MaskFilter=MO(12)))
    cv.save(); cv.translate(x, y); cv.scale(s, s); cv.translate(0, -im.height()); iw, ih = im.width(), im.height(); gx, gy = np.meshgrid(np.linspace(0, iw, 33), np.linspace(0, ih, 33)); g = np.clip((gx / iw - .80) / .10, 0, 1) * np.clip((.33 - gy / ih) / .06, 0, 1); th = np.radians(9) * math.sin(t * 5) * g; ox, oy = .83 * iw, .30 * ih
    tam_giac(cv, im, gx - (gy - oy) * th, gy + (gx - ox) * th, gx, gy, skia.Paint(AntiAlias=True)); cv.restore()
def s_do_robot(cv, t, ts, px):
    mn = 560; cv.save(); p = skia.Path(); p.moveTo(0, 0); p.lineTo(0, mn); [p.lineTo(u, mn + 5 * math.sin(u / 40 + t * 2)) for u in range(0, W + 20, 20)]; p.lineTo(W, 0); p.close(); cv.clipPath(p, True); robot(cv, "R01", 1330, 500 + 5 * math.sin(t * 1.6), 420, t, True, 5, den=False); cv.restore(); [cv.drawArc(skia.Rect(1100 - i * 30, mn - 14, 1560 + i * 30, mn + 26 + i * 10), 0, 180, False, stroke(TRANG, 6 - i, 180 - 50 * i)) for i in range(3)]; s_vay_tay(cv, t, ts, px)

BIEN = dict(khung=(.80, .22, 2.0), nuoc=1)                                      # trời biển ban ngày sau boong tàu
def xem_man(t, man, **o): canh(t, "H01", sau=lambda cv, t, ts, px: coi(cv, t, man), dh=0, **BIEN, **o)

canh(0, "H01", nuoc=2, dh=0, tren=s_may_bay)
canh(tu(1, "ai", -.35), "NUOC", nuoc=3, dh=0, bot=1, tren=s_ba_ban)
xem_man(t0(2) - .2, ("NUOC", .5, .5, 1, R("R01", 960, 560, 1100, False)))
canh(t0(3) - .1, "NUOC", nuoc=3, bot=2, dh=0, rb=R("R01", 960, 650, 1200, False, den=False), vao=(-1500, 60))
canh(t0(4) - .1, "NUOC", nuoc=3, bot=1, dh=0, rb=R("R01", 960, 580, 1250, False, den=False), vao=0, tren=s_pin)
canh(tu(4, "chứ", -.2), "NUOC", nuoc=3, bot=1, dh=0, rb=R("R02", 960, 560, 1000, False, den=False), vao=0)
canh(t0(5) - .2, "NUOC", nuoc=3, dh=0, rb=R("R01", 960, 580, 1200, False, den=False), vao=0, tren=s_mon)
canh(t0(6) - .2, "H01", nuoc=2, sau=s_lao)
canh(t0(7) - .2, "H02", nuoc=3, bot=1, rb=R(den=False, x=1480, y=560, w=520), vao=TU)
canh(t0(9) - .2, "NUOC", nuoc=3, rb=R("R01", 1500, 840, 480, True, den=False), vao=TU, sau=s_lop)
xem_man(t0(10) - .2, ("NUOC", .5, .5, 1, R("R01", 960, 560, 1000, False)))
canh(t0(11) - .2, "H03", khung=(.42, .67, 1.75), nuoc=2)
canh(t0(12) - .3, "H03", khung=(.545, .5, 1.13), nuoc=2, tren=s_mau)
xem_man(t0(13) - .2, ("H03", .42, .67, 1.75))
canh(t0(14) - .3, "H04", khung=(.80, .5, 1.55), nuoc=3, toi=lambda t: .12 + .25 * smooth((t - t0(14)) / 5), rb=R("R01", 1000, 600, 760, True), vao=(900, -300))
canh(t0(15) - .3, "H04", nuoc=3, toi=.12, rb=R(x=1480, y=820), vao=TU)
canh(t0(16) - .1, "H04", khung=(.30, .42, 1.35), nuoc=3, toi=.22)
canh(t0(17) - .3, "H05", nuoc=2, toi=.30, rb=R(x=1540, y=870, w=480), vao=TU, sn=1)
canh(t0(18) - .3, "H06", nuoc=3, toi=.22, rb=R(x=1500, y=860, w=520), vao=TU, sn=1)
canh(t0(19) - .1, "H06", khung=(.40, .5, 1.0), nuoc=3, toi=.30, tren=s_hai_thoi_gian, sn=1)
canh(t0(20) - .1, "H06", khung=(.36, .36, 1.35), nuoc=3, toi=.30, tren=s_chai, sn=1)
xem_man(t0(21) - .2, ("H06", .3, .4, 1.2))
canh(t0(22) - .3, "H07", nuoc=2, toi=lambda t: .75 * (1 - smooth((t - tu(22, "phía")) / 1.6)), rb=R(x=1500, y=640, w=560), vao=TU, sn=1)
canh(t0(23) - .1, "H07", khung=(.55, .36, 1.7), nuoc=2, sn=1)
canh(t0(24) - .1, "H07", khung=(.42, .55, 1.15), nuoc=2, toi=.1, rb=R(x=1500, y=640, w=560), vao=TU, sn=1)
canh(t0(25) - .3, "H08", nuoc=2, rb=R(x=1540, y=860, w=500), vao=TU, sn=1)
canh(t0(26) - .1, "H08", nuoc=2, toi=.12, tren=s_lon, sn=1)
canh(t0(27) - .3, "TOI", dh=0, sau=lambda cv, t, ts, px: bang(cv, t, ts, 6, "TỚI ĐÂY, AI CŨNG DỪNG LẠI", .16))
canh(tu(27, "chỉ", -.3), "TOI", nuoc=2, rb=R("R01", 1050, 640, 720, False, 12), vao=(-700, -260), sn=1)
canh(t0(28) - .3, "TOI", nuoc=2, rb=R("R01", 1000, 600, 860, False), vao=0, tatden=tu(28, "tắt"), sn=1)
canh(tu(28, "hiện", -.4), "H09", nuoc=5, rb=R(x=1500, y=860, w=520, den=False, toi=.6), vao=0)
canh(t0(29) - .1, "H09", khung=(.45, .45, 1.15), nuoc=5)
canh(t0(30) - .1, "H09", khung=(.25, .35, 1.6), nuoc=6)
canh(t0(31) - .3, "H10", nuoc=2, tren=s_loi_den)
canh(t0(33) - .1, "H10", khung=(.5, .5, 1.0), nuoc=2)
canh(t0(34) - .3, "H11", nuoc=3, toi=lambda t: .93 * hien(t, tu(34, "màu", -.1), t1(34) + 9, 1.2), sn=1)
canh(t0(35) - .3, "CV21", nuoc=3, toi=.42, sn=1)
canh(t0(36) - .1, "CV21", khung=(.40, .5, 1.2), nuoc=3, toi=.45, sn=1)
canh(t0(37) - .3, "H12", khung=(.62, .5, 1.05), nuoc=2, toi=.62, rb=R(x=1540, y=850, w=480), vao=TU, sn=1)
canh(t0(38) - .1, "H12", khung=(.42, .5, 1.15), nuoc=2, toi=.36, sn=1)
canh(t0(39) - .1, "H12", nuoc=2, toi=.30, rb=R(x=1560, y=840, w=480), vao=TU, sn=1)
canh(t0(40) - .3, "H13", nuoc=2, rb=R(x=1480, y=760, w=600), vao=TU, sn=1)
canh(t0(42) - .3, "TOI", nuoc=2, rb=R("R02", 960, 560, 1000, False, phong=1), vao=0, sn=1)
canh(t0(43) - .3, "TOI", nuoc=2, rb=R("R01", 960, 560, 1050, False), vao=0, tren=s_ep_robot, sn=1)
canh(t0(44) - .3, "H14", khung=(.27, .5, 1.75), dh=0)
canh(tu(44, "lúc", -.3), "H14", dh=0)
xem_man(t0(45) - .2, ("H14", .5, .5, 1))
canh(t0(46) - .3, "TOI", nuoc=2, rb=R("R01", 960, 560, 1500, False), vao=0, tren=s_banh, sn=1)
canh(tu(46, "hình", -.35), "H15", tren=s_tron_vuong, nuoc=1, dh=0)
canh(t0(47) - .3, "TOI", nuoc=2, rb=R("R01", 960, 600, 1400, False), vao=0, tren=s_xop, sn=1)
canh(t0(48) - .3, "TOI", nuoc=2, rb=R("R01", 960, 480, 1150, False, doi=(tu(48, "thả"), "R04")), vao=0, tren=s_sat, sn=1)
xem_man(t0(49) - .2, ("TOI", .5, .5, 1, R("R04", 960, 560, 1100, False)))
canh(t0(50) - .3, "H16", nuoc=2, tren=s_that, sn=1)
canh(t0(51) - .2, "H16", nuoc=2, rb=R(x=1400, y=640, w=720), vao=TU, sn=1)
canh(t0(52) - .3, "H17", sau=lambda cv, t, ts, px: robot(cv, "R01", lerp(420, 760, smooth((t - ts) / 5)), lerp(300, 430, smooth((t - ts) / 5)), 230, t, False, 16, den=True, dai=420), dh=0)
canh(t0(53) - .1, "H17", yen=1, tren=s_nui, dh=0)
canh(t0(54) - .3, "H18", nuoc=2, rb=R(x=1560, y=420, w=460), vao=TU, sn=1)
canh(t0(55) - .1, "H18", khung=(.40, .55, 1.25), nuoc=2, sn=1)
canh(t0(56) - .1, "H18", khung=(.40, .58, 1.0), nuoc=2, toi=.15, tren=s_can_bang, sn=1)
canh(t0(57) - .1, "H18", khung=(.34, .62, 1.45), nuoc=3, sn=1)
canh(t0(58) - .3, "H19", nuoc=2, sn=1)
canh(t0(59) - .2, "H18", khung=(.28, .66, 1.8), nuoc=2, sn=1)
canh(t0(60) - .3, "H20", khung=(.5, .5, 1.13), nuoc=3, toi=lambda t: .5 * (1 - smooth((t - tu(60, "vậy")) / 1.2)), rb=R(x=1500, y=640, w=540), vao=TU, sn=1)
canh(t0(61) - .1, "H20", khung=(.33, .60, 1.7), nuoc=5, sn=1)
canh(t0(62) - .1, "H20", khung=(.5, .5, 1.13), nuoc=4, rb=R(x=1500, y=640, w=540), vao=TU, sn=1)
xem_man(t0(63) - .2, ("H20", .4, .5, 1.2))
canh(t0(64) - .3, "H21", nuoc=1, sn=1)
canh(t0(65) - .1, "H21", khung=(.60, .52, 1.13), nuoc=1, sn=1)
canh(t0(66) - .3, "H22", nuoc=1, rb=R("R01", 960, 610, 900, False, chuc=.35), vao=(0, -760), sn=1, cham=1)
canh(t0(67) - .3, "H22", khung=(.3, .5, 1.1), nuoc=1, rb=R("R01", 1420, 640, 430), vao=TU, sn=1)
canh(t0(68) - .2, "H01", nuoc=2, sau=s_am_thanh, dh=0)
canh(t0(69) - .2, "H24", dh=0)
canh(t0(70) - .2, "H23", nuoc=1, sn=1)
canh(t0(71) - .1, "H23", khung=(.52, .55, 1.6), nuoc=1, sn=1)
canh(t0(72) - .2, "H25", nuoc=2, toi=lambda t: .35 * (1 - smooth((t - tu(72, "mỏng")) / 1)), sn=1)
canh(t0(73) - .3, "H25", nuoc=2, rb=R("R01", 1420, 520, 760, True, den=False), vao=TU, sn=1)
canh(tu(74, "nhặt", -.2), "H22", nuoc=1, rb=R("R03", 1000, 520, 1000, True), vao=0, sn=1)
xem_man(t0(75) - .2, ("H22", .5, .5, 1, R("R01", 960, 610, 900, False)))
canh(t0(76) - .3, "H26", nuoc=1, sn=1)
canh(t0(77) - .2, "H27", nuoc=1, sn=1)
canh(t0(78) - .2, "H28", nuoc=1, rb=R(x=1450, y=640, w=600), vao=TU, sn=1)
canh(t0(79) - .2, "TOI", dh=0, sau=lambda cv, t, ts, px: bang(cv, t, ts, 8, "BẢNG ĐUA XUỐNG ĐÁY ĐẠI DƯƠNG", .14))
canh(t0(80) - .2, "TOI", nuoc=2, dh=0, rb=R("R01", 560, 700, 620, False), vao=0, sau=s_nereus, sn=1)
canh(t0(81) - .2, "H02", nuoc=3, bot=1, dh=0, rb=R("R01", 1420, 520, 700, True, den=False), vao=TU)
Bay = lambda **q: R("R04", 1060, 560, 760, False, -8, **q)
canh(t0(82) - .3, "H22", nuoc=1, rb=R("R01", 960, 600, 760, False, doi=(tu(82, "thả"), "R04")), vao=0, sn=1, tha=tu(82, "thả"))
canh(tu(82, "khu", -.5), "H20", khung=(.5, .5, 1.13), nuoc=3, rb=Bay(), vao=0, sn=1)
canh(tu(82, "con", -.5), "H18", nuoc=2, rb=Bay(), vao=0, sn=1)
canh(tu(82, "phố", -.4), "H09", nuoc=5, rb=Bay(), vao=0, sn=1)
canh(tu(82, "tới", -.4, 2), "NUOC", nuoc=4, bot=2, rb=R("R04", 1060, 520, 760, False, -14, den=False), vao=0)
canh(t0(83) - .3, "H29", nuoc=2, sau=s_vay, dh=0)
canh(t0(84) - .3, "TOI", nuoc=0, sau=s_o, dh=0, yen=1)
xem_man(t0(85) - .2, ("NUOC", .5, .5, 1, R("R01", 960, 560, 1100, False)))
canh(t0(86) - .3, "NUOC", nuoc=3, bot=1, dh=0, rb=R("R02", 960, 480, 900, False, den=False), vao=0, tren=s_ten)
canh(t0(87) - .2, "NUOC", nuoc=3, bot=1, dh=0, rb=R("R01", 960, 640, 1050, False, den=False), vao=(-1400, 0))
canh(t0(88) - .3, "H29", khung=(.80, .36, 1.62), nuoc=2, sau=s_do_robot, dh=0)
C.sort(key=lambda c: c[0])

# chữ số lớn: (bắt đầu, kết thúc, chữ, dòng nhỏ, x, y)
CHU = [(tu(0, "mười", -.1), t1(0) + .3, "GẦN 11 KM", "từ mặt nước tới đáy", 1300, 640),
       (tu(3, "robot", -.05), t1(3) + .3, "ROBOT CÁ MẬP", "biệt danh: Cá Mập sắt", 1330, 150),
       (tu(8, "mười"), tu(8, "ai", -.2), "18 MÉT", "người mới học lặn", 1380, 210), (tu(8, "bốn"), t1(8) + .2, "40 MÉT", "lặn du lịch dừng ở đây", 1380, 210),
       (tu(14, "hai"), t1(14), "200 MÉT", "nắng gần tắt hết", 1300, 170),
       (tu(15, "hai"), t1(15) + .3, "253 MÉT", "nín đúng một hơi", 1250, 260), (tu(16, "tuyệt"), t1(16) + .2, "KHÔNG BẮT CHƯỚC!", "", 1240, 900),
       (tu(17, "tối"), t1(17) + .2, "300 MÉT", "tàu ngầm lớp Ki lô (Kilo)", 960, 850),
       (tu(18, "ba"), t1(18) + .3, "332 MÉT", "đeo bình hơi · 2014", 1370, 240),
       (tu(22, "năm", 0, 2), t1(22) + .3, "534 MÉT", "thợ lặn chuyên nghiệp", 1640, 220), (tu(24, "hết"), t1(24), "NGƯỜI DỪNG", "mặc đồ lặn thì tới đây thôi", 1380, 930),
       (tu(25, "một"), t1(25) + .2, "KHOẢNG 1.020 MÉT", "tàu ngầm quân sự sâu nhất", 760, 880),
       (tu(28, "từ"), tu(28, "cá", -.2), "1.000 MÉT", "hết nắng", 960, 130),
       (tu(29, "bốn"), t1(29) + .2, "3 TRONG 4 CON", "biết tự phát sáng", 1330, 850),
       (tu(33, "bằng"), t1(33) + .2, "CHỈ BẰNG BÀN TAY", "", 1240, 960),
       (tu(34, "tàng"), t1(34) + .1, "ÁO TÀNG HÌNH", "", 1000, 880),
       (tu(36, "hai"), tu(36, "không", -.2), "2.992 MÉT", "sâu nhất trong loài thú", 960, 930),
       (tu(38, "endurance"), t1(38), "ENDURANCE", "chìm năm 1915", 880, 940), (tu(39, "hai"), t1(39) + .2, "3.008 MÉT", "robot tìm thấy năm 2022", 860, 940),
       (tu(40, "ba"), tu(40, "người", -.1), "3.800 MÉT", "tàu Titanic", 1330, 240),
       (tu(43, "năm"), tu(43, "nước", -.1), "5.000 MÉT", "", 960, 130),
       (tu(50, "gần"), tu(50, "thật", -.4), "6.957 MÉT", "bạch tuộc tai voi", 1370, 300),
       (tu(55, "tám"), t1(55) + .2, "8.336 MÉT", "con cá sâu nhất từng quay được", 1230, 210),
       (tu(56, "không", 0, 3), tu(56, "nước", -.1), "KHÔNG CÓ TÚI KHÍ", "xương mềm, hộp sọ có khe hở", 1240, 200),
       (tu(58, "mười"), t1(58) + .1, "GẦN 11.000 MÉT", "robot mềm vẫn đập được vây", 1200, 930),
       (tu(60, "chín"), tu(60, "vậy", -.2), "9.500 MÉT", "", 1300, 200), (tu(61, "sâu"), t1(61) + .2, "KHU VƯỜN SÂU NHẤT", "từng được thấy", 1290, 180),
       (tu(64, "lạ"), t1(64) + .2, "CHỈ 1 TẾ BÀO", "ở 10.641 mét", 1440, 170), (tu(65, "dài"), t1(65) + .2, "HƠN 10 PHÂN", "mà chỉ có một tế bào", 1530, 170),
       (tu(66, "mười"), t1(66) + 1.0, "10.935 MÉT", "CHẠM ĐÁY!", 1240, 170),
       (tu(69, "hơn"), t1(69) + .2, "HƠN 1 TẤN", "đè lên một móng tay", 480, 480),
       (tu(71, "nhôm", -.3), t1(71) + .2, "ÁO GIÁP NHÔM", "tự mặc cho mình", 1240, 170), (tu(72, "túi", -.2), t1(72) + 1.6, "TÚI NI LÔNG", "ở nơi gần sâu nhất đại dương", 1300, 200),
       (tu(76, "một"), tu(76, "tàu", 0, 2), "NĂM 1960", "tàu Trieste, hai người", 1420, 930), (tu(76, "gần"), t1(76) + .2, "GẦN 5 TIẾNG", "mới xuống tới đáy", 1420, 930),
       (tu(77, "hai"), t1(77) + .2, "10.934 MÉT", "tàu lặn đặc biệt chở 2–3 người", 1350, 220),
       (tu(78, "mười"), t1(78) + .2, "10.911 MÉT", "robot Kaiko · 1995", 1350, 240),
       (tu(80, "robot"), tu(80, "mấy", -.2), "NEREUS", "2014 · gần 10.000 mét", 1330, 220),
       (tu(81, "một"), t1(81) + .3, "MỘT ĐỘI!", "", 1420, 900),
       (tu(87, "đăng"), t1(87) + .3, "KHÁM PHÁ VUI", "đăng ký để đi thám hiểm tiếp nha!", 960, 160)]
# đồng hồ độ sâu (m)
SAU = [(0, 0), (tu(6, "lặn"), 0), (t0(7), 8), (tu(8, "mười"), 18), (tu(8, "ai"), 18), (tu(8, "bốn"), 40), (t0(11), 40), (t0(12), 60), (t0(14), 60), (tu(14, "hai"), 200), (t0(15), 200), (tu(15, "hai"), 253), (t0(17) - 1, 253), (tu(17, "ba"), 300), (t0(18), 300), (tu(18, "ba"), 332), (t0(22) - 1, 332), (tu(22, "năm", 0, 2), 534), (t0(25) - 1, 534), (tu(25, "một"), 1020),
       (tu(27, "chỉ"), 1020), (t0(28), 1100), (t0(29), 1500), (t0(33), 1600), (t0(34), 2000), (t0(35), 2000), (t1(35), 2900), (tu(36, "hai"), 2992), (t0(39), 3000), (tu(39, "hai", 1), 3008), (t0(40) - .5, 3008), (tu(40, "ba"), 3800), (t0(42), 3800), (tu(43, "năm"), 5000), (t0(48), 5600), (t1(49), 6200), (tu(50, "gần", .6), 6957), (t0(52), 6957), (t0(54), 8000), (tu(55, "tám"), 8336), (t0(58), 8336), (t1(59), 8336), (tu(60, "chín"), 9500), (t0(64), 9533), (tu(64, "lạ"), 10641), (t0(65), 10641), (tu(66, "mười"), 10935),
       (tu(82, "nhẹ"), 10935), (tu(82, "khu"), 9500), (tu(82, "con"), 8300), (tu(82, "phố"), 1500), (tu(82, "tới", 0, 2), 300), (t1(82), 0), (DUR, 0)]
assert all(a[0] <= b[0] for a, b in zip(SAU, SAU[1:])), [(a, b) for a, b in zip(SAU, SAU[1:]) if a[0] > b[0]]
def do_sau(t):
    for (a, x), (b, y) in zip(SAU, SAU[1:]):
        if a <= t <= b: return x + (y - x) * smooth((t - a) / max(.01, b - a))
    return 0
def dong_ho(cv, t, a):
    if a < .02 or t < t0(6) - .4: return
    a *= smooth((t - t0(6) + .4) / .5); cv.saveLayerAlpha(None, int(255 * a)); cv.drawPath(rrect(40, 40, 330, 142, 26), fill((12, 44, 68), 215)); cv.drawPath(rrect(40, 40, 330, 142, 26), stroke(VANG, 4)); d = do_sau(t); text(cv, "ĐỘ SÂU", 185, 74, 24, VANG); text(cv, so(d) + " m", 185, 118, 46)
    doi = max((smooth((t - a_ + 1) / .5) * (1 - smooth((t - b_ - 1.0) / .6)) for (a_, u_), (b_, v_) in zip(SAU, SAU[1:]) if abs(u_ - v_) > 20), default=0)
    if doi >= .02:
        cv.saveLayerAlpha(None, int(255 * doi)); y = lambda m: 190 + 600 * (math.log10(1 + m / 60) / math.log10(1 + 10935 / 60)); cv.drawLine(64, 190, 64, 790, stroke(DAM, 11, 170)); cv.drawLine(64, 190, 64, 790, stroke(TRANG, 6, 210))
        for m in (0, 40, 200, 1000, 3800, 10935): cv.drawLine(54, y(m), 74, y(m), stroke(TRANG, 4)); text(cv, so(m), 84, y(m) + 1, 21, TRANG, outline=4, oc=DAM, align="l")
        cv.drawCircle(64, y(d), 15, fill((255, 196, 46))); cv.drawCircle(64, y(d), 15, stroke((90, 58, 20), 4)); cv.restore()
    cv.restore()

def ve_canh(cv, ma, t):
    ts, k, o = C[ma]; te = C[ma + 1][0] if ma + 1 < len(C) else DUR; u = clamp((t - ts) / (te - ts + .7)); im = anh(k); cv.save()
    x0, y0, s = luoi(cv, im, o, t, u, ma, k); px = lambda fx, fy: ((fx * im.width() - x0) * s, (fy * im.height() - y0) * s); cv.restore()
    toi = o.get("toi", 0); toi = toi(t) if callable(toi) else toi
    if toi > 0: cv.drawRect(skia.Rect(0, 0, W, H), fill((3, 14, 32), int(255 * clamp(toi, 0, .95))))
    if o.get("sn"): tuyet(cv, t)
    if o.get("bot"): bot(cv, t, o["bot"])
    if o.get("sau"): o["sau"](cv, t, ts, px)
    if o.get("rb"):
        r = dict(o["rb"]); q = t - ts; v = o.get("vao", 0) or (0, 0); e = (1 - clamp(q / 2.2)) ** 3; di = 1 if not o.get("vao") else smooth(q / 2.2)
        r["x"] += v[0] * e + 14 * math.sin(t * .7); r["y"] += v[1] * e + 11 * math.sin(t * 1.25); r["rot"] += 2.0 * math.sin(t * .9) + (14 if v[1] < -200 and v[0] else 0) * e * (-1 if r["flip"] else 1)
        if r.pop("phong", 0): r["w"] *= 1 + .05 * smooth((t - tu(42, "nở", -.2)) / .5) * (1 + .5 * math.sin(t * 5))
        doi = r.pop("doi", None)
        if doi and t > doi[0]: r["k"] = doi[1]; r["y"] -= 26 * (t - doi[0]) ** 1.3
        if o.get("tatden") and t > o["tatden"]: r["den"] = False; g = smooth((t - o["tatden"]) / .25); cv.drawRect(skia.Rect(0, 0, W, H), fill((1, 6, 14), int(200 * g))); r["toi"] = .72 * g
        if o.get("cham"):                                                # bụi bùn bốc lên lúc chạm đáy
            n = t - ts - 1.7; rr = random.Random(7)
            if n > 0:
                for i in range(26): z = rr.uniform(-1, 1); cv.drawCircle(960 + z * (260 + 190 * n / (1 + .4 * n)), 880 - rr.uniform(20, 90) * math.sin(min(n, 2.2) / 2.2 * math.pi / 2), rr.uniform(40, 90) * (1 + .25 * n), skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(int(80 * max(0, 1 - n / 4.5)), 226, 208, 170), MaskFilter=MO(22)))
        robot(cv, t=t, **r)
        if o.get("tha") and t > o["tha"]:
            for i in range(3): v_ = max(0, t - o["tha"] - .12 * i); x, y = 800 + i * 110, 700 + 240 * v_ + 130 * v_ * v_; y = min(y, 905); cv.drawPath(rrect(x - 30, y - 22, x + 30, y + 22, 7), fill((104, 98, 96))); cv.drawPath(rrect(x - 30, y - 22, x + 30, y + 22, 7), stroke((44, 30, 34), 5))
    if o.get("tren"): o["tren"](cv, t, ts, px)

def khung(cv, t):
    ma = max(i for i, c in enumerate(C) if c[0] <= t); a = smooth((t - C[ma][0]) / .7) if ma else 1
    if a < 1: ve_canh(cv, ma - 1, t); cv.saveLayerAlpha(None, int(255 * a)); ve_canh(cv, ma, t); cv.restore()
    else: ve_canh(cv, ma, t)
    dong_ho(cv, t, lerp(C[max(ma - 1, 0)][2].get("dh", 1), C[ma][2].get("dh", 1), a))
    for a, b, s, n, x, y in CHU:
        if a <= t < b + .3:
            z = min(1.0, .6 + .4 * eback((t - a) / .35)); q = int(255 * smooth((t - a) / .2) * (1 - smooth((t - b) / .3))); chu(cv, s, x, y, int(92 * z), (255, 226, 120), q)
            if n: chu(cv, n, x, y + 78, 42, a=q)
    d = max(1 - t / .8, (t - DUR + 1.5) / 1.5, 0)
    if d > 0: cv.drawRect(skia.Rect(0, 0, W, H), fill((0, 0, 0), int(255 * clamp(d))))

def so_khung(f):
    r = subprocess.run([FF, "-hide_banner", "-i", f, "-map", "0:v", "-c", "copy", "-f", "null", "-"], capture_output=True, text=True).stderr
    return int(r.rsplit("frame=", 1)[1].split()[0]) if "frame=" in r else -1
def doan(a):
    f0, f1, out = a; sf = skia.Surface(W, H); cv = sf.getCanvas()
    p = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-threads", "2", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(f0, f1): cv.clear(0xFF000000); khung(cv, f / FPS); p.stdin.write(sf.makeImageSnapshot().tobytes())
    p.stdin.close(); assert p.wait() == 0; return out

# ---------------------------------------------------------------- tiếng nền (tự tổng hợp), giọng giữ nguyên bản
def tieng(path):
    import wave
    from scipy.signal import butter, sosfilt, resample_poly
    with wave.open(f"{TAP}/audio/daiduong01-dai.wav") as w: assert w.getframerate() == SR and w.getnchannels() == 1; g = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    n = int(DUR * SR); g = np.pad(g, (0, max(0, n - len(g))))[:n]; T = np.arange(n, dtype=np.float32) / SR; rng = np.random.default_rng(4)
    nhac = np.zeros(n, np.float32); sang = [(110, 164.8, 220, 277.2), (92.5, 138.6, 220, 277.2), (73.4, 146.8, 220, 293.7), (82.4, 164.8, 207.7, 246.9)]; tham = [(55, 110, 164.8, 261.6), (43.7, 87.3, 174.6, 220), (65.4, 130.8, 196, 246.9), (49, 98, 146.8, 246.9)]; D8 = 8.0      # sáng: A–F#m–D–E · sâu: Am–F–C–G
    for q in range(int(DUR / D8) + 1):
        i0 = int(q * D8 * SR); m = min(n - i0, int((D8 + 2) * SR)); toi = t0(27) < q * D8 < t0(82) - 4; hop = (tham if toi else sang)[q % 4]
        if m <= 0: break
        x = np.arange(m) / SR; bao = np.clip(x / 2, 0, 1) * np.clip((D8 + 2 - x) / 2, 0, 1); nhac[i0:i0 + m] += (sum(np.sin(2 * np.pi * f * x + .4 * np.sin(2 * np.pi * .2 * x)) / (1 + j * .5) for j, f in enumerate(hop)) * bao * .10).astype(np.float32)
        for j in range(8):
            if rng.random() < (.32 if toi else .45):
                i1 = i0 + int((j + rng.random() * .05) * SR); m2 = min(n - i1, int(2.4 * SR))
                if m2 > 0: y = np.arange(m2) / SR; f = hop[rng.integers(1, 4)] * rng.choice([2, 4]); nhac[i1:i1 + m2] += (np.sin(2 * np.pi * f * y) * np.exp(-y * (2.0 if toi else 3.2)) * .09).astype(np.float32)
    on = rng.standard_normal(n).astype(np.float32); song = sosfilt(butter(2, [250, 1800], "band", fs=SR, output="sos"), on) * (.5 + .5 * np.sin(2 * np.pi * T / 7.5)) ** 2; am = sosfilt(butter(2, 160, "low", fs=SR, output="sos"), on) * 2.2
    o_tren = np.interp(T, [0, tu(6, "lặn"), t0(7), t1(82), t0(83), DUR], [1, 1, 0, 0, 1, 1]).astype(np.float32); nen = song * o_tren * .05 + am * (1 - o_tren) * .10; fx = np.zeros(n, np.float32)
    def dat(t, a, v=1.0): i = int(t * SR); a = np.asarray(a, np.float32)[:max(0, n - i)]; fx[i:i + len(a)] += a * v
    X = lambda d: np.arange(int(d * SR)) / SR; hoi = lambda d, lo, hi: sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), rng.standard_normal(int(d * SR)))
    x = X(1.6); toe = hoi(1.6, 300, 6000) * np.clip(x / .03, 0, 1) * np.exp(-x * 2.6); dat(tu(6, "lặn", .3), toe, .30); dat(tu(83, "còn"), toe, .18); dat(t0(83) - .2, toe, .12)
    x = X(.7); dap = np.sin(2 * np.pi * np.cumsum(46 + 46 * np.exp(-x * 16)) / SR) * np.exp(-x * 7); dat(t0(66) + 1.4, dap, .5); dat(tu(53, "đây", .15), dap, .4); dat(tu(46, "móp"), dap, .25)
    x = X(1.8); ping = np.sin(2 * np.pi * 880 * x) * np.exp(-x * 3.4) * np.clip(x / .01, 0, 1); ping[int(.35 * SR):] += .35 * ping[:-int(.35 * SR)]      # tiếng dò sâu
    for i in (22, 25, 28, 37, 43, 52, 60, 64): dat(t0(i) - 1.3, ping, .045)
    dat(tu(68, "gọi"), ping, .09); dat(t1(68) + .3, ping, .05)
    x = X(.13); bong = np.sin(2 * np.pi * np.cumsum(420 + 1100 * x / .13) / SR) * np.sin(np.pi * x / .13)
    for ts, k, o in C:
        if o.get("bot", 0) >= 2: [dat(ts + .2 + q * .16 + rng.random() * .08, bong, .06) for q in range(9)]
    [dat(tu(6, "lặn", .5) + q * .11 + rng.random() * .06, bong, .06) for q in range(14)]; x = X(1.4); dat(tu(20, "mở"), hoi(1.4, 2500, 9000) * np.exp(-x * 2.6), .10); x = X(.35); dat(tu(26, "bóp", .1), hoi(.35, 800, 5000) * np.exp(-x * 14), .22); x = X(.12); dat(tu(28, "tắt"), hoi(.12, 1200, 5000) * np.exp(-x * 60), .22)
    x = X(.9); ting = (np.sin(2 * np.pi * 1318 * x) + .5 * np.sin(2 * np.pi * 1976 * x)) * np.exp(-x * 5); [dat(q, ting, .035) for q, *_ in CHU]
    e = np.convolve(np.abs(g), np.ones(4410) / 4410, "same"); nhuong = 1 - .45 * np.clip(e / .05, 0, 1); bia = np.clip(T / 1.5, 0, 1) * np.clip((DUR - T) / 2.5, 0, 1)
    a = g + (nhac * .30 + nen) * nhuong * bia + fx * .8; a *= .91 / np.abs(a).max()                       # chỉ nhân một hệ số chung: không nén, không cắt đỉnh
    with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())

def anh_mot(t):
    sf = skia.Surface(W, H); cv = sf.getCanvas(); cv.clear(0xFF000000); khung(cv, t); return t, Image.fromarray(to_array(sf)[..., :3].copy()).resize((640, 360), Image.LANCZOS)

if __name__ == "__main__":
    lenh = sys.argv[1]; os.makedirs(PV, exist_ok=True)
    if lenh == "bia":
        sf = skia.Surface(W, H); cv = sf.getCanvas(); luoi(cv, anh("H22"), {}, 0, .5, 0, "H22"); cv.drawRect(skia.Rect(0, 0, W, 400), lingrad((0, 0), (0, 400), (2, 14, 34), (2, 14, 34), 190, 0))
        robot(cv, "R02", 1290, 600, 1050, .1, False, -4, den=True, dai=700); cv.save(); cv.rotate(-2, W / 2, 150); text(cv, "XUỐNG ĐÁY ĐẠI DƯƠNG!", W / 2, 150, 138, (255, 220, 20), outline=26, oc=(12, 24, 60)); cv.restore()
        chu(cv, "10.935", 440, 560, 210); chu(cv, "MÉT", 440, 730, 120, VANG); n = "ĐÔ VÀ XU · ROBOT CÁ MẬP"; w = text_w(n, 46) / 2 + 40; cv.drawPath(rrect(470 - w, 930, 470 + w, 1030, 24), fill((24, 120, 170))); text(cv, n, 470, 996, 46)
        Image.fromarray(to_array(sf)[..., :3].copy()).save(f"{TAP}/daiduong01-dai-anh-bia.jpg", quality=92)
    elif lenh == "tieng": tieng(sys.argv[2])
    elif lenh == "xem":
        ts = [float(x) for x in sys.argv[2:]] or [max(c[0] + .75, (C[i + 1][0] if i + 1 < len(C) else DUR - 2) - .25) for i, c in enumerate(C)]
        for f in os.listdir(PV):
            if f.startswith("xem"): os.remove(os.path.join(PV, f))
        with ProcessPoolExecutor(5) as ex: Q = list(ex.map(anh_mot, ts))
        for q in range(0, len(Q), 12):
            B = Image.new("RGB", (1920, 1440)); d = ImageDraw.Draw(B)
            for i, (t, im) in enumerate(Q[q:q + 12]): B.paste(im, (i % 3 * 640, i // 3 * 360)); d.text((i % 3 * 640 + 300, i // 3 * 360 + 330), f"{t:.1f}s", fill="red", font_size=22)
            B.save(f"{PV}/xem{q // 12:02d}.jpg", quality=86)
        print(len(Q), "khung")
    else:
        so_ = [float(x) for x in sys.argv[2:] if x != "tiep"]; thu = len(so_) == 2; a, b = so_ if thu else (0, DUR); tam = os.path.join(PV, "tam_thu" if thu else "tam"); os.makedirs(tam, exist_ok=True)
        f0, f1 = int(a * FPS), int(b * FPS); N = max(5, min(30, (f1 - f0) // 300)); m = np.linspace(f0, f1, N + 1).astype(int); viec = [(int(m[i]), int(m[i + 1]), f"{tam}/d{i:02d}.mp4") for i in range(N)]
        with ProcessPoolExecutor(6) as ex:
            au = ex.submit(tieng, f"{tam}/tieng.wav")
            for i, o in enumerate(ex.map(doan, [z for z in viec if "tiep" not in sys.argv or not os.path.exists(z[2]) or so_khung(z[2]) != z[1] - z[0]])): print("đoạn", i + 1, "/", N, flush=True)
            au.result()
        open(f"{tam}/ds.txt", "w").write("".join(f"file 'd{i:02d}.mp4'\n" for i in range(N))); ra = f"{PV}/thu.mp4" if thu else f"{TAP}/daiduong01-dai-16x9.mp4"
        subprocess.run([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{tam}/ds.txt", "-ss", str(a), "-t", str(b - a), "-i", f"{tam}/tieng.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", ra], check=True); print("XONG", ra)
