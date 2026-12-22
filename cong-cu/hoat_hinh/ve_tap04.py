"""Con vật + bối cảnh riêng của TẬP 04 (bầu trời và đại dương thời khủng long).
Con vật quay mặt sang TRÁI. Con bay/bơi: gốc = giữa thân. Con đứng: gốc = mặt đất dưới thân."""
import math
import skia
from ve import *
from con_vat import eye, ca_nho
import canh
from canh import W, H, GY


def _limb(cv, a, b, wa, wb, c, o=5):
    shape(cv, capsule(a, b, wa, wb), c, o)


# ====================================================================== thằn lằn bay (dáng bay chung)
def _ptero_fly(cv, t, flap, c, d, belly, beak, crest, neck=0, big=1.0, fish=False):
    """flap: -1 (cánh cụp xuống) .. 1 (cánh giơ lên)."""
    def wing(f, dx, dy, col_):
        sh = (-20 + dx, -6 + dy)
        el = (10 + dx, -70 * f + dy)
        wr = (-20 + dx, -135 * f + dy)
        tip = (110 + dx, -250 * f * big + dy)
        hip = (50 + dx, 8 + dy)
        mem = P([sh, el, wr, (lerp(wr[0], tip[0], 0.5), lerp(wr[1], tip[1], 0.5) - 6 * f), tip,
                 (lerp(tip[0], hip[0], 0.45) + 26, lerp(tip[1], hip[1], 0.55)), hip], tension=0.25)
        shape(cv, mem, col_, 5)
        cv.drawLine(sh[0], sh[1], wr[0], wr[1], stroke(mix(col_, OUT, 0.5), 4))
        cv.drawLine(wr[0], wr[1], tip[0], tip[1], stroke(mix(col_, OUT, 0.5), 3))
    wing(flap * 0.85, 14, -8, mix(c, (0, 0, 0), 0.25))
    # chân sau thả ra sau
    for k in (0, 1): cv.drawLine(50, 6 + k * 4, 90, 18 + k * 6, stroke(OUT, 6))
    shape(cv, oval(10, 0, 62, 22), lingrad((0, -22), (0, 22), c, belly), 5)
    # cổ + đầu
    hx, hy = -70 - neck, -14 - neck * 0.15
    if neck: _limb(cv, (-40, -6), (hx + 10, hy), 16, 12, c, 5)
    shape(cv, P([(hx - 120 * beak, hy + 10), (hx - 30, hy - 10), (hx + 20, hy - 18), (hx + 20 + crest * 70, hy - 16 - crest * 40),
                 (hx + 26, hy - 4), (hx + 10, hy + 10), (hx - 30, hy + 12)], tension=0.25), c, 5)
    cv.drawLine(hx - 120 * beak + 6, hy + 10, hx - 6, hy + 6, stroke(OUT, 3))
    eye(cv, hx + 2, hy - 6, 7, look=(-1, 0.2))
    if fish: ca_nho(cv, hx - 120 * beak + 10, hy + 18, 0.9, t, (200, 220, 240))
    wing(flap, 0, 0, c)


def pteranodon(cv, t, flap=None, fish=False):
    f = 0.55 + 0.45 * math.sin(t * 6) if flap is None else flap
    _ptero_fly(cv, t, f, (200, 170, 140), (150, 120, 96), (240, 225, 200), 1.0, 1.0, fish=fish)


def quetzal_fly(cv, t, flap=None):
    f = 0.55 + 0.45 * math.sin(t * 4) if flap is None else flap
    _ptero_fly(cv, t, f, (220, 200, 170), (170, 150, 120), (246, 236, 216), 1.4, 0.4, neck=70, big=1.25)


