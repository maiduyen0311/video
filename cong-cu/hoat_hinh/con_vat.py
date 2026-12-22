"""Các con vật hoạt hình (vector) cho Tập 02. Gốc tọa độ: mặt đất dưới thân, con vật quay mặt sang TRÁI.
draw_animal(cv, kind, x, y, s, t, face=-1, **trạng_thái)
"""
import math
import skia
from ve import *


def quad_legs(cv, t, legs, walk, stride, lift, color, w, near, outline=5, hoof=None):
    """legs: [(hip_x, hip_y, length, phase_offset, near?)]"""
    for hx, hy, L, ph, nr in legs:
        if nr != near: continue
        a = (walk + ph) * 2 * math.pi
        fx = hx + math.sin(a) * stride
        fy = -max(0, math.cos(a)) * lift
        knee = (lerp(hx, fx, 0.5) + 6, lerp(hy, fy, 0.5))
        c = color if near else mix(color, (0, 0, 0), 0.22)
        shape(cv, capsule((hx, hy), knee, w, w * 0.85), c, outline)
        shape(cv, capsule(knee, (fx, fy - w * 0.5), w * 0.85, w * 0.7), c, outline)
        cv.drawPath(oval(knee[0], knee[1], w * 0.8, w * 0.8), fill(c))
        if hoof: shape(cv, rrect(fx - w * 0.85, fy - w * 0.9, fx + w * 0.85, fy + 2, 5), hoof if near else mix(hoof, (0, 0, 0), 0.2), outline - 1)


def eye(cv, x, y, r, look=(-1, 0), blink=False, white=True, iris=(40, 26, 20), slit=False, angry=False):
    if blink:
        cv.drawLine(x - r, y, x + r, y, stroke(OUT, max(3, r * 0.35))); return
    if white: shape(cv, oval(x, y, r, r * 1.05), (255, 255, 255), max(3, r * 0.28))
    ir = r * (0.62 if white else 1)
    ix, iy = x + look[0] * r * 0.3, y + look[1] * r * 0.25
    if slit:
        cv.drawPath(oval(ix, iy, ir, ir), fill((230, 200, 40)))
        cv.drawPath(oval(ix, iy, ir * 0.22, ir * 0.85), fill((20, 14, 10)))
    else:
        cv.drawPath(oval(ix, iy, ir, ir), fill(iris))
    cv.drawPath(oval(ix - ir * 0.35, iy - ir * 0.35, ir * 0.3, ir * 0.3), fill((255, 255, 255)))
    if angry:
        cv.drawLine(x - r * 1.2, y - r * 1.25, x + r * 1.1, y - r * 0.6, stroke(OUT, max(4, r * 0.4)))


# ====================================================================== 1. thú nhỏ (chuột)
def chuot(cv, t, peek=1.0, hop=0.0):
    up = (1 - peek) * 70
    cv.save(); cv.clipRect(skia.Rect(-300, -400, 300, 4)); cv.translate(0, up - hop)
    tail = P([(36, -20), (78, -12), (110, -30), (126, -56)], closed=False)
    cv.drawPath(tail, stroke(OUT, 11)); cv.drawPath(tail, stroke((214, 150, 140), 6))
    body = oval(0, -30, 48, 30)
    shape(cv, body, lingrad((0, -60), (0, 0), (168, 124, 92), (128, 92, 66)), 5)
    cv.drawPath(oval(-8, -16, 30, 13), fill((222, 196, 164)))
    wig = math.sin(t * 22) * 2
    shape(cv, oval(-44, -44, 26, 24), (168, 124, 92), 5)
    shape(cv, oval(-66 + wig * 0.3, -38, 18, 12), (176, 132, 100), 5)
    cv.drawPath(oval(-82 + wig * 0.5, -39, 6, 5), fill((240, 120, 140)))
    shape(cv, oval(-30, -66, 13, 15), (168, 124, 92), 4)
    cv.drawPath(oval(-30, -65, 7, 9), fill((240, 160, 170)))
    eye(cv, -52, -50, 7, white=False, blink=(t % 2.8) < 0.1)
    for k in (-1, 0, 1):
        cv.drawLine(-72, -34 + k * 3, -98, -40 + k * 9 + wig, stroke(OUT, 1.8))
    for fx in (-26, 18):
        shape(cv, oval(fx, -4, 10, 6), (214, 160, 150), 3)
    cv.restore()


def hang(cv, front=False):
    """Cái hang (ụ đất) — front=True: vẽ mép trước che con vật."""
    if not front:
        shape(cv, P([(-150, 6), (-110, -38), (-40, -60), (40, -60), (110, -38), (150, 6)], closed=True, tension=0.4), (96, 80, 72), 5)
        cv.drawPath(oval(0, -6, 78, 26), fill((30, 22, 22)))
    else:
        shape(cv, P([(-150, 8), (-84, -8), (0, 6), (84, -8), (150, 8), (150, 30), (-150, 30)], tension=0.3), (110, 92, 82), 5)


