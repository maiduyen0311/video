"""Bối cảnh hoạt hình (vector, có chuyển động): trời, đồi, cây cỏ, nước, tuyết, tro, hang đá, tàu ngầm,
cỗ máy thời gian và đường hầm thời gian. Khung 1920x1080, mặt đất nhân vật ~ GY."""
import math, random
import skia
from ve import *

W, H, GY = 1920, 1080, 930


def sky(cv, top, bot, y1=H):
    cv.drawRect(skia.Rect(0, 0, W, y1), lingrad((0, 0), (0, y1), top, bot))


def hills(cv, y, amp, c, seed, cam=0.0, par=0.3, freq=1.0, outline=0):
    p = skia.Path(); p.moveTo(-50, H + 50)
    for x in range(-50, W + 60, 20):
        xx = x + cam * par
        h = amp * (0.55 * math.sin(xx * 0.004 * freq + seed) + 0.3 * math.sin(xx * 0.011 * freq + seed * 2.3)
                   + 0.15 * math.sin(xx * 0.023 * freq + seed * 0.7))
        p.lineTo(x, y - h)
    p.lineTo(W + 50, H + 50); p.close()
    cv.drawPath(p, fill(c))
    if outline: cv.drawPath(p, stroke(mix(c, (0, 0, 0), 0.25), outline))


def ground(cv, y, c0, c1):
    p = skia.Path(); p.moveTo(-50, y + 10)
    for x in range(-50, W + 60, 40): p.lineTo(x, y + 6 * math.sin(x * 0.01))
    p.lineTo(W + 50, H + 50); p.lineTo(-50, H + 50); p.close()
    cv.drawPath(p, lingrad((0, y), (0, H), c0, c1))
    top = skia.Path(); top.moveTo(-50, y + 10)
    for x in range(-50, W + 60, 40): top.lineTo(x, y + 6 * math.sin(x * 0.01))
    cv.drawPath(top, stroke(mix(c0, (0, 0, 0), 0.3), 5))


def sun(cv, x, y, r, c=(255, 230, 120), glow=True):
    if glow: cv.drawPath(oval(x, y, r * 2.4, r * 2.4), radgrad((x, y), r * 2.4, c, c, 120, 0))
    cv.drawPath(oval(x, y, r, r), fill(c))


def cloud(cv, x, y, s, c=(255, 255, 255), a=235):
    for dx, dy, r in ((-60, 0, 40), (-20, -24, 50), (30, -10, 46), (70, 6, 34), (0, 10, 44)):
        cv.drawPath(oval(x + dx * s, y + dy * s, r * s, r * s * 0.8), fill(c, a))


