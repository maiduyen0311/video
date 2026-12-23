"""Con vật + bối cảnh riêng của TẬP 03 (trước khủng long). Con vật quay mặt sang TRÁI, gốc = mặt đất dưới thân."""
import math, random
import skia
from ve import *
from con_vat import quad_legs, eye
import canh
from canh import W, H, GY


# ====================================================================== con vật
def stromatolite(cv, x, y, s, k=0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    dome = skia.Path(); dome.moveTo(-90, 10); dome.cubicTo(-95, -130, 95, -130, 90, 10); dome.close()
    shape(cv, dome, lingrad((0, -110), (0, 10), (150, 140, 110), (100, 92, 74)), 5)
    cv.save(); cv.clipPath(dome, doAntiAlias=True)
    for j in range(7):
        yy = -95 + j * 15
        p = skia.Path(); p.moveTo(-100, yy + 10); p.quadTo(0, yy - 14, 100, yy + 10)
        cv.drawPath(p, stroke((80, 120, 70) if j == 0 else (120, 110, 86), 5 if j == 0 else 3))
    cv.restore()
    cv.drawPath(P([(-60, -80), (0, -100), (60, -80)], closed=False), stroke((70, 150, 90), 8))
    cv.restore()


def trilobite(cv, t, walk=0.0):
    for k in range(8):   # chân
        a = math.sin(walk * 10 + k * 0.9) * 6
        cv.drawLine(-50 + k * 14, -6, -54 + k * 14 + a, 6, stroke(OUT, 4))
    body = P([(-70, -6), (-60, -36), (0, -46), (60, -34), (84, -12), (70, -4)], tension=0.4)
    shape(cv, body, lingrad((0, -46), (0, 0), (176, 140, 100), (120, 90, 62)), 5)
    for k in range(7): cv.drawLine(-14 + k * 13, -42 + abs(k - 3), -14 + k * 13, -6, stroke((100, 74, 52), 3))
    shape(cv, P([(-74, -4), (-66, -34), (-30, -44), (-16, -30), (-20, -4)], tension=0.4), (190, 152, 108), 5)
    shape(cv, oval(-44, -30, 11, 8), (60, 50, 40), 3)
    cv.drawPath(oval(-46, -32, 4, 3), fill((230, 230, 240)))
    cv.drawPath(P([(84, -12), (100, -18), (96, -4)], smooth=False), fill((120, 90, 62)))


def anomalocaris(cv, t, grab=0.0):
    c, d = (210, 100, 80), (160, 66, 56)
    body = P([(-110, 0), (-90, -30), (40, -34), (120, -14), (130, 0), (120, 14), (40, 34), (-90, 30)], tension=0.4)
    for k in range(11):     # vây hai bên uốn sóng
        x = -80 + k * 18; ph = math.sin(t * 7 - k * 0.7) * 10
        shape(cv, oval(x, -30 - ph * 0.3, 14, 20 + ph), mix(c, (255, 255, 255), 0.2), 3)
        shape(cv, oval(x, 30 + ph * 0.3, 14, 20 - ph), d, 3)
    shape(cv, body, lingrad((0, -34), (0, 34), c, d), 5)
    for k in range(9): cv.drawLine(-70 + k * 22, -28, -70 + k * 22, 28, stroke(d, 2.5))
    for sd in (-1, 1):   # quạt đuôi
        shape(cv, P([(120, 0), (180, sd * 40 + 6 * math.sin(t * 5)), (170, sd * 10)], tension=0.3), (230, 140, 90), 4)
    for sd in (-1, 1):   # mắt cuống
        cv.drawLine(-90, sd * 20, -110, sd * 44, stroke(OUT, 8)); cv.drawLine(-90, sd * 20, -110, sd * 44, stroke(c, 4))
        shape(cv, oval(-112, sd * 48, 12, 10), (30, 30, 40), 3)
        cv.drawPath(oval(-115, sd * 50, 4, 4), fill((255, 255, 255)))
    for sd in (-1, 1):   # hai càng có gai cuộn lại
        curl = 0.6 + 0.4 * math.sin(t * 2) if grab < 0.5 else 0.2
        pts = []; x, y, a = -110, sd * 8, math.pi
        for k in range(9):
            pts.append((x, y)); a += sd * curl * 0.35; x += math.cos(a) * 16; y += math.sin(a) * 16
        pa = P(pts, closed=False)
        cv.drawPath(pa, stroke(OUT, 20)); cv.drawPath(pa, stroke((240, 150, 110), 13))
        for px, py in pts[1::2]: cv.drawLine(px, py, px - 4, py + sd * 12, stroke(OUT, 3))


def dunkleosteus(cv, t, open_=0.0):
    sw = math.sin(t * 2.5)
    body = P([(-150, -40), (0, -70), (160, -40), (280, -10 + sw * 10), (330, -50 + sw * 18), (320, 0 + sw * 14),
              (330, 50 + sw * 18), (280, 14 + sw * 10), (160, 40), (0, 60), (-150, 40)], tension=0.4)
    shape(cv, body, lingrad((0, -70), (0, 60), (110, 120, 130), (70, 76, 86)), 6)
    shape(cv, P([(40, -66), (90, -110), (120, -52)], tension=0.3), (90, 100, 110), 5)
    ja = open_ * 22
    cv.save(); cv.rotate(ja, -150, 20)
    jaw = P([(-250, 20), (-200, 50), (-80, 60), (-60, 30)], tension=0.3)
    shape(cv, jaw, (150, 130, 100), 6)
    cv.drawPath(P([(-250, 20), (-236, 4), (-222, 22)], smooth=False), fill((240, 236, 220)))
    cv.restore()
    head = P([(-260, 20), (-250, -30), (-180, -80), (-60, -86), (20, -60), (30, 30), (-60, 40), (-200, 34)], tension=0.35)
    shape(cv, head, lingrad((0, -86), (0, 40), (176, 156, 120), (130, 112, 84)), 7)
    for x0, y0, x1, y1 in ((-180, -76, -150, 30), (-80, -84, -60, 36), (-150, -20, 10, -20)):
        cv.drawLine(x0, y0, x1, y1, stroke((100, 84, 60), 4))
    cv.drawPath(P([(-260, 20), (-244, 0), (-228, 22)], smooth=False), fill((240, 236, 220)))
    shape(cv, oval(-190, -30, 18, 18), (240, 220, 160), 5)
    cv.drawPath(oval(-194, -30, 9, 9), fill((20, 20, 24)))


def tiktaalik(cv, t, lift=0.0):
    c, d = (120, 130, 80), (84, 94, 56)
    up = lift * 30
    tail = P([(60, -20), (160, -10 + 6 * math.sin(t * 3)), (230, -14 + 10 * math.sin(t * 3)), (240, 10), (160, 6), (60, 0)], tension=0.4)
    shape(cv, tail, d, 5)
    body = P([(-120, -20 - up), (-40, -46 - up * 0.6), (60, -36), (90, -10), (60, 4), (-60, 4 - up * 0.3), (-120, -6 - up)], tension=0.4)
    shape(cv, body, lingrad((0, -50), (0, 4), c, d), 5)
    for k in range(6): cv.drawPath(oval(-50 + k * 22, -30 - up * 0.4, 6, 4), fill(d))
    head = P([(-200, -16 - up), (-180, -40 - up), (-110, -44 - up), (-100, -10 - up), (-190, -4 - up)], tension=0.4)
    shape(cv, head, c, 5)
    cv.drawLine(-198, -12 - up, -120, -12 - up, stroke(OUT, 3))
    eye(cv, -150, -38 - up, 9, look=(-1, -0.3), blink=(t % 3.3) < 0.1)
    # vây ngực chống xuống đất (có "cổ tay")
    elbow = (-90, -6 - up * 0.4); paw = (-110, 0)
    shape(cv, capsule((-70, -20 - up * 0.6), elbow, 12, 10), d, 4)
    shape(cv, capsule(elbow, paw, 10, 8), d, 4)
    shape(cv, P([(paw[0] - 22, 4), (paw[0], -8), (paw[0] + 18, 4)], tension=0.3), (150, 160, 100), 4)


def meganeura(cv, t):
    fl = math.sin(t * 40)
    for sd, ph in ((1, 0), (-1, 0.5)):
        for k, dx in enumerate((-18, 12)):
            a = fl * (1 if k == 0 else -1) * 0.4
            wing = P([(dx, 0), (dx - 30, -150 * sd * (1 - abs(a) * 0.5)), (dx + 26, -160 * sd * (1 - abs(a) * 0.5)), (dx + 30, -10 * sd)], tension=0.35)
            cv.drawPath(wing, fill((200, 230, 255), 110)); cv.drawPath(wing, stroke((60, 80, 110), 3, 200))
    abd = P([(10, 0), (120, -4), (200, -6), (210, 2), (120, 6)], tension=0.3)
    shape(cv, abd, (60, 140, 120), 4)
    for k in range(7): cv.drawLine(40 + k * 22, -6, 40 + k * 22, 6, stroke(OUT, 2.5))
    shape(cv, oval(-10, 0, 26, 14), (50, 120, 110), 4)
    shape(cv, oval(-40, 0, 16, 16), (60, 150, 130), 4)
    for sd in (-1, 1): cv.drawPath(oval(-46, sd * 8, 9, 9), fill((150, 40, 40)))


def arthropleura(cv, t, walk=0.0):
    n = 18
    for k in range(n):
        x = -200 + k * 24; y = -30 + 4 * math.sin(k * 0.6 + walk * 4)
        a = math.sin(walk * 12 - k * 0.8) * 6
        for sd in (0, 1):
            cv.drawLine(x, y + 14, x - 6 + a + sd * 8, 4, stroke(OUT, 4))
    for k in range(n - 1, -1, -1):
        x = -200 + k * 24; y = -30 + 4 * math.sin(k * 0.6 + walk * 4)
        shape(cv, rrect(x - 16, y - 20, x + 16, y + 18, 10), (110, 70, 50) if k % 2 else (130, 86, 60), 4)
        cv.drawPath(oval(x, y - 8, 6, 3), fill((200, 150, 110)))
    hx = -216; hy = -30 + 4 * math.sin(walk * 4)
    shape(cv, oval(hx, hy, 20, 18), (90, 58, 42), 4)
    for sd in (-1, 1): cv.drawLine(hx - 14, hy - 6, hx - 50, hy - 26 * sd - 10 + 6 * math.sin(t * 5 + sd), stroke(OUT, 4))


def dimetrodon(cv, t, walk=0.0, stride=0.0):
    c, d = (150, 110, 80), (110, 78, 56)
    legs = [(-80, -60, 60, 0.0, False), (70, -56, 60, 0.5, False), (-60, -58, 60, 0.5, True), (90, -54, 60, 0.0, True)]
    quad_legs(cv, t, legs, walk, 16 * stride, 10 * stride, d, 14, False)
    tail = P([(110, -70), (200, -50), (290, -20 + 6 * math.sin(t * 2))], closed=False)
    cv.drawPath(tail, stroke(OUT, 30)); cv.drawPath(tail, stroke(c, 20))
    sail = skia.Path(); sail.moveTo(-70, -90)
    for k in range(12):
        x = -70 + k * 16; h = 150 * math.sin(math.pi * (k + 0.5) / 12)
        sail.lineTo(x, -90 - h)
    sail.lineTo(120, -90); sail.close()
    shape(cv, sail, lingrad((0, -240), (0, -90), (230, 110, 70), (190, 80, 60)), 5)
    for k in range(12):
        x = -70 + k * 16; h = 150 * math.sin(math.pi * (k + 0.5) / 12)
        cv.drawLine(x, -90, x, -90 - h, stroke((120, 50, 40), 3))
    body = P([(-110, -80), (-40, -110), (90, -100), (130, -70), (90, -44), (-80, -44)], tension=0.45)
    shape(cv, body, lingrad((0, -110), (0, -44), c, d), 5)
    head = P([(-200, -70), (-190, -100), (-120, -110), (-90, -80), (-110, -54), (-190, -52)], tension=0.4)
    shape(cv, head, c, 5)
    cv.drawLine(-196, -64, -116, -64, stroke(OUT, 3.5))
    for k in range(5): cv.drawPath(P([(-190 + k * 14, -64), (-185 + k * 14, -54), (-180 + k * 14, -64)], smooth=False), fill((250, 250, 240)))
    eye(cv, -140, -90, 9, look=(-1, 0), blink=(t % 3.7) < 0.1)
    quad_legs(cv, t, legs, walk, 16 * stride, 10 * stride, c, 14, True)


def lystrosaurus(cv, t, walk=0.0, stride=0.0):
    c, d = (180, 150, 110), (140, 112, 80)
    legs = [(-50, -40, 40, 0.0, False), (50, -40, 40, 0.5, False), (-40, -38, 40, 0.5, True), (60, -38, 40, 0.0, True)]
    quad_legs(cv, t, legs, walk, 12 * stride, 8 * stride, d, 15, False)
    bob = abs(math.sin(walk * 2 * math.pi)) * 4 * stride
    cv.save(); cv.translate(0, -bob)
    body = P([(-80, -60), (-30, -100), (60, -96), (100, -60), (80, -30), (-60, -30)], tension=0.45)
    shape(cv, body, lingrad((0, -100), (0, -30), c, d), 5)
    shape(cv, P([(100, -60), (124, -54), (100, -44)], tension=0.3), d, 4)
    head = P([(-140, -40), (-140, -80), (-100, -96), (-60, -80), (-60, -50), (-100, -34)], tension=0.4)
    shape(cv, head, c, 5)
    shape(cv, P([(-140, -50), (-160, -40), (-150, -26), (-130, -32)], tension=0.3), (110, 90, 70), 4)
    shape(cv, P([(-120, -40), (-126, -10), (-112, -38)], tension=0.2), (250, 245, 230), 3)
    eye(cv, -106, -74, 9, look=(-1, 0), blink=(t % 2.9) < 0.1)
    cv.drawPath(oval(-80, -60, 10, 6), fill((240, 140, 140), 120))
    cv.restore()
    quad_legs(cv, t, legs, walk, 12 * stride, 8 * stride, c, 15, True)


def eoraptor(cv, t, walk=0.0, stride=0.0):
    c, d = (120, 160, 90), (80, 120, 60)
    for side, ph in ((0, 0.5), (1, 0.0)):
        a = (walk + ph) * 2 * math.pi
        hip = (20, -110); foot = (20 + math.sin(a) * 40 * stride, -max(0, math.cos(a)) * 24 * stride)
        knee = (lerp(hip[0], foot[0], 0.5) - 20, lerp(hip[1], foot[1], 0.5))
        cc = c if side else d
        shape(cv, capsule(hip, knee, 14, 9), cc, 4); shape(cv, capsule(knee, foot, 9, 6), cc, 4)
        shape(cv, P([(foot[0] - 20, foot[1] + 2), (foot[0], foot[1] - 6), (foot[0] + 8, foot[1] + 2)], tension=0.3), cc, 3)
        if side == 0:
            bob = abs(math.sin(walk * 2 * math.pi)) * 6 * stride
            cv.save(); cv.translate(0, -bob)
            tail = P([(40, -130), (120, -140), (200, -130 + 8 * math.sin(t * 6))], closed=False)
            cv.drawPath(tail, stroke(OUT, 22)); cv.drawPath(tail, stroke(c, 14))
            body = P([(-40, -140), (0, -160), (60, -150), (70, -120), (20, -100), (-40, -112)], tension=0.45)
            shape(cv, body, lingrad((0, -160), (0, -100), c, d), 5)
            for k in range(5): cv.drawPath(oval(-10 + k * 14, -146, 5, 3), fill(d))
            neck = P([(-30, -140), (-60, -170), (-70, -190), (-50, -194), (-30, -160), (-10, -130)], tension=0.4)
            shape(cv, neck, c, 5)
            cv.save(); cv.translate(-70, -196)
            hd = P([(-50, 4), (-40, -14), (0, -18), (16, -4), (6, 12), (-40, 12)], tension=0.4)
            shape(cv, hd, c, 5)
            cv.drawLine(-48, 6, -4, 6, stroke(OUT, 3))
            for k in range(4): cv.drawPath(P([(-44 + k * 9, 6), (-41 + k * 9, 12), (-38 + k * 9, 6)], smooth=False), fill((255, 255, 255)))
            eye(cv, -6, -6, 7, look=(-1, 0))
            cv.restore()
            arm = (-30 + 8 * math.sin(t * 8), -120)
            shape(cv, capsule((-20, -130), arm, 6, 5), d, 3)
            cv.restore()


DRAW3 = dict(trilobite=trilobite, anomalocaris=anomalocaris, dunkleosteus=dunkleosteus, tiktaalik=tiktaalik,
             meganeura=meganeura, arthropleura=arthropleura, dimetrodon=dimetrodon, lystrosaurus=lystrosaurus, eoraptor=eoraptor)


def draw3(cv, kind, x, y, s, t, face=-1, rot=0, **kw):
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s * (-face), s)
    DRAW3[kind](cv, t, **kw)
    cv.restore()