def quetzal(cv, t, walk=0.0, stride=0.0, peck=0.0, crouch=0.0):
    """Quetzalcoatlus đứng bốn chân (cánh gập), cao ~720 đơn vị."""
    c, d, wcol = (220, 200, 170), (170, 150, 120), (196, 120, 90)
    cr = crouch * 90
    def legs(near):
        for hx, ph, L, front in ((70, 0.0, 300, False), (-70, 0.5, 360, True)):
            a = (walk + ph + (0.5 if near else 0)) * 2 * math.pi
            fx = hx - 30 * front + math.sin(a) * 60 * stride
            fy = -max(0, math.cos(a)) * 30 * stride
            col_ = c if near else d
            if front:
                sh = (-60, -360 + cr); el = (-10, -230 + cr * 0.6); wr = (fx, fy - 70)
                _limb(cv, sh, el, 18, 15, col_, 5); _limb(cv, el, wr, 15, 12, col_, 5)
                _limb(cv, wr, (fx - 10, fy), 9, 7, col_, 4)
                # ngón cánh gập dọc theo tay
                cv.save()
                fold = P([wr, (el[0] + 40, el[1] - 20), (sh[0] + 90, sh[1] - 40)], closed=False)
                cv.drawPath(fold, stroke(OUT, 22)); cv.drawPath(fold, stroke(wcol if near else mix(wcol, (0, 0, 0), 0.2), 14))
                cv.restore()
            else:
                hip = (60, -310 + cr); kn = (lerp(hip[0], fx, 0.5) + 30, -150 + cr * 0.5)
                _limb(cv, hip, kn, 20, 14, col_, 5); _limb(cv, kn, (fx, fy - 8), 14, 9, col_, 5)
                shape(cv, P([(fx - 30, fy + 2), (fx, fy - 10), (fx + 14, fy + 2)], tension=0.3), col_, 4)
    legs(False)
    body = P([(-130, -380 + cr), (-30, -450 + cr), (100, -410 + cr), (150, -320 + cr), (60, -262 + cr), (-90, -296 + cr)], tension=0.45)
    shape(cv, body, lingrad((0, -450), (0, -262), c, d), 6)
    fold = P([(-110, -380 + cr), (40, -420 + cr), (120, -330 + cr), (0, -300 + cr)], tension=0.35)   # cánh gập bên hông
    shape(cv, fold, mix(wcol, (0, 0, 0), 0.1), 5)
    for k in range(3): cv.drawLine(-60 + k * 50, -390 + cr, -20 + k * 50, -310 + cr, stroke(mix(wcol, OUT, 0.5), 3))
    # cổ + đầu (peck: cúi xuống mổ)
    base = (-60, -380 + cr)
    head = (lerp(-130, -300, peck), lerp(-700, -330, peck) + cr * 0.5)
    mid = (lerp(-60, -140, peck) - 30, lerp(-560, -380, peck) + cr * 0.5)
    nk = P([base, mid, head], closed=False)
    cv.drawPath(nk, stroke(OUT, 40)); cv.drawPath(nk, stroke(c, 30))
    ang = lerp(-0.35, -1.25, peck)       # hướng mỏ (rad, so với chiều trái)
    cv.save(); cv.translate(*head); cv.rotate(math.degrees(ang) * -1 + 0)
    bk = P([(-230, 30), (-120, 0), (-20, -30), (30, -40), (60, -60), (44, -16), (20, 20), (-100, 30)], tension=0.25)
    shape(cv, bk, (230, 214, 190), 5)
    cv.drawPath(P([(30, -40), (60, -60), (44, -16)], tension=0.3), fill((220, 110, 80)))
    cv.drawLine(-224, 30, -10, 10, stroke(OUT, 3))
    eye(cv, 6, -14, 10, look=(-1, 0.2), blink=(t % 3.1) < 0.1)
    cv.restore()
    legs(True)