# ====================================================================== 2. Titanoboa
def titanoboa(cv, t, rise=0.0, tongue=True):
    base = (78, 92, 52); dark = (44, 54, 30); belly = (200, 196, 140)
    # các khúc thân nhô lên khỏi mặt nước
    for i, (cx, h, w_) in enumerate([(120, 70, 150), (420, 86, 170), (720, 64, 140)]):
        hh = h * (0.5 + 0.5 * rise) + 6 * math.sin(t * 1.8 + i)
        p = skia.Path(); p.moveTo(cx - w_, 30); p.cubicTo(cx - w_ * 0.6, -hh * 1.3, cx + w_ * 0.6, -hh * 1.3, cx + w_, 30)
        cv.drawPath(p, stroke(OUT, 74)); cv.drawPath(p, stroke(base, 62))
        for k in range(5):
            u = (k + 0.5) / 5; bx = cx - w_ + 2 * w_ * u
            by = 30 + (-hh * 1.3 - 30) * 3 * u * (1 - u) * 1.0 + 0
            cv.drawPath(oval(bx, by, 16, 10), fill(dark))
    # cổ + đầu
    hy = lerp(10, -190, eout(rise)); hx = -200 + 20 * math.sin(t * 1.3) * rise
    neck = skia.Path(); neck.moveTo(-40, 34); neck.cubicTo(-90, 20, hx + 40, hy + 160, hx + 40, hy + 20)
    cv.drawPath(neck, stroke(OUT, 74)); cv.drawPath(neck, stroke(base, 62))
    for k in range(4):
        u = (k + 0.6) / 4.6
        bx = (1 - u) ** 3 * -40 + 3 * (1 - u) ** 2 * u * -90 + 3 * (1 - u) * u * u * (hx + 40) + u ** 3 * (hx + 40)
        by = (1 - u) ** 3 * 34 + 3 * (1 - u) ** 2 * u * 20 + 3 * (1 - u) * u * u * (hy + 160) + u ** 3 * (hy + 20)
        cv.drawPath(oval(bx, by, 14, 11), fill(dark))
    cv.save(); cv.translate(hx, hy); cv.rotate(-8 * rise)
    if tongue and rise > 0.85 and (t % 1.6) < 0.45:
        L = 50 * math.sin((t % 1.6) / 0.45 * math.pi)
        tp = skia.Path(); tp.moveTo(-70, 14); tp.lineTo(-70 - L, 14); tp.lineTo(-80 - L, 4); tp.moveTo(-70 - L, 14); tp.lineTo(-80 - L, 24)
        cv.drawPath(tp, stroke((220, 40, 60), 5))
    head = P([(-80, 8), (-60, -26), (0, -40), (60, -26), (72, 10), (40, 34), (-30, 32), (-78, 22)], tension=0.45)
    shape(cv, head, lingrad((0, -40), (0, 34), (98, 112, 64), (70, 84, 46)), 6)
    cv.drawPath(P([(-74, 20), (-20, 30), (50, 28), (40, 34), (-30, 34)], tension=0.4), fill(belly))
    cv.drawLine(-76, 16, 40, 20, stroke(OUT, 4))
    for bx, by in ((-6, -18), (30, -24), (12, 4)): cv.drawPath(oval(bx, by, 11, 7), fill(dark))
    eye(cv, -36, -18, 13 if rise > 0.3 else 9, look=(-1, 0.2), blink=rise < 0.3, slit=True, white=False)
    cv.drawPath(oval(-72, -6, 3, 3), fill(OUT))
    cv.restore()


# ====================================================================== 3. Eohippus
def eohippus(cv, t, walk=0.0, stride=0.0):
    c = (150, 100, 62); cl = (226, 196, 150)
    legs = [(-42, -78, 76, 0.0, False), (36, -78, 76, 0.5, False), (-36, -76, 76, 0.5, True), (42, -76, 76, 0.0, True)]
    quad_legs(cv, t, legs, walk, 18 * stride, 14 * stride, c, 8, False, hoof=(70, 50, 40))
    bob = abs(math.sin(walk * 2 * math.pi)) * 5 * stride
    cv.save(); cv.translate(0, -bob)
    tail = P([(58, -104), (80, -96), (88, -76)], closed=False)
    cv.drawPath(tail, stroke(OUT, 16)); cv.drawPath(tail, stroke((90, 60, 40), 10))
    shape(cv, P([(-60, -110), (-20, -128), (40, -126), (66, -100), (52, -72), (-40, -70), (-66, -88)], tension=0.45), c, 5)
    cv.drawPath(oval(-4, -80, 40, 9), fill(cl))
    for sx, sy in ((-20, -112), (8, -116), (30, -104), (-2, -98), (44, -114)): cv.drawPath(oval(sx, sy, 5, 4), fill((238, 214, 176)))
    # cổ + đầu
    shape(cv, P([(-46, -114), (-62, -150), (-84, -156), (-80, -128), (-60, -92)], tension=0.4), c, 5)
    nod = math.sin(walk * 4 * math.pi) * 3 * stride
    cv.save(); cv.translate(-84, -158 + nod); cv.rotate(18)
    shape(cv, P([(-46, 4), (-38, -10), (-4, -16), (14, -6), (12, 12), (-36, 14)], tension=0.4), c, 5)
    cv.drawPath(oval(-40, 6, 10, 7), fill(cl))
    shape(cv, P([(2, -12), (8, -34), (14, -12)], smooth=False), c, 4)
    eye(cv, -10, -4, 8, look=(-1, 0), blink=(t % 3.1) < 0.1)
    cv.drawPath(oval(-44, 2, 2.5, 2.5), fill(OUT))
    cv.restore()
    shape(cv, P([(-62, -128), (-70, -150), (-60, -146)], smooth=False), (80, 52, 36), 0)
    cv.restore()
    quad_legs(cv, t, legs, walk, 18 * stride, 14 * stride, c, 8, True, hoof=(70, 50, 40))