# ====================================================================== cảnh vật
def volcano(cv, x, y, s, t, erupt=1.0, c=(90, 60, 56)):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    if erupt > 0:
        for k in range(5):
            u = ((t * 0.5 + k * 0.2) % 1)
            cv.drawPath(oval(-20 + 30 * math.sin(k * 2 + t), -300 - 260 * u, 60 + 90 * u, 50 + 70 * u), fill((70, 60, 64), int(200 * (1 - u) * erupt)))
        cv.drawPath(oval(0, -300, 160, 110), radgrad((0, -300), 160, (255, 170, 60), (255, 120, 40), int(200 * erupt), 0))
    m = P([(-330, 0), (-60, -290), (60, -290), (330, 0)], tension=0.15)
    shape(cv, m, lingrad((0, -300), (0, 0), mix(c, (255, 255, 255), 0.1), mix(c, (0, 0, 0), 0.3)), 6)
    if erupt > 0:
        for k, dx in enumerate((-30, 10, 40)):
            fl = P([(-50 + dx * 0.3, -288), (dx - 10, -200 + 30 * math.sin(t * 2 + k)), (dx + 10, -140 + 20 * math.sin(t * 1.4 + k)), (dx + 25, -200), (40 + dx * 0.3, -288)], tension=0.4)
            cv.drawPath(fl, fill((255, 110 + k * 30, 40), int(235 * erupt)))
    cv.restore()