# ====================================================================== Archaeopteryx
def archaeopteryx(cv, t, flap=0.0, hop=0.0):
    """Gốc = chỗ chân đậu. flap 0..1 (vỗ cánh)."""
    c, d, f_ = (70, 60, 56), (46, 40, 38), (120, 96, 70)
    cv.save(); cv.translate(0, -hop * 40)
    # đuôi xương dài có lông hai bên
    for k in range(8):
        x = 30 + k * 16; y = -40 + k * 4
        for sd in (-1, 1): shape(cv, oval(x + 6, y + sd * 9, 14, 6), d, 3)
    cv.drawLine(30, -40, 150, -8, stroke(OUT, 7)); cv.drawLine(30, -40, 150, -8, stroke(f_, 3))
    for k in (0, 1):  # chân
        x = -6 + k * 14
        cv.drawLine(x, -30, x - 4, 0, stroke(OUT, 5))
        cv.drawLine(x - 4, 0, x - 16, 2, stroke(OUT, 4)); cv.drawLine(x - 4, 0, x + 6, 2, stroke(OUT, 4))
    shape(cv, oval(0, -50, 46, 30), lingrad((0, -80), (0, -20), c, f_), 5)
    # đầu có mõm răng
    shape(cv, oval(-44, -84, 22, 18), c, 5)
    sn = P([(-60, -90), (-100, -80), (-102, -74), (-60, -72)], tension=0.2)
    shape(cv, sn, (90, 80, 70), 4)
    for k in range(4): cv.drawPath(P([(-96 + k * 9, -75), (-93 + k * 9, -69), (-90 + k * 9, -75)], smooth=False), fill((250, 250, 240)))
    eye(cv, -46, -88, 7, look=(-1, 0), blink=(t % 2.7) < 0.1)
    # cánh (giơ lên khi vỗ), có móng vuốt
    a = flap * (0.5 + 0.5 * math.sin(t * 22))
    cv.save(); cv.translate(-10, -60); cv.rotate(-70 * a)
    wing = P([(0, 0), (-30, -10), (-40, 10), (10, 60), (70, 50), (60, 20)], tension=0.35)
    shape(cv, wing, d, 4)
    for k in range(5): cv.drawLine(-20 + k * 16, 10, 0 + k * 14, 54, stroke(f_, 3))
    for k in range(3): cv.drawPath(P([(-36 + k * 6, -6), (-48 + k * 6, -14), (-40 + k * 6, -2)], tension=0.2), stroke(OUT, 3))
    cv.restore()
    cv.restore()


# ====================================================================== Spinosaurus
def spinosaurus(cv, t, open_=0.0, swim=1.0):
    """Gốc = đáy thân (dưới bụng). Dài ~1250."""
    c, d, sc = (120, 120, 90), (84, 86, 64), (200, 110, 70)
    sw = math.sin(t * 2.0) * swim
    tail = P([(200, -300), (420, -290 + sw * 20), (640, -280 + sw * 40), (760, -270 + sw * 55)], closed=False)
    cv.drawPath(tail, stroke(OUT, 70)); cv.drawPath(tail, stroke(c, 60))
    fin = P([(260, -320), (450, -390 + sw * 20), (700, -330 + sw * 50), (760, -260 + sw * 55), (700, -220 + sw * 50), (450, -230 + sw * 20), (260, -270)], tension=0.35)
    shape(cv, fin, d, 5)
    for k in range(8): cv.drawLine(300 + k * 55, -310 + sw * k * 6, 300 + k * 55, -250 + sw * k * 6, stroke(mix(d, OUT, 0.4), 3))
    # cánh buồm
    sail = skia.Path(); sail.moveTo(-200, -350)
    for k in range(15):
        x = -200 + k * 28; h = 300 * math.sin(math.pi * (k + 0.5) / 15) ** 0.8
        sail.lineTo(x, -350 - h)
    sail.lineTo(220, -330); sail.close()
    shape(cv, sail, lingrad((0, -660), (0, -340), (230, 130, 80), sc), 6)
    for k in range(15):
        x = -200 + k * 28; h = 300 * math.sin(math.pi * (k + 0.5) / 15) ** 0.8
        cv.drawLine(x, -350, x, -352 - h, stroke((140, 64, 40), 3))
    for sd in (0,):  # chân sau ngắn
        _limb(cv, (120, -230), (140, -110), 34, 24, d); _limb(cv, (140, -110), (110, -20), 24, 18, d)
    body = P([(-260, -330), (-120, -380), (160, -370), (260, -300), (200, -200), (-100, -190), (-260, -250)], tension=0.45)
    shape(cv, body, lingrad((0, -380), (0, -190), c, d), 6)
    for k in range(10): cv.drawPath(oval(-180 + k * 40, -330 + (k % 2) * 14, 8, 5), fill(d))
    _limb(cv, (-200, -260), (-260, -200), 16, 12, c, 4)
    # cổ + đầu mõm dài
    nk = P([(-240, -320), (-320, -370), (-400, -380)], closed=False)
    cv.drawPath(nk, stroke(OUT, 84)); cv.drawPath(nk, stroke(c, 72))
    ja = open_ * 14
    cv.save(); cv.rotate(-ja * 0.3, -420, -370)
    up = P([(-700, -370), (-600, -386), (-470, -410), (-400, -420), (-380, -370), (-470, -362), (-690, -358)], tension=0.3)
    cv.restore()
    cv.save(); cv.rotate(ja, -420, -360)
    lo = P([(-680, -352), (-470, -352), (-400, -360), (-410, -330), (-480, -330), (-670, -342)], tension=0.3)
    shape(cv, lo, mix(c, (255, 255, 255), 0.15), 5)
    for k in range(10): cv.drawPath(P([(-670 + k * 24, -352), (-664 + k * 24, -366), (-658 + k * 24, -352)], smooth=False), fill((250, 248, 236)))
    cv.restore()
    cv.save(); cv.rotate(-ja * 0.3, -420, -370)
    shape(cv, up, c, 6)
    for k in range(10): cv.drawPath(P([(-680 + k * 24, -362), (-674 + k * 24, -348), (-668 + k * 24, -362)], smooth=False), fill((250, 248, 236)))
    cv.drawPath(oval(-560, -392, 9, 5), fill(OUT))
    shape(cv, P([(-480, -410), (-450, -440), (-420, -410)], tension=0.3), sc, 4)
    eye(cv, -430, -396, 12, look=(-1, 0), blink=(t % 3.5) < 0.1, slit=True)
    cv.restore()