# ====================================================================== 4. Pakicetus + cá voi
def pakicetus(cv, t, walk=0.0, stride=0.0, wet=0.0):
    c = (140, 120, 100); d = (100, 84, 70)
    legs = [(-50, -60, 60, 0.0, False), (50, -60, 60, 0.5, False), (-44, -58, 60, 0.5, True), (56, -58, 60, 0.0, True)]
    quad_legs(cv, t, legs, walk, 16 * stride, 12 * stride, c, 9, False, hoof=d)
    sw = math.sin(t * 3) * 6
    tail = P([(70, -84), (120, -80), (170, -64 + sw), (210, -50 + sw * 1.5)], closed=False)
    cv.drawPath(tail, stroke(OUT, 22)); cv.drawPath(tail, stroke(c, 12))
    body = P([(-74, -96), (-20, -118), (60, -112), (84, -88), (62, -56), (-50, -54), (-80, -72)], tension=0.45)
    shape(cv, body, lingrad((0, -118), (0, -54), c, d), 5)
    for k in range(4): cv.drawPath(oval(-30 + k * 26, -104, 8, 4), fill(d))
    cv.save(); cv.translate(-78, -96); cv.rotate(6 * math.sin(t * 1.4))
    head = P([(-96, 6), (-90, -6), (-40, -16), (0, -30), (24, -14), (16, 14), (-50, 16), (-94, 14)], tension=0.35)
    shape(cv, head, c, 5)
    cv.drawLine(-92, 10, -30, 8, stroke(OUT, 3.5))
    for k in range(4): cv.drawLine(-80 + k * 14, 9, -77 + k * 14, 15, stroke((255, 255, 255), 3))
    eye(cv, -12, -18, 9, look=(-1, 0), blink=(t % 3.3) < 0.1)
    shape(cv, P([(8, -24), (18, -40), (22, -22)], smooth=False), c, 4)
    cv.drawPath(oval(-92, 4, 3, 3), fill(OUT))
    cv.restore()
    quad_legs(cv, t, legs, walk, 16 * stride, 12 * stride, c, 9, True, hoof=d)


def ca_voi(cv, t, xray=0.0):
    c = (70, 120, 190); b = (200, 225, 240)
    sw = math.sin(t * 2) * 8
    body = P([(-200, -10), (-170, -70), (-40, -90), (120, -60), (220, -30 + sw), (250, -60 + sw), (260, 10 + sw),
              (220, 0 + sw), (120, 30), (-40, 60), (-180, 40)], tension=0.4)
    shape(cv, body, lingrad((0, -90), (0, 60), (90, 140, 210), (50, 96, 170)), 6)
    cv.save(); cv.clipPath(body, doAntiAlias=True)
    cv.drawPath(oval(-80, 50, 150, 40), fill(b))
    for k in range(7): cv.drawLine(-170 + k * 20, 32, -120 + k * 20, 60, stroke((150, 180, 210), 3))
    cv.restore()
    shape(cv, P([(-60, 30), (-40, 70), (-90, 90), (-80, 50)], tension=0.3), (60, 108, 176), 5)
    eye(cv, -140, -20, 10, look=(-1, 0), blink=(t % 3) < 0.1)
    p = skia.Path(); p.moveTo(-198, 6); p.quadTo(-150, 22, -110, 8); cv.drawPath(p, stroke(OUT, 4))
    if xray > 0:
        a = int(255 * xray)
        cv.drawPath(body, fill((10, 30, 60), int(150 * xray)))
        sp = P([(-150, -10), (-60, -30), (60, -20), (200, -20 + sw)], closed=False)
        cv.drawPath(sp, stroke((235, 240, 255), 10, a))
        for k in range(14):
            x = -130 + k * 24
            cv.drawLine(x, -30, x, -2, stroke((235, 240, 255), 5, a))
        # xương hông nhỏ xíu
        cv.drawPath(oval(70, 18, 16, 7), stroke((255, 230, 120), 6, a))
        cv.drawPath(oval(70, 18, 40, 30), stroke((240, 40, 40), 7, a))