# ------------------------------------------------------------------ cây cỏ
def fern(cv, x, y, s, t, c=(60, 140, 60), seed=0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    for k in range(7):
        a = -150 + k * 20 + 4 * math.sin(t * 1.4 + seed + k)
        r = math.radians(a); L = 120 - abs(k - 3) * 12
        ex, ey = math.cos(r) * L, math.sin(r) * L
        p = skia.Path(); p.moveTo(0, 0); p.quadTo(ex * 0.5, ey * 0.5 - 30, ex, ey)
        cv.drawPath(p, stroke(OUT, 9)); cv.drawPath(p, stroke(c, 5))
        for j in range(1, 7):
            u = j / 7; px, py = ex * u, ey * u - 30 * 4 * u * (1 - u) * 0.5
            for sg in (-1, 1):
                cv.drawPath(oval(px + sg * 8 * math.sin(r), py - sg * 8 * math.cos(r) * -1, 10 * (1 - u * 0.5), 5), fill(mix(c, (255, 255, 255), 0.1)))
    cv.restore()


def palm(cv, x, y, s, t, c=(56, 140, 70), seed=0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    lean = 30 * math.sin(seed)
    tr = P([(0, 0), (lean * 0.4, -180), (lean, -360)], closed=False)
    cv.drawPath(tr, stroke(OUT, 34)); cv.drawPath(tr, stroke((140, 104, 70), 26))
    for k in range(8): cv.drawLine(lean * k / 20 - 12, -40 * k - 20, lean * k / 20 + 12, -40 * k - 26, stroke((110, 80, 56), 4))
    sw = math.sin(t * 1.2 + seed) * 6
    for k in range(7):
        a = math.radians(-180 + k * 30 + sw)
        ex, ey = lean + math.cos(a) * 190, -360 + math.sin(a) * 110 + 60
        p = skia.Path(); p.moveTo(lean, -360); p.quadTo((lean + ex) / 2, -440, ex, ey)
        cv.drawPath(p, stroke(OUT, 30)); cv.drawPath(p, stroke(mix(c, (255, 255, 255), 0.05 * (k % 3)), 22))
    cv.restore()


def conifer(cv, x, y, s, t, c=(40, 96, 70), snow=False):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    shape(cv, rrect(-14, -60, 14, 4, 4), (100, 70, 50), 4)
    for k in range(4):
        yy = -50 - k * 70; w = 110 - k * 22
        tri = P([(-w, yy), (0, yy - 120), (w, yy)], smooth=False)
        shape(cv, tri, mix(c, (255, 255, 255), 0.05 * k), 5)
        if snow:
            sp = P([(-w * 0.55, yy - 52), (0, yy - 120), (w * 0.55, yy - 52), (w * 0.2, yy - 44), (0, yy - 56), (-w * 0.25, yy - 42)], smooth=False)
            cv.drawPath(sp, fill((250, 252, 255)))
    cv.restore()


def grass(cv, x, y, s, t, c=(80, 160, 70), seed=0):
    sw = math.sin(t * 2 + seed) * 5
    for k in range(5):
        a = -30 + k * 15
        p = skia.Path(); p.moveTo(x + (k - 2) * 5 * s, y)
        p.quadTo(x + (k - 2) * 8 * s, y - 30 * s, x + math.sin(math.radians(a)) * 40 * s + sw, y - (50 - abs(k - 2) * 8) * s)
        cv.drawPath(p, stroke(OUT, 6 * s)); cv.drawPath(p, stroke(c, 3.5 * s))


def rock(cv, x, y, s, c=(130, 126, 120), snow=False):
    p = P([(x - 90 * s, y + 4), (x - 80 * s, y - 50 * s), (x - 20 * s, y - 90 * s), (x + 50 * s, y - 70 * s), (x + 95 * s, y - 20 * s), (x + 90 * s, y + 4)], tension=0.35)
    shape(cv, p, lingrad((x, y - 90 * s), (x, y), mix(c, (255, 255, 255), 0.15), mix(c, (0, 0, 0), 0.15)), 5)
    if snow:
        cv.drawPath(P([(x - 70 * s, y - 56 * s), (x - 20 * s, y - 88 * s), (x + 50 * s, y - 68 * s), (x + 20 * s, y - 56 * s), (x - 30 * s, y - 60 * s)], tension=0.3), fill((250, 252, 255)))


def stump(cv, x, y, s):
    shape(cv, P([(x - 40 * s, y), (x - 30 * s, y - 110 * s), (x - 10 * s, y - 130 * s), (x + 5 * s, y - 100 * s), (x + 20 * s, y - 140 * s), (x + 34 * s, y - 100 * s), (x + 44 * s, y)], tension=0.2), (56, 44, 40), 5)


def reeds(cv, x, y, s, t, seed=0):
    for k in range(6):
        sw = math.sin(t * 1.5 + seed + k) * 6
        h = (120 + 40 * math.sin(seed * 3 + k)) * s
        bx = x + (k - 3) * 12 * s
        cv.drawLine(bx, y, bx + sw, y - h, stroke(OUT, 7)); cv.drawLine(bx, y, bx + sw, y - h, stroke((90, 140, 60), 4))
        if k % 2 == 0: shape(cv, capsule((bx + sw, y - h + 10), (bx + sw, y - h + 40), 6), (120, 80, 50), 3)


def particles(cv, t, kind, n=70, seed=1):
    rnd = random.Random(seed)
    for i in range(n):
        x0, y0, sp, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(0.5, 1.5), rnd.uniform(2, 6)
        if kind == "snow":
            y = (y0 + t * 90 * sp) % (H + 20) - 10; x = (x0 + 40 * math.sin(t * sp + i) - t * 40 * sp) % W
            cv.drawPath(oval(x, y, r, r), fill((255, 255, 255), 220))
        elif kind == "ash":
            y = (y0 + t * 30 * sp) % (H + 20) - 10; x = (x0 + 30 * math.sin(t * 0.6 * sp + i) + t * 20) % W
            cv.drawPath(oval(x, y, r * 0.8, r * 0.8), fill((90, 84, 80), 170))
        elif kind == "ember":
            y = (y0 - t * 60 * sp) % H; x = (x0 + 20 * math.sin(t * sp + i)) % W
            cv.drawPath(oval(x, y, r * 0.6, r * 0.6), fill((255, 140 + int(60 * math.sin(i)), 40), 200))
        elif kind == "bubble":
            y = (y0 - t * 80 * sp) % (H + 40); x = (x0 + 14 * math.sin(t * 2 * sp + i)) % W
            cv.drawPath(oval(x, y, r * 1.6, r * 1.6), stroke((230, 250, 255), 2.5, 170))
        elif kind == "firefly":
            y = y0 * 0.7 + 30 * math.sin(t * sp + i); x = (x0 + 40 * math.sin(t * 0.5 * sp + i * 2)) % W
            a = int(120 + 120 * math.sin(t * 3 * sp + i))
            cv.drawPath(oval(x, y, r * 2, r * 2), radgrad((x, y), r * 2, (255, 250, 150), (255, 250, 150), a, 0))
        elif kind == "dust":
            y = y0 * 0.9; x = (x0 + t * 60 * sp) % W
            cv.drawPath(oval(x, y, r * 0.6, r * 0.6), fill((255, 240, 200), 90))


def water(cv, y, t, c=(60, 120, 110), a=225, x0=-50, x1=W + 50):
    p = skia.Path(); p.moveTo(x0, y)
    for x in range(int(x0), int(x1) + 20, 20): p.lineTo(x, y + 5 * math.sin(x * 0.02 + t * 2))
    p.lineTo(x1, H + 50); p.lineTo(x0, H + 50); p.close()
    cv.drawPath(p, lingrad((0, y), (0, H), c, mix(c, (0, 0, 0), 0.4), a, 255))
    for k in range(14):
        xx = (k * 157 + t * 30) % (x1 - x0) + x0; yy = y + 30 + (k * 37) % 120
        cv.drawLine(xx, yy, xx + 60, yy, stroke((220, 250, 240), 3, 120))
    cv.drawPath(p, stroke(mix(c, (255, 255, 255), 0.4), 4))


# ------------------------------------------------------------------ cỗ máy thời gian
def time_machine(cv, x, y, s, t, kids=None, fly=0.0, shake=0.0):
    """kids: hàm vẽ 2 bé bên trong kính (nhận cv); fly: lửa phụt; shake: rung."""
    cv.save(); cv.translate(x + math.sin(t * 50) * 4 * shake, y + math.cos(t * 43) * 3 * shake); cv.scale(s, s)
    if fly > 0:
        for k in range(3):
            fl = 70 + 30 * math.sin(t * 30 + k) * fly
            cv.drawPath(P([(-40 + k * 40, 120), (-20 + k * 40, 120 + fl), (k * 40, 120)], tension=0.4), fill((255, 160 + k * 30, 40), 230))
    for sd in (-1, 1):
        shape(cv, P([(sd * 120, 40), (sd * 190, 120), (sd * 170, 130), (sd * 100, 100)], smooth=False), (230, 80, 60), 5)
    shape(cv, P([(-160, 20), (-150, 100), (-60, 130), (60, 130), (150, 100), (160, 20)], tension=0.35),
          lingrad((0, 20), (0, 130), (90, 200, 200), (40, 130, 150)), 6)
    shape(cv, rrect(-170, 0, 170, 40, 18), (230, 210, 90), 6)
    for k in range(5):
        on = int(t * 4 + k) % 2
        cv.drawPath(oval(-120 + k * 60, 20, 10, 10), fill((255, 80, 80) if on else (120, 255, 140)))
    dome = skia.Path(); dome.moveTo(-150, 4); dome.cubicTo(-150, -230, 150, -230, 150, 4); dome.close()
    cv.drawPath(dome, fill((190, 235, 250), 110))
    if kids:
        cv.save(); cv.clipPath(dome, doAntiAlias=True); kids(cv); cv.restore()
    cv.drawPath(dome, fill((220, 250, 255), 60))
    cv.drawPath(dome, stroke(OUT, 6))
    cv.drawPath(P([(-110, -60), (-90, -130), (-40, -160)], closed=False), stroke((255, 255, 255), 10, 170))
    # mặt đồng hồ
    shape(cv, oval(0, 82, 30, 30), (255, 255, 240), 5)
    a = t * 6; cv.drawLine(0, 82, 22 * math.cos(a), 82 + 22 * math.sin(a), stroke((220, 40, 40), 4))
    shape(cv, capsule((0, -170), (0, -200), 5), (200, 200, 210), 4)
    cv.drawPath(oval(0, -206, 12, 12), fill((255, 90, 90) if int(t * 3) % 2 else (255, 220, 90)))
    cv.drawPath(oval(0, -206, 12, 12), stroke(OUT, 4))
    cv.restore()


def tunnel(cv, t, hue=0.0):
    """Đường hầm thời gian xoáy (nền chuyển cảnh)."""
    cv.drawRect(skia.Rect(0, 0, W, H), fill((20, 10, 50)))
    cx, cy = W / 2, H / 2
    cols = [(120, 60, 220), (60, 160, 240), (250, 90, 190), (80, 220, 200), (250, 200, 60)]
    for k in range(16, 0, -1):
        r = ((k * 90 + t * 900) % 1500)
        c = cols[(k + int(t * 900 / 90)) % len(cols)]
        rot = t * 120 + k * 15
        cv.save(); cv.translate(cx, cy); cv.rotate(rot)
        p = skia.Path()
        for j in range(13):
            a = j / 12 * 2 * math.pi; rr = r * (1 + 0.08 * math.sin(a * 3 + t * 5))
            (p.moveTo if j == 0 else p.lineTo)(rr * math.cos(a), rr * math.sin(a) * 0.62)
        p.close()
        cv.drawPath(p, stroke(c, 10 + r * 0.03, int(200 * min(1, r / 300))))
        cv.restore()
    rnd = random.Random(5)
    for i in range(90):
        a = rnd.uniform(0, 2 * math.pi); d0 = rnd.uniform(0, 1)
        d = ((d0 + t * 1.4) % 1) ** 2 * 1100
        x, y = cx + math.cos(a) * d, cy + math.sin(a) * d * 0.62
        x2, y2 = cx + math.cos(a) * d * 0.88, cy + math.sin(a) * d * 0.62 * 0.88
        cv.drawLine(x, y, x2, y2, stroke((255, 255, 255), 2 + d / 300, 220))


# ------------------------------------------------------------------ các cảnh
def scene_intro(cv, t, cam):
    """Sân nhà hôm nay (dùng cho mở đầu và kết)."""
    sky(cv, (110, 190, 250), (200, 235, 255)); sun(cv, 1650, 160, 70)
    cloud(cv, (300 + t * 15) % 2200 - 150, 170, 1.2); cloud(cv, (1100 + t * 10) % 2200 - 150, 250, 0.9)
    hills(cv, 720, 70, (120, 200, 120), 1, cam, 0.2)
    # ngôi nhà
    shape(cv, rrect(1260, 430, 1700, 760, 6), (250, 230, 190), 6)
    shape(cv, P([(1230, 450), (1480, 280), (1730, 450)], smooth=False), (210, 80, 70), 6)
    for wx in (1320, 1560): shape(cv, rrect(wx, 500, wx + 90, 590, 6), (170, 220, 250), 5)
    shape(cv, rrect(1450, 610, 1530, 760, 6), (150, 100, 70), 5)
    hills(cv, 800, 30, (100, 186, 100), 4, cam, 0.5)
    for k in range(22):   # hàng rào
        x = 60 + k * 90
        shape(cv, P([(x, 800), (x, 690), (x + 25, 670), (x + 50, 690), (x + 50, 800)], smooth=False), (250, 250, 245), 4)
    cv.drawRect(skia.Rect(0, 720, W, 736), fill((250, 250, 245))); cv.drawRect(skia.Rect(0, 720, W, 736), stroke(OUT, 4))
    ground(cv, 800, (110, 196, 90), (80, 160, 70))
    for k in range(18): grass(cv, 40 + k * 110, 830 + (k * 37) % 120, 1, t, seed=k)


def scene_tro_bui(cv, t, cam):
    sky(cv, (60, 50, 56), (150, 110, 90)); sun(cv, 1500, 300, 60, (240, 160, 110))
    hills(cv, 640, 120, (78, 66, 66), 2, cam, 0.2)
    for k in range(5):
        x = 200 + k * 380; cv.drawPath(oval(x + 30 * math.sin(t * 0.3 + k), 560, 160, 60), fill((60, 54, 56), 100))
    hills(cv, 760, 50, (96, 84, 80), 5, cam, 0.4)
    for x, s in ((260, 1.4), (720, 1.0), (1500, 1.6), (1780, 1.1), (1100, 0.8)): stump(cv, x, 790 + s * 20, s)
    ground(cv, 820, (118, 104, 96), (84, 72, 68))
    for k in range(9): rock(cv, 100 + k * 230, 900 + (k * 53) % 120, 0.35 + 0.1 * (k % 3), (100, 94, 90))


def scene_dam_lay(cv, t, cam):
    sky(cv, (150, 200, 170), (240, 230, 170)); sun(cv, 1500, 180, 80, (255, 240, 160))
    hills(cv, 560, 110, (70, 130, 90), 3, cam, 0.2)
    for x, s in ((120, 1.1), (420, 0.8), (1700, 1.2), (1460, 0.9)): palm(cv, x, 640, s, t, seed=x)
    hills(cv, 650, 40, (60, 120, 70), 6, cam, 0.4)
    ground(cv, 820, (88, 120, 60), (60, 90, 40))
    for x, s in ((60, 1.2), (900, 0.9), (1880, 1.1)): fern(cv, x, 850, s, t, seed=x)


def scene_dam_lay_fg(cv, t, cam):
    water(cv, 700, t, (70, 120, 100), 200, x0=640)
    for x in (700, 1300, 1860): reeds(cv, x, 940, 1.1, t, seed=x)


def scene_rung(cv, t, cam):
    sky(cv, (170, 220, 200), (240, 245, 210)); sun(cv, 300, 160, 60)
    hills(cv, 600, 90, (90, 160, 110), 2, cam, 0.2)
    for x, s in ((1100, 1.1), (1500, 1.3), (1800, 1.0), (700, 0.9)): conifer(cv, x, 720, s, t, (50, 120, 70))
    hills(cv, 740, 40, (80, 150, 80), 6, cam, 0.4)
    ground(cv, 800, (110, 170, 80), (80, 140, 60))
    for x, s in ((80, 1.3), (520, 1.0), (1240, 1.2), (1700, 1.4), (1900, 1.0)): fern(cv, x, 860 + (x % 70), s, t, seed=x)
    for k in range(16): grass(cv, 60 + k * 120, 900 + (k * 41) % 120, 1.0, t, seed=k)


def scene_bo_song(cv, t, cam):
    sky(cv, (130, 200, 240), (230, 240, 230)); sun(cv, 1600, 150, 60); cloud(cv, 400 + t * 8, 160, 1.0)
    hills(cv, 600, 80, (150, 170, 120), 1, cam, 0.2)
    ground(cv, 760, (200, 180, 130), (170, 150, 100))
    water(cv, 820, t, (60, 150, 190), 230, x0=1080)
    for k in range(8): rock(cv, 60 + k * 130, 900 + (k * 31) % 80, 0.25, (170, 150, 120))


def scene_rung_thua(cv, t, cam, eaten=0.0):
    sky(cv, (150, 200, 240), (250, 230, 190)); sun(cv, 300, 140, 60)
    hills(cv, 640, 60, (200, 180, 130), 1, cam, 0.2)
    cay_dau_bang = __import__("con_vat").cay_dau_bang
    cay_dau_bang(cv, 1700, 760, 0.7, t)
    cay_dau_bang(cv, 300, 760, 0.6, t)
    ground(cv, 780, (210, 180, 120), (180, 150, 90))
    for k in range(14): grass(cv, 60 + k * 140, 900 + (k * 41) % 120, 1.0, t, (170, 160, 80), seed=k)


def scene_dong_co(cv, t, cam):
    sky(cv, (120, 190, 240), (250, 230, 170)); sun(cv, 1700, 180, 60); cloud(cv, 600 + t * 10, 200, 1.1)
    hills(cv, 640, 60, (190, 190, 110), 2, cam, 0.2)
    hills(cv, 720, 40, (170, 180, 90), 7, cam, 0.4)
    ground(cv, 790, (190, 190, 100), (150, 160, 70))
    for k in range(22): grass(cv, 40 + k * 90, 840 + (k * 47) % 200, 1.3, t, (160, 170, 60), seed=k)


def scene_tau_ngam(cv, t, cam, deep=1.0):
    """Trong tàu ngầm: tường kim loại + ô cửa sổ tròn lớn nhìn ra biển (biển vẽ bởi sea())."""
    pass


def sea(cv, t):
    cv.drawRect(skia.Rect(0, 0, W, H), lingrad((0, 0), (0, H), (40, 120, 180), (8, 30, 70)))
    for k in range(7):
        x = (k * 300 + t * 20) % (W + 400) - 200
        cv.drawPath(P([(x, 0), (x + 80, 0), (x + 240, H), (x + 120, H)], smooth=False), fill((200, 240, 255), 18))


def cabin(cv, t, win=(1180, 470, 430)):
    wx, wy, wr = win
    hole = skia.Path(); hole.addRect(skia.Rect(0, 0, W, H)); hole.addCircle(wx, wy, wr)
    hole.setFillType(skia.PathFillType.kEvenOdd)
    cv.drawPath(hole, lingrad((0, 0), (0, H), (120, 130, 140), (70, 78, 90)))
    for x in range(80, W, 260):
        for y in (80, 980):
            cv.drawPath(oval(x, y, 10, 10), fill((170, 176, 186))); cv.drawPath(oval(x, y, 10, 10), stroke(OUT, 3))
    cv.drawRect(skia.Rect(0, 900, W, H), fill((70, 74, 84)))
    cv.drawLine(0, 900, W, 900, stroke(OUT, 5))
    cv.drawPath(oval(wx, wy, wr + 40, wr + 40), stroke((200, 160, 70), 60))
    cv.drawPath(oval(wx, wy, wr + 70, wr + 70), stroke(OUT, 6)); cv.drawPath(oval(wx, wy, wr + 10, wr + 10), stroke(OUT, 6))
    for k in range(12):
        a = k / 12 * 2 * math.pi
        cv.drawPath(oval(wx + math.cos(a) * (wr + 40), wy + math.sin(a) * (wr + 40), 9, 9), fill((120, 90, 40)))
    cv.drawPath(P([(wx - wr * 0.7, wy - wr * 0.3), (wx - wr * 0.45, wy - wr * 0.7), (wx - wr * 0.1, wy - wr * 0.85)], closed=False), stroke((255, 255, 255), 14, 60))
    # đèn đỏ nhấp nháy
    on = int(t * 2) % 2
    cv.drawPath(oval(300, 160, 30, 30), fill((255, 70, 70) if on else (120, 40, 40)))
    cv.drawPath(oval(300, 160, 30, 30), stroke(OUT, 5))


def scene_bang_ha(cv, t, cam):
    sky(cv, (160, 190, 220), (230, 240, 250))
    hills(cv, 560, 160, (210, 225, 240), 3, cam, 0.15, outline=4)
    hills(cv, 680, 70, (226, 236, 246), 8, cam, 0.3, outline=4)
    for x, s in ((150, 0.9), (1750, 1.0), (1550, 0.7)): conifer(cv, x, 760, s, t, (50, 90, 80), snow=True)
    ground(cv, 790, (240, 246, 252), (210, 220, 235))
    for k in range(6): rock(cv, 200 + k * 330, 900 + (k * 53) % 90, 0.3, (140, 140, 150), snow=True)


def scene_hang(cv, t, cam):
    fl = 0.85 + 0.15 * math.sin(t * 13) * math.sin(t * 7.3)
    cv.drawRect(skia.Rect(0, 0, W, H), fill((50, 34, 28)))
    wall = P([(-40, -40), (W + 40, -40), (W + 40, 820), (1500, 760), (900, 790), (300, 760), (-40, 820)], tension=0.3)
    cv.drawPath(wall, lingrad((0, 0), (0, 820), (150, 100, 70), (110, 70, 50)))
    cv.drawPath(oval(1080, 820, 900 * fl, 600 * fl), radgrad((1080, 820), 900 * fl, (255, 170, 80), (255, 170, 80), 110, 0))
    for k in range(9):
        cv.drawPath(P([(k * 230, 0), (k * 230 + 60, 140 + (k % 3) * 40), (k * 230 + 120, 0)], tension=0.4), fill((90, 60, 44)))
    # tranh hang động (màu đất son)
    def horse(x, y, s, c):
        cv.save(); cv.translate(x, y); cv.scale(s, s)
        cv.drawPath(P([(-90, 0), (-60, -40), (40, -44), (90, -20), (130, -70), (160, -60), (140, -10), (90, 20), (60, 70), (40, 20), (-40, 20), (-60, 70), (-80, 20)], tension=0.35), fill(c, 220))
        cv.drawPath(P([(-90, 0), (-120, 10), (-140, 40)], closed=False), stroke(c, 10, 220))
        cv.restore()
    def bull(x, y, s, c):
        cv.save(); cv.translate(x, y); cv.scale(s, s)
        cv.drawPath(P([(-120, 0), (-100, -60), (60, -70), (120, -40), (150, -30), (140, 10), (110, 20), (90, 80), (70, 30), (-60, 30), (-80, 80), (-100, 20)], tension=0.35), fill(c, 220))
        for sd in (0, 20): cv.drawPath(P([(130 + sd * 0.3, -50), (150 + sd, -110), (110 + sd, -120)], closed=False), stroke(c, 8, 220))
        cv.restore()
    horse(500, 360, 1.3, (170, 50, 30)); bull(1050, 300, 1.4, (40, 26, 22)); horse(1550, 420, 1.0, (190, 110, 40))
    bull(780, 560, 0.8, (170, 60, 30))
    for hx, hy in ((260, 520), (1760, 250)):
        cv.drawPath(oval(hx, hy, 34, 40), fill((200, 80, 40), 160))
        for k in range(5): cv.drawPath(capsule((hx - 24 + k * 12, hy - 20), (hx - 30 + k * 15, hy - 70 + abs(k - 2) * 8), 7), fill((200, 80, 40), 160))
    ground(cv, 800, (100, 70, 54), (70, 50, 40))
    cv.drawRect(skia.Rect(0, 0, W, H), fill((255, 140, 60), int(20 * fl)))


def campfire(cv, x, y, t, s=1.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    for k in range(-2, 3): shape(cv, capsule((k * 20 - 40, 10), (k * 20 + 40, -6 + (k % 2) * 12), 9), (110, 70, 40), 4)
    for k, (c, h) in enumerate([((255, 120, 40), 150), ((255, 190, 60), 110), ((255, 245, 180), 60)]):
        f = h * (0.85 + 0.15 * math.sin(t * 17 + k * 2))
        sw = 10 * math.sin(t * 9 + k)
        cv.drawPath(P([(-50 + k * 14, 0), (-30 + k * 10 + sw, -f * 0.5), (sw * 1.5, -f), (30 - k * 10 + sw, -f * 0.5), (50 - k * 14, 0)], tension=0.4), fill(c, 235))
    cv.restore()


SCENES = dict(intro=scene_intro, tro_bui=scene_tro_bui, dam_lay=scene_dam_lay, rung=scene_rung, bo_song=scene_bo_song,
              rung_thua=scene_rung_thua, dong_co=scene_dong_co, bang_ha=scene_bang_ha, hang=scene_hang)