# ====================================================================== Thằn lằn cá
def ophthalmo(cv, t, speed=1.0):
    """Gốc = giữa thân, dài ~520."""
    c, bel = (90, 130, 170), (220, 232, 240)
    sw = math.sin(t * 5 * speed)
    tail = P([(180, 0), (250, -10 * sw), (310, -90 + sw * 20), (290, -10 * sw), (320, 80 + sw * 20), (250, 10 - 10 * sw)], tension=0.3)
    shape(cv, tail, mix(c, (0, 0, 0), 0.2), 5)
    shape(cv, P([(-20, 50), (10, 110 + 10 * sw), (50, 50)], tension=0.3), mix(c, (0, 0, 0), 0.25), 4)
    body = P([(-260, 6), (-170, -12), (-100, -56), (60, -54), (200, -10), (240, 0), (200, 12), (60, 52), (-100, 52), (-170, 22)], tension=0.4)
    shape(cv, body, lingrad((0, -56), (0, 52), c, bel), 6)
    shape(cv, P([(10, -52), (40, -110), (90, -48)], tension=0.3), c, 5)
    cv.drawLine(-256, 8, -180, 12, stroke(OUT, 3))
    # mắt khổng lồ có vòng xương
    shape(cv, oval(-140, -8, 30, 28), (230, 220, 190), 5)
    for k in range(10):
        a = k * math.pi / 5
        cv.drawLine(-140 + 22 * math.cos(a), -8 + 20 * math.sin(a), -140 + 29 * math.cos(a), -8 + 27 * math.sin(a), stroke((170, 150, 120), 3))
    cv.drawPath(oval(-142, -8, 17, 17), fill((30, 30, 40)))
    cv.drawPath(oval(-148, -14, 6, 6), fill((255, 255, 255)))
    fl = P([(-80, 30), (-40, 100 - 14 * sw), (0, 104 - 14 * sw), (-30, 34)], tension=0.35)
    shape(cv, fl, mix(c, (0, 0, 0), 0.1), 4)


# ====================================================================== Elasmosaurus
def elasmo(cv, t):
    """Gốc = giữa thân. Cổ dài vươn sang trái."""
    c, d, bel = (90, 140, 130), (60, 100, 94), (210, 226, 210)
    def flip(x, y, ph, near):
        a = math.sin(t * 2.4 + ph) * 26
        cv.save(); cv.translate(x, y); cv.rotate(a + 20)
        shape(cv, P([(0, 0), (40, 30), (110, 60), (60, 10)], tension=0.4), c if near else d, 4)
        cv.restore()
    flip(-60, 20, 0, False); flip(150, 20, 1.6, False)
    tail = P([(180, -10), (300, 0 + 10 * math.sin(t * 2)), (360, 10 + 16 * math.sin(t * 2))], closed=False)
    cv.drawPath(tail, stroke(OUT, 34)); cv.drawPath(tail, stroke(c, 24))
    shape(cv, oval(60, 0, 170, 70), lingrad((0, -70), (0, 70), c, bel), 6)
    # cổ dài: đường cong uốn lượn
    pts = []
    for k in range(13):
        u = k / 12
        x = -90 - u * 620; y = -20 - 140 * math.sin(u * 2.2) + 50 * math.sin(t * 1.5 + u * 4) * u
        pts.append((x, y))
    nk = P(pts, closed=False)
    cv.drawPath(nk, stroke(OUT, 54)); cv.drawPath(nk, stroke(c, 44))
    for k in range(2, 12):
        x, y = pts[k]; cv.drawPath(oval(x, y - 8, 5, 3), fill(d))
    hx, hy = pts[-1]
    shape(cv, P([(hx - 70, hy + 6), (hx - 20, hy - 22), (hx + 20, hy - 14), (hx + 16, hy + 14), (hx - 40, hy + 14)], tension=0.35), c, 5)
    cv.drawLine(hx - 66, hy + 8, hx - 10, hy + 6, stroke(OUT, 3))
    for k in range(4): cv.drawPath(P([(hx - 62 + k * 12, hy + 7), (hx - 58 + k * 12, hy + 16), (hx - 54 + k * 12, hy + 7)], smooth=False), fill((250, 250, 240)))
    eye(cv, hx - 10, hy - 8, 8, look=(-1, 0), blink=(t % 3.3) < 0.1)
    flip(-40, 40, 0.8, True); flip(170, 40, 2.4, True)