# ====================================================================== 5. Paraceratherium + cây
def paracera(cv, t, chew=0.0, walk=0.0):
    c = (150, 128, 110); d = (118, 98, 84)
    legs = [(-150, -560, 470, 0.0, False), (150, -560, 470, 0.5, False), (-120, -540, 470, 0.5, True), (180, -540, 470, 0.0, True)]
    quad_legs(cv, t, legs, walk, 20, 10, c, 60, False, hoof=(80, 70, 60))
    body = P([(-300, -700), (-200, -790), (120, -800), (290, -730), (300, -600), (220, -520), (-200, -520), (-300, -600)], tension=0.45)
    shape(cv, body, lingrad((0, -800), (0, -520), c, d), 7)
    cv.drawPath(P([(260, -720), (310, -660), (296, -600)], closed=False), stroke(OUT, 10))
    for k in range(6): cv.drawPath(P([(-200 + k * 70, -560), (-180 + k * 70, -600), (-170 + k * 70, -560)], closed=False), stroke(d, 5))
    # cổ dài vươn lên ngọn cây
    sway = math.sin(t * 0.9) * 12
    neck = P([(-200, -770), (-280, -940), (-330 + sway, -1080), (-390 + sway, -1100), (-380 + sway, -1020), (-300, -830), (-250, -700)], tension=0.45)
    shape(cv, neck, c, 7)
    cv.save(); cv.translate(-370 + sway, -1100); cv.rotate(28)
    head = P([(-150, 10), (-140, -36), (-60, -60), (20, -52), (40, -10), (10, 34), (-90, 40), (-148, 30)], tension=0.4)
    shape(cv, head, c, 6)
    lip = 6 * math.sin(t * 9) * chew
    shape(cv, P([(-150, 10 + lip), (-170, 24 + lip), (-150, 40), (-120, 38)], tension=0.4), (170, 140, 120), 5)
    eye(cv, -40, -22, 14, look=(-1, -0.4), blink=(t % 3.6) < 0.12)
    shape(cv, P([(0, -50), (20, -90), (34, -44)], tension=0.5), c, 5)
    cv.drawPath(oval(-140, 6, 5, 5), fill(OUT))
    cv.restore()
    quad_legs(cv, t, legs, walk, 20, 10, c, 60, True, hoof=(80, 70, 60))


def cay_dau_bang(cv, x, y, s, t, eaten=0.0, col_=(70, 130, 60)):
    """Cây tán dẹt (rừng thưa khô). eaten: phần ngọn bị ăn mất."""
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    tr = P([(-18, 0), (-12, -300), (-60, -420), (-40, -430), (0, -330), (40, -440), (60, -430), (14, -300), (18, 0)], tension=0.2)
    shape(cv, tr, (110, 78, 54), 6)
    sw = math.sin(t * 1.1) * 4
    for i, (cx, cy, rx, ry) in enumerate([(-80, -450, 120, 46), (70, -460, 130, 50), (-10, -500, 150, 56), (0, -440, 170, 40)]):
        if i == 2 and eaten > 0: ry *= (1 - 0.7 * eaten); cy += 40 * eaten
        shape(cv, oval(cx + sw, cy, rx, ry), mix(col_, (255, 255, 255), 0.08 * i), 6)
    cv.restore()


# ====================================================================== 6. Chim khủng bố
def chim_khung_bo(cv, t, walk=0.0, stride=0.0, open_=0.0):
    c = (110, 96, 84); d = (80, 68, 60); beak = (236, 176, 60)
    # chân dài
    for side, ph in ((0, 0.5), (1, 0.0)):
        a = (walk + ph) * 2 * math.pi
        hip = (10, -330); foot = (10 + math.sin(a) * 90 * stride, -max(0, math.cos(a)) * 40 * stride)
        knee = (lerp(hip[0], foot[0], 0.5) + 40, lerp(hip[1], foot[1], 0.55))
        cc = (200, 160, 70) if side else (170, 136, 60)
        shape(cv, capsule(hip, knee, 13, 10), cc, 5); shape(cv, capsule(knee, foot, 10, 8), cc, 5)
        for k in (-1, 0, 1): cv.drawLine(foot[0], foot[1], foot[0] - 26 + k * 6, foot[1] + 4 + abs(k) * 2, stroke(OUT, 7))
        if side == 0:
            # thân lông xù
            bob = abs(math.sin(walk * 2 * math.pi)) * 10 * stride
            cv.save(); cv.translate(0, -bob)
            body = P([(-80, -380), (-20, -440), (90, -430), (150, -380), (180, -350), (120, -300), (0, -290), (-70, -320)], tension=0.45)
            shape(cv, body, lingrad((0, -440), (0, -290), c, d), 6)
            for k in range(5): cv.drawPath(P([(100 + k * 14, -370), (150 + k * 10, -350), (110 + k * 12, -340)], closed=False), stroke(d, 4))
            shape(cv, P([(10, -410), (90, -400), (110, -360), (40, -370)], tension=0.4), d, 5)
            neck = P([(-50, -400), (-90, -480), (-110, -560), (-70, -580), (-50, -500), (-10, -420)], tension=0.4)
            shape(cv, neck, c, 6)
            cv.save(); cv.translate(-100, -590); cv.rotate(math.sin(t * 6) * 4 * stride)
            hd = P([(-30, -40), (40, -40), (50, 10), (0, 30), (-40, 20)], tension=0.4)
            shape(cv, hd, c, 6)
            op = open_ * 14
            up = P([(-30, -36), (-110, -40), (-150, -20), (-150, 10), (-130, 0), (-100, 0), (-30, 8)], tension=0.3)
            lo = P([(-30, 10 + op * 0.3), (-110, 6 + op), (-130, 14 + op), (-100, 26 + op), (-30, 26)], tension=0.3)
            shape(cv, lo, (214, 150, 50), 5)
            shape(cv, up, lingrad((-150, 0), (-30, 0), (210, 140, 40), beak), 6)
            eye(cv, 10, -14, 13, look=(-1, 0), angry=True, iris=(200, 120, 20))
            cv.restore(); cv.restore()