def lepido(cv, x, y, s, t, seed=0):
    """Cây vảy (Lepidodendron) rừng than đá."""
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    tr = rrect(-30, -620, 30, 10, 20)
    shape(cv, tr, lingrad((-30, 0), (30, 0), (110, 120, 70), (80, 90, 50)), 6)
    cv.save(); cv.clipPath(tr, doAntiAlias=True)
    for r in range(26):
        for c_ in range(3):
            xx = -30 + c_ * 30 + (r % 2) * 15; yy = -620 + r * 24
            cv.drawPath(P([(xx, yy - 10), (xx + 10, yy), (xx, yy + 10), (xx - 10, yy)], smooth=False), stroke((60, 70, 40), 2.5))
    cv.restore()
    sw = math.sin(t * 1.1 + seed) * 4
    for sd in (-1, 1):
        br = P([(0, -600), (sd * 70 + sw, -700), (sd * 120 + sw, -760)], closed=False)
        cv.drawPath(br, stroke(OUT, 30)); cv.drawPath(br, stroke((100, 110, 60), 22))
        for k in range(8):
            u = k / 8; bx = sd * (20 + 100 * u) + sw; by = -640 - 120 * u
            cv.drawLine(bx, by, bx + sd * 30, by - 30, stroke((60, 130, 60), 8))
            cv.drawLine(bx, by, bx - sd * 10, by - 36, stroke((70, 150, 70), 8))
    cv.restore()