# ====================================================================== Archelon
def archelon(cv, t):
    c, sh, bel = (110, 140, 120), (90, 110, 90), (220, 210, 170)
    fa = math.sin(t * 1.6)
    cv.save(); cv.translate(60, 10); cv.rotate(-20 + fa * 30)        # vây trước xa
    shape(cv, P([(0, 0), (-60, 60), (-230, 150), (-100, 30)], tension=0.35), mix(c, (0, 0, 0), 0.2), 5); cv.restore()
    shape(cv, P([(170, 30), (260, 70 + fa * 10), (230, 30)], tension=0.3), mix(c, (0, 0, 0), 0.2), 4)
    shell = P([(-200, 20), (-150, -90), (0, -130), (160, -90), (230, 10), (120, 50), (-100, 50)], tension=0.4)
    shape(cv, shell, lingrad((0, -130), (0, 50), mix(sh, (255, 255, 255), 0.1), sh), 7)
    cv.save(); cv.clipPath(shell, doAntiAlias=True)
    for k in range(5):
        p = skia.Path(); p.moveTo(-200, -100 + k * 34); p.quadTo(0, -160 + k * 34, 240, -100 + k * 34)
        cv.drawPath(p, stroke((60, 76, 60), 4))
    for k in range(6): cv.drawLine(-150 + k * 60, -140, -170 + k * 66, 60, stroke((70, 86, 66), 3))
    cv.restore()
    cv.drawPath(P([(-190, 30), (0, 54), (200, 30)], closed=False), stroke(OUT, 5))
    shape(cv, P([(-200, 30), (-100, 64), (120, 60), (200, 26)], tension=0.4), bel, 5)
    # đầu mỏ quặp
    hd = P([(-330, 0), (-310, -40), (-250, -50), (-190, -20), (-200, 30), (-270, 34), (-320, 26)], tension=0.35)
    shape(cv, hd, c, 6)
    shape(cv, P([(-332, -4), (-350, 14), (-322, 24)], tension=0.3), (200, 190, 150), 4)
    cv.drawLine(-326, 14, -260, 14, stroke(OUT, 3))
    eye(cv, -276, -22, 10, look=(-1, 0), blink=(t % 4.1) < 0.12)
    cv.save(); cv.translate(-80, 30); cv.rotate(10 - fa * 30)
    shape(cv, P([(0, 0), (-50, 50), (-250, 140), (-80, 20)], tension=0.35), c, 5)
    cv.restore()


# ====================================================================== Cúc đá
def cuc_da(cv, t, ph=0.0):
    c, d = (220, 190, 140), (170, 130, 90)
    for k in range(6):   # xúc tu
        a = math.sin(t * 3 + k + ph) * 10
        pts = [(-50, 10 + k * 4), (-80, 18 + k * 7 + a * 0.4), (-104, 26 + k * 9 + a)]
        pa = P(pts, closed=False); cv.drawPath(pa, stroke(OUT, 10)); cv.drawPath(pa, stroke((230, 150, 140), 6))
    cv.drawPath(oval(0, 0, 66, 66), fill(c)); cv.drawPath(oval(0, 0, 66, 66), stroke(OUT, 5))
    sp = skia.Path()
    for k in range(200):
        u = k / 199; a = u * 3 * 2 * math.pi; r = 66 * (1 - u * 0.85)
        x, y = r * math.cos(a), r * math.sin(a)
        (sp.moveTo if k == 0 else sp.lineTo)(x, y)
    cv.drawPath(sp, stroke(OUT, 3.5))
    for k in range(28):   # gân
        a = k * 2 * math.pi / 28; r0, r1 = 40, 64
        cv.drawLine(r0 * math.cos(a), r0 * math.sin(a), r1 * math.cos(a), r1 * math.sin(a), stroke(d, 2.5))
    shape(cv, oval(-48, 2, 18, 22), (240, 214, 170), 3)
    eye(cv, -52, -2, 7, look=(-1, 0), white=False, iris=(30, 30, 30))