# ====================================================================== 7. Megalodon
def megalodon(cv, t, open_=0.0):
    top, bel = (78, 98, 120), (226, 232, 236)
    sw = math.sin(t * 2.2)
    cv.save()
    body = P([(-420, -10), (-380, -90), (-200, -140), (100, -130), (330, -70), (460, -40 + sw * 20), (520, -40 + sw * 30),
              (470, 0 + sw * 20), (520, 60 + sw * 30), (460, 40 + sw * 20), (330, 60), (100, 120), (-200, 110), (-360, 60)], tension=0.4)
    shape(cv, body, lingrad((0, -140), (0, 120), (96, 118, 140), (60, 76, 96)), 7)
    cv.save(); cv.clipPath(body, doAntiAlias=True)
    cv.drawPath(P([(-430, 20), (-200, 40), (100, 40), (400, 20), (400, 200), (-430, 200)], tension=0.3), fill(bel))
    cv.restore()
    shape(cv, P([(-40, -130), (40, -250), (80, -128)], tension=0.3), (70, 90, 112), 6)
    shape(cv, P([(-60, 80), (-10, 200), (40, 90)], tension=0.3), (70, 90, 112), 6)
    for k in range(5): cv.drawLine(-210 + k * 22, -40, -218 + k * 22, 40, stroke(OUT, 5))
    # miệng
    op = open_ * 70
    m = P([(-400, 20), (-330, 10 - op * 0.2), (-260, 30), (-330, 60 + op), (-390, 50 + op * 0.4)], tension=0.4)
    shape(cv, m, (90, 20, 30), 6)
    if open_ > 0.1:
        for k in range(6):
            x = -385 + k * 22
            cv.drawPath(P([(x, 12 - op * 0.1), (x + 10, 34), (x + 20, 12 - op * 0.1)], smooth=False), fill((250, 250, 245)))
            cv.drawPath(P([(x, 56 + op * 0.8), (x + 10, 36 + op * 0.6), (x + 20, 56 + op * 0.8)], smooth=False), fill((250, 250, 245)))
    eye(cv, -300, -40, 14, white=False, iris=(14, 14, 18))
    cv.restore()


def ca_nho(cv, x, y, s, t, c=(250, 200, 60)):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    w = math.sin(t * 10) * 6
    shape(cv, P([(-30, 0), (0, -16), (26, -4), (44, -14 + w), (44, 14 + w), (26, 4), (0, 16)], tension=0.4), c, 4)
    cv.drawPath(oval(-16, -3, 3.5, 3.5), fill(OUT))
    cv.restore()


# ====================================================================== 8. Voi ma mút
def ma_mut(cv, t, walk=0.0, stride=0.0, trunk=0.0):
    c = (124, 74, 46); d = (90, 52, 32); fur = (146, 92, 58)
    legs = [(-120, -230, 230, 0.0, False), (120, -230, 230, 0.5, False), (-90, -220, 230, 0.5, True), (150, -220, 230, 0.0, True)]
    quad_legs(cv, t, legs, walk, 26 * stride, 16 * stride, d, 34, False, hoof=(220, 200, 170))
    bob = abs(math.sin(walk * 2 * math.pi)) * 6 * stride
    cv.save(); cv.translate(0, -bob)
    body = P([(-210, -330), (-160, -470), (-40, -500), (120, -440), (230, -380), (240, -260), (180, -200),
              (-150, -200), (-220, -250)], tension=0.45)
    shape(cv, body, lingrad((0, -500), (0, -200), fur, d), 7)
    cv.save(); cv.clipPath(body, doAntiAlias=True)
    for k in range(26):
        x = -220 + k * 18; y0 = -440 + 60 * math.sin(k * 1.7)
        cv.drawPath(P([(x, y0), (x + 6 + 4 * math.sin(t * 2 + k), y0 + 90), (x - 4, y0 + 200)], closed=False), stroke(d, 4))
    cv.restore()
    for k in range(18):   # tua lông rủ
        x = -180 + k * 22
        cv.drawPath(P([(x - 10, -210), (x + 2 + 3 * math.sin(t * 2 + k), -170), (x + 12, -210)], smooth=False), fill(d))
    shape(cv, P([(200, -380), (240, -350), (236, -320)], closed=False), None, 0)
    # đầu + vòi + ngà
    cv.save(); cv.translate(-190, -380)
    hd = P([(-60, -110), (20, -150), (70, -90), (60, 20), (-10, 60), (-80, 30), (-90, -40)], tension=0.45)
    shape(cv, hd, fur, 7)
    shape(cv, oval(40, -40, 26, 32), d, 5)
    sw = math.sin(t * 1.5) * 14 + trunk * 30
    tr = P([(-70, 20), (-100, 110), (-100 + sw * 0.4, 200), (-70 + sw, 250)], closed=False)
    cv.drawPath(tr, stroke(OUT, 50)); cv.drawPath(tr, stroke(fur, 38))
    for k in range(6): cv.drawLine(-108 + k * 2 + sw * k / 12, 90 + k * 28, -78 + k * 2 + sw * k / 12, 92 + k * 28, stroke(d, 4))
    for side, off in ((0, 18), (1, 0)):
        tk = P([(-40 + off, 40), (-120 + off, 90), (-190 + off, 40), (-170 + off, -40)], closed=False)
        cv.drawPath(tk, stroke(OUT, 30 - side * 4)); cv.drawPath(tk, stroke((248, 238, 214) if side else (226, 214, 190), 20 - side * 4))
    eye(cv, -30, -40, 9, white=False, blink=(t % 3.5) < 0.1)
    cv.restore()
    cv.restore()
    quad_legs(cv, t, legs, walk, 26 * stride, 16 * stride, fur, 34, True, hoof=(220, 200, 170))