def seafloor(cv, t, deep=0.0):
    """Đáy biển (cho kỷ Cambri / Devon): nước, tia nắng, cát, rong."""
    top = mix((40, 140, 190), (10, 50, 100), deep); bot = mix((10, 50, 110), (4, 16, 40), deep)
    cv.drawRect(skia.Rect(-200, -200, W + 200, H + 200), lingrad((0, 0), (0, H), top, bot))
    for k in range(7):
        x = (k * 300 + t * 20) % (W + 400) - 200
        cv.drawPath(P([(x, -10), (x + 80, -10), (x + 240, 800), (x + 120, 800)], smooth=False), fill((220, 250, 255), int(22 * (1 - deep))))
    canh.hills(cv, 780, 50, mix((80, 110, 130), (30, 50, 70), deep), 3, 0, 0.2)
    p = skia.Path(); p.moveTo(-60, 860)
    for x in range(-60, W + 80, 40): p.lineTo(x, 860 + 10 * math.sin(x * 0.008))
    p.lineTo(W + 60, H + 60); p.lineTo(-60, H + 60); p.close()
    cv.drawPath(p, lingrad((0, 860), (0, H), mix((214, 196, 150), (110, 100, 80), deep), mix((170, 150, 110), (80, 70, 60), deep)))
    for k, x in enumerate((120, 760, 1420, 1820)):
        for j in range(3):
            pts = [(x + j * 18 + 14 * math.sin(t * 1.6 + y * 0.02 + j), 870 - y) for y in range(0, 260 - j * 50, 30)]
            pa = P(pts, closed=False)
            cv.drawPath(pa, stroke(OUT, 16)); cv.drawPath(pa, stroke((60, 160, 90) if j % 2 else (90, 180, 80), 10))


def helmet(cv, who, p):
    """Mũ lặn bong bóng quanh đầu (vẽ trong hệ tọa độ nhân vật)."""
    from nhan_vat import DIM
    d = DIM[who]
    top = d["hy"] - d["hr"] - (75 if who == "xu" else 50); bot = d["neck"] + 8
    cx, cy, ry = 0, (top + bot) / 2, (bot - top) / 2; rx = 165 if who == "xu" else 128
    cv.drawPath(oval(cx, cy, rx, ry), fill((200, 240, 255), 45))
    cv.drawPath(oval(cx, cy, rx, ry), stroke((240, 250, 255), 6, 230))
    cv.drawPath(P([(cx - rx * 0.7, cy - ry * 0.2), (cx - rx * 0.5, cy - ry * 0.62), (cx - rx * 0.1, cy - ry * 0.8)], closed=False), stroke((255, 255, 255), 12, 150))
    shape(cv, rrect(-52, bot - 16, 52, bot + 10, 12), (240, 180, 40), 5)