# ====================================================================== Mosasaurus
def mosasaurus(cv, t, open_=0.0):
    """Gốc = giữa thân, dài ~1300."""
    c, d, bel = (70, 96, 110), (46, 64, 76), (210, 220, 214)
    sw = math.sin(t * 1.8)
    def flip(x, y, ph, near):
        a = math.sin(t * 1.8 + ph) * 18
        cv.save(); cv.translate(x, y); cv.rotate(30 + a)
        shape(cv, P([(0, 0), (30, 40), (120, 80), (60, 10)], tension=0.4), c if near else d, 5); cv.restore()
    flip(-180, 40, 0, False); flip(260, 40, 1, False)
    tail = P([(300, -10), (520, 0 + sw * 20), (700, 10 + sw * 40)], closed=False)
    cv.drawPath(tail, stroke(OUT, 74)); cv.drawPath(tail, stroke(c, 62))
    fl = P([(690, 0 + sw * 40), (760, -40 + sw * 45), (740, 20 + sw * 40), (800, 150 + sw * 50), (660, 40 + sw * 40)], tension=0.3)
    shape(cv, fl, d, 5)
    body = P([(-330, -20), (-200, -90), (100, -96), (330, -40), (340, 20), (100, 80), (-200, 80), (-330, 40)], tension=0.4)
    shape(cv, body, lingrad((0, -96), (0, 80), c, bel), 7)
    for k in range(14): cv.drawPath(oval(-260 + k * 40, -60 + (k % 2) * 10, 9, 5), fill(d))
    # đầu + hàm
    op = open_
    cv.save(); cv.rotate(op * 18, -400, 10)
    lo = P([(-680, 20), (-500, 30), (-360, 20), (-370, 60), (-520, 60), (-670, 40)], tension=0.3)
    shape(cv, lo, mix(c, (255, 255, 255), 0.25), 6)
    for k in range(11): cv.drawPath(P([(-660 + k * 26, 24), (-652 + k * 26, 4), (-644 + k * 26, 24)], smooth=False), fill((252, 250, 240)))
    cv.restore()
    if op > 0.15:   # răng vòm miệng
        cv.drawPath(P([(-620, 10), (-420, 14), (-420, 30), (-620, 28)], tension=0.3), fill((120, 30, 40)))
        for k in range(6): cv.drawPath(P([(-560 + k * 24, 10), (-554 + k * 24, 26), (-548 + k * 24, 10)], smooth=False), fill((252, 250, 240)))
    cv.save(); cv.rotate(-op * 6, -400, 0)
    up = P([(-700, 10), (-600, -24), (-450, -60), (-330, -50), (-330, 10), (-460, 14), (-690, 22)], tension=0.3)
    shape(cv, up, c, 7)
    for k in range(12): cv.drawPath(P([(-684 + k * 26, 14), (-676 + k * 26, 34), (-668 + k * 26, 14)], smooth=False), fill((252, 250, 240)))
    cv.drawPath(oval(-640, -8, 8, 5), fill(OUT))
    eye(cv, -440, -30, 13, look=(-1, 0), slit=True, angry=True)
    cv.restore()
    flip(-160, 60, 0.6, True); flip(280, 60, 1.6, True)


DRAW4 = dict(pteranodon=pteranodon, quetzal=quetzal, quetzal_fly=quetzal_fly, archaeopteryx=archaeopteryx,
             spinosaurus=spinosaurus, ophthalmo=ophthalmo, elasmo=elasmo, archelon=archelon, cuc_da=cuc_da, mosasaurus=mosasaurus)


def draw4(cv, kind, x, y, s, t, face=-1, rot=0, **kw):
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s * (-face), s)
    DRAW4[kind](cv, t, **kw)
    cv.restore()