# ====================================================================== 9. Hổ răng kiếm
def smilodon(cv, t, walk=0.0, stride=0.0, jaw=0.0, crouch=0.0):
    c = (206, 160, 98); d = (166, 120, 70); bl = (240, 220, 180)
    cr = crouch * 30
    legs = [(-90, -150 + cr, 150 - cr, 0.0, False), (80, -150 + cr, 150 - cr, 0.5, False),
            (-70, -146 + cr, 146 - cr, 0.5, True), (100, -146 + cr, 146 - cr, 0.0, True)]
    quad_legs(cv, t, legs, walk, 22 * stride, 16 * stride, c, 22, False, hoof=None)
    sw = math.sin(t * 3) * 10
    tl = P([(130, -230 + cr), (160, -240 + cr + sw), (176, -220 + cr + sw)], closed=False)
    cv.drawPath(tl, stroke(OUT, 26)); cv.drawPath(tl, stroke(c, 16))
    body = P([(-150, -210 + cr), (-60, -260 + cr), (90, -250 + cr), (150, -210 + cr), (130, -140 + cr), (-110, -130 + cr), (-160, -160 + cr)], tension=0.45)
    shape(cv, body, lingrad((0, -260), (0, -130), c, d), 6)
    cv.drawPath(oval(-10, -140 + cr, 100, 14), fill(bl))
    for k in range(7): cv.drawPath(oval(-90 + k * 32, -226 + cr + 8 * math.sin(k), 9, 6), fill(d))
    cv.save(); cv.translate(-170, -230 + cr * 1.4); cv.rotate(-4 * jaw)
    ja = 40 * jaw
    cv.save(); cv.rotate(ja, 10, 10)
    jw = P([(-80, 10), (-30, 30), (20, 22), (30, 6)], tension=0.4)
    shape(cv, jw, c, 5)
    cv.restore()
    hd = P([(-84, -4), (-70, -50), (-10, -70), (40, -50), (50, 10), (10, 20), (-60, 14)], tension=0.45)
    shape(cv, hd, c, 6)
    cv.drawPath(oval(-50, 0, 30, 14), fill(bl))
    for fx in (-60, -40):   # răng kiếm
        cv.drawPath(P([(fx - 7, 8), (fx - 2, 78 + ja * 0.1), (fx + 7, 8)], tension=0.2), fill((252, 250, 240)))
        cv.drawPath(P([(fx - 7, 8), (fx - 2, 78 + ja * 0.1), (fx + 7, 8)], tension=0.2), stroke(OUT, 3.5))
    for s_ in (20, 40):
        shape(cv, P([(s_ - 14, -56), (s_, -86), (s_ + 14, -54)], tension=0.4), c, 5)
    cv.drawPath(oval(-80, -10, 7, 5), fill((70, 40, 40)))
    eye(cv, -24, -32, 11, look=(-1, 0), iris=(200, 160, 30), angry=jaw > 0.3 or crouch > 0.3, white=False)
    cv.restore()
    quad_legs(cv, t, legs, walk, 22 * stride, 16 * stride, c, 22, True, hoof=None)


# ====================================================================== 10. Lười đất khổng lồ
def luoi_dat(cv, t, pull=0.0):
    c = (130, 100, 72); d = (96, 72, 52)
    shape(cv, P([(60, -60), (180, -20), (220, 0), (140, 10), (40, -10)], tension=0.4), d, 6)   # đuôi chống đất
    for x in (-50, 50):
        shape(cv, capsule((x, -170), (x + 6, -20), 40, 34), d, 6)
        shape(cv, oval(x - 14, -14, 46, 18), d, 6)
    body = P([(-120, -200), (-110, -420), (-60, -560), (40, -560), (100, -420), (120, -200), (60, -120), (-70, -120)], tension=0.45)
    shape(cv, body, lingrad((0, -560), (0, -120), c, d), 7)
    cv.save(); cv.clipPath(body, doAntiAlias=True)
    for k in range(16): cv.drawLine(-120 + k * 16, -560, -110 + k * 16 + 4 * math.sin(t + k), -120, stroke(d, 3))
    cv.restore()
    py = -760 + 30 * math.sin(t * 2.2) * pull
    for side in (-1, 1):
        sh = (side * 70, -500); hand = (side * 50 - 20, py + 40)
        shape(cv, capsule(sh, hand, 30, 22), c, 6)
        for k in (-1, 0, 1):
            cv.drawLine(hand[0] + k * 10, hand[1] - 10, hand[0] + k * 12 - 4, hand[1] - 46, stroke((240, 230, 210), 7))
    cv.save(); cv.translate(-14, -600)
    shape(cv, P([(-60, 10), (-40, -50), (20, -60), (50, -20), (40, 30), (-30, 40)], tension=0.45), c, 6)
    cv.drawPath(oval(-50, 10, 22, 16), fill((80, 60, 46)))
    eye(cv, -14, -20, 9, look=(-0.3, -1), blink=(t % 4) < 0.12)
    cv.restore()