# ====================================================================== cảnh vật
def sea_far(cv, y, t, c=(50, 130, 180)):
    """Biển xa tới chân trời."""
    cv.drawRect(skia.Rect(-200, y, W + 200, H + 200), lingrad((0, y), (0, H), mix(c, (255, 255, 255), 0.25), mix(c, (0, 0, 0), 0.2)))
    for k in range(26):
        u = (k * 0.137) % 1; yy = y + 12 + (k * 53) % (H - y)
        xx = (k * 211 + t * (12 + 20 * u)) % (W + 200) - 100; w_ = 30 + 50 * (yy - y) / (H - y)
        cv.drawLine(xx, yy, xx + w_, yy, stroke((230, 250, 255), 3, 140))


def cliff(cv, x1, y, t):
    """Vách đá ven biển: mặt đất cỏ từ trái tới x1 rồi dốc đứng xuống biển."""
    p = skia.Path(); p.moveTo(-60, y)
    for x in range(-60, int(x1) - 40, 40): p.lineTo(x, y + 6 * math.sin(x * 0.01))
    p.cubicTo(x1, y, x1 + 10, y + 40, x1 + 30, y + 120); p.lineTo(x1 + 60, H + 60); p.lineTo(-60, H + 60); p.close()
    cv.drawPath(p, lingrad((0, y), (0, H), (170, 150, 120), (120, 100, 80)))
    cv.save(); cv.clipPath(p, doAntiAlias=True)
    cv.drawRect(skia.Rect(-60, y - 10, x1 + 60, y + 34), fill((110, 160, 80)))
    for k in range(6): cv.drawLine(-60, y + 90 + k * 34, x1 + 80, y + 100 + k * 34, stroke((140, 120, 96), 4))
    cv.restore()
    cv.drawPath(p, stroke(OUT, 5))


def splash(cv, x, y, u):
    if not 0 < u < 1: return
    for k in range(9):
        a = math.pi * (0.1 + 0.8 * k / 8); r = 30 + 140 * u
        cv.drawPath(oval(x - math.cos(a) * r, y - math.sin(a) * r * 1.2 + 60 * u * u, 14 * (1 - u) + 4, 14 * (1 - u) + 4), fill((230, 250, 255), int(230 * (1 - u))))
    cv.drawPath(oval(x, y, 60 + 120 * u, 14 + 20 * u), stroke((240, 255, 255), 5, int(220 * (1 - u))))


def branchy_tree(cv, x, y, s, t, c=(60, 110, 70)):
    """Cây thấp kiểu tuế/bách cổ có cành ngang cho chim đậu. Cành chính ở (x-250*s, y-420*s)."""
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    sw = math.sin(t * 1.1) * 3
    tr = P([(-30, 0), (-18, -300), (-10, -520), (12, -520), (22, -300), (34, 0)], tension=0.3)
    shape(cv, tr, lingrad((-30, 0), (30, 0), (130, 96, 70), (100, 72, 52)), 6)
    br = P([(0, -400), (-140, -414), (-260, -420 + sw)], closed=False)
    cv.drawPath(br, stroke(OUT, 28)); cv.drawPath(br, stroke((120, 88, 64), 18))
    br2 = P([(0, -470), (140, -520), (230, -540 + sw)], closed=False)
    cv.drawPath(br2, stroke(OUT, 24)); cv.drawPath(br2, stroke((120, 88, 64), 15))
    for cx, cy, r in ((-250, -450, 60), (-150, -450, 55), (0, -580, 110), (-80, -540, 80), (90, -560, 80), (220, -570, 66)):
        shape(cv, oval(cx, cy + sw, r * 1.2, r * 0.7), mix(c, (255, 255, 255), 0.08), 5)
    cv.restore()


def big_rock(cv, x, y, s, c=(90, 96, 100)):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    r = P([(-240, 0), (-220, -160), (-120, -260), (40, -280), (180, -200), (240, -60), (250, 0)], tension=0.35)
    shape(cv, r, lingrad((0, -280), (0, 0), mix(c, (255, 255, 255), 0.15), mix(c, (0, 0, 0), 0.3)), 7)
    for k in range(5): cv.drawPath(oval(-140 + k * 70, -60 - (k % 3) * 50, 20, 12), fill((80, 150, 100), 160))
    cv.restore()