def canh_cay(cv, x0, y0, x1, y1, t):
    br = P([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 - 20), (x1, y1)], closed=False)
    cv.drawPath(br, stroke(OUT, 26)); cv.drawPath(br, stroke((110, 80, 56), 16))
    for k in range(6):
        u = k / 5; x = lerp(x0, x1, u); y = lerp(y0, y1, u) - 20
        shape(cv, oval(x + 8 * math.sin(t * 2 + k), y - 24, 34, 22), (80, 150, 70), 4)


# ====================================================================== 11. Glyptodon
def glyptodon(cv, t, walk=0.0, stride=0.0):
    c = (150, 120, 80); d = (108, 84, 56)
    legs = [(-80, -60, 60, 0.0, False), (80, -60, 60, 0.5, False), (-60, -60, 60, 0.5, True), (100, -60, 60, 0.0, True)]
    quad_legs(cv, t, legs, walk, 12 * stride, 8 * stride, d, 20, False, hoof=None)
    tl = P([(140, -90), (210, -70), (260, -40)], closed=False)
    cv.drawPath(tl, stroke(OUT, 46)); cv.drawPath(tl, stroke(c, 34))
    for k in range(4): cv.drawLine(160 + k * 26, -96 + k * 14, 154 + k * 26, -64 + k * 14, stroke(d, 5))
    bob = abs(math.sin(walk * 2 * math.pi)) * 3 * stride
    shell = skia.Path(); shell.moveTo(-170, -50 - bob); shell.cubicTo(-170, -300 - bob, 170, -300 - bob, 170, -50 - bob); shell.close()
    shape(cv, shell, lingrad((0, -260), (0, -50), (176, 146, 100), (120, 94, 62)), 7)
    cv.save(); cv.clipPath(shell, doAntiAlias=True)
    for row in range(8):
        for col_ in range(14):
            x = -180 + col_ * 28 + (row % 2) * 14; y = -260 + row * 28 - bob
            hx = skia.Path()
            for k in range(6):
                a = math.pi / 3 * k + math.pi / 6
                (hx.moveTo if k == 0 else hx.lineTo)(x + 12 * math.cos(a), y + 12 * math.sin(a))
            hx.close(); cv.drawPath(hx, stroke(d, 3))
    cv.restore()
    cv.drawPath(shell, stroke(OUT, 7))
    cv.save(); cv.translate(-180, -80 - bob)
    shape(cv, P([(-50, 10), (-40, -30), (20, -40), (40, 0), (10, 30), (-40, 26)], tension=0.45), c, 6)
    shape(cv, P([(-30, -30), (-10, -50), (26, -40), (20, -24)], tension=0.4), d, 5)
    eye(cv, -14, -8, 8, white=False, blink=(t % 3.2) < 0.1)
    cv.restore()
    quad_legs(cv, t, legs, walk, 12 * stride, 8 * stride, d, 20, True, hoof=None)


# ====================================================================== 12. Con gà (hôm nay)
def con_ga(cv, t, walk=0.0, stride=0.0, peck=0.0):
    w_, c2 = (250, 246, 236), (220, 120, 60)
    for side, ph in ((0, 0.5), (1, 0.0)):
        a = (walk + ph) * 2 * math.pi
        foot = (side * 16 + math.sin(a) * 18 * stride, -max(0, math.cos(a)) * 10 * stride)
        cv.drawLine(side * 14, -60, foot[0], foot[1], stroke((240, 170, 50), 7))
    pk = math.sin(peck * math.pi) if peck else 0
    body = P([(-50, -90), (0, -120), (60, -110), (90, -140), (96, -90), (60, -60), (-30, -56)], tension=0.45)
    shape(cv, body, w_, 5)
    shape(cv, P([(0, -100), (50, -96), (40, -70), (0, -76)], tension=0.4), (236, 226, 210), 4)
    cv.save(); cv.translate(-46, -110 + pk * 60); cv.rotate(pk * -50)
    shape(cv, oval(0, -14, 26, 26), w_, 5)
    shape(cv, P([(-10, -38), (-4, -54), (6, -44), (14, -56), (20, -36)], tension=0.4), (230, 40, 50), 4)
    shape(cv, P([(-24, -14), (-44, -8), (-24, -4)], smooth=False), (250, 180, 40), 4)
    shape(cv, oval(-20, 6, 6, 10), (230, 40, 50), 3)
    eye(cv, -8, -18, 5, white=False)
    cv.restore()


# ====================================================================== biểu tượng so sánh
def icon(cv, kind, x, y, s, t=0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    if kind == "bus":
        shape(cv, rrect(-120, -70, 120, 30, 16), (250, 200, 40), 5)
        for k in range(5): shape(cv, rrect(-100 + k * 42, -54, -70 + k * 42, -20, 5), (170, 220, 250), 3)
        for wx in (-70, 70): shape(cv, oval(wx, 32, 20, 20), (50, 50, 60), 4)
    elif kind == "voi":
        shape(cv, oval(0, -40, 70, 46), (150, 156, 170), 5)
        for lx in (-40, -10, 20, 46): shape(cv, rrect(lx - 12, -20, lx + 12, 30, 6), (140, 146, 160), 4)
        shape(cv, oval(-70, -60, 34, 30), (150, 156, 170), 5)
        tr = P([(-96, -50), (-110, -10), (-100, 20)], closed=False)
        cv.drawPath(tr, stroke(OUT, 18)); cv.drawPath(tr, stroke((150, 156, 170), 10))
        shape(cv, oval(-50, -64, 20, 24), (170, 176, 190), 4)
        cv.drawPath(oval(-78, -66, 4, 4), fill(OUT))
    elif kind == "but_chi":
        shape(cv, P([(-110, -14), (80, -14), (110, 0), (80, 14), (-110, 14)], smooth=False), (250, 200, 40), 5)
        shape(cv, P([(80, -14), (110, 0), (80, 14)], smooth=False), (240, 210, 170), 4)
        cv.drawPath(oval(104, 0, 5, 4), fill(OUT))
        shape(cv, rrect(-130, -14, -106, 14, 4), (240, 130, 150), 4)
    elif kind == "o_to":
        shape(cv, P([(-110, 10), (-100, -30), (-50, -40), (-20, -80), (50, -80), (80, -40), (110, -30), (116, 10)], tension=0.2), (60, 160, 230), 5)
        shape(cv, P([(-14, -72), (44, -72), (66, -42), (-36, -42)], smooth=False), (200, 235, 250), 3)
        for wx in (-60, 70): shape(cv, oval(wx, 12, 22, 22), (50, 50, 60), 4)
    elif kind == "kim_tu_thap":
        shape(cv, P([(-130, 40), (0, -110), (130, 40)], smooth=False), (232, 196, 120), 5)
        shape(cv, P([(0, -110), (130, 40), (40, 40)], smooth=False), (200, 160, 90), 4)
        for k in range(1, 6): cv.drawLine(-130 + k * 22, 40 - k * 25, 130 - k * 22, 40 - k * 25, stroke((180, 140, 80), 3))
    elif kind == "rang":
        shape(cv, P([(-60, 60), (-46, -10), (0, -90), (46, -10), (60, 60), (0, 40)], tension=0.3), (236, 228, 206), 5)
        for k in range(5): cv.drawLine(-50 + k * 25, 52, -48 + k * 25, 36, stroke((150, 130, 110), 3))
    elif kind == "ban_tay":
        shape(cv, rrect(-48, -30, 48, 70, 30), (247, 206, 172), 5)
        for k in range(4): shape(cv, capsule((-36 + k * 24, -20), (-36 + k * 24, -86 + abs(k - 1.5) * 10), 11), (247, 206, 172), 4)
        shape(cv, capsule((44, 20), (80, -20), 12), (247, 206, 172), 4)
    elif kind == "may_ngoai":
        pass
    cv.restore()


DRAW = dict(chuot=chuot, titanoboa=titanoboa, eohippus=eohippus, pakicetus=pakicetus, ca_voi=ca_voi, paracera=paracera,
            chim_khung_bo=chim_khung_bo, megalodon=megalodon, ma_mut=ma_mut, smilodon=smilodon, luoi_dat=luoi_dat,
            glyptodon=glyptodon, con_ga=con_ga)


def draw_animal(cv, kind, x, y, s, t, face=-1, **kw):
    cv.save(); cv.translate(x, y); cv.scale(s * (-face), s)
    DRAW[kind](cv, t, **kw)
    cv.restore()


if __name__ == "__main__":
    from PIL import Image
    W, H = 3000, 1400
    surf = skia.Surface(W, H); cv = surf.getCanvas(); cv.clear(skia.Color(150, 200, 170))
    t = 1.0
    items = [("chuot", 150, 300, 1.4, {}), ("eohippus", 420, 300, 1.3, dict(walk=0.2, stride=1)),
             ("pakicetus", 760, 300, 1.1, dict(walk=0.3, stride=1)), ("titanoboa", 1400, 260, 0.6, dict(rise=1)),
             ("smilodon", 2000, 300, 0.9, dict(jaw=1)), ("glyptodon", 2550, 300, 0.9, dict(walk=0.1, stride=1)),
             ("ma_mut", 300, 1350, 0.75, dict(walk=0.2, stride=1)), ("chim_khung_bo", 760, 1350, 0.75, dict(walk=0.3, stride=1, open_=1)),
             ("luoi_dat", 1100, 1350, 0.75, dict(pull=1)), ("megalodon", 1650, 1150, 0.55, dict(open_=1)),
             ("ca_voi", 2200, 1100, 0.7, dict(xray=1)), ("con_ga", 2550, 1350, 1.2, {}), ("paracera", 2850, 1350, 0.3, {})]
    for k, x, y, s, kw in items:
        draw_animal(cv, k, x, y, s, t, **kw)
    for i, k in enumerate(["bus", "voi", "but_chi", "o_to", "kim_tu_thap", "rang", "ban_tay"]):
        icon(cv, k, 150 + i * 260, 700, 0.8)
    Image.fromarray(to_array(surf)).save("animals.png"); print("ok")
