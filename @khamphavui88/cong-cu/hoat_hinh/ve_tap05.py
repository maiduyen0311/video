"""Con vật + bối cảnh TẬP 05 (Hell Creek, ngày cuối cùng của khủng long).
Con vật quay mặt sang TRÁI, gốc = mặt đất dưới thân (y = 0, hướng lên là âm).
Đơn vị: nhân vật Đô cao ~330 đơn vị khi s = 1 (vẽ ở s≈0.85 -> ~280 px)."""
import math
import skia
from ve import *
from con_vat import eye, quad_legs
import canh
from canh import W, H, GY

TAU = 2 * math.pi


def _limb(cv, a, b, wa, wb, c, o=5):
    shape(cv, capsule(a, b, wa, wb), c, o)


def _bileg(cv, hip, walk, ph, stride, L, w, c, lift=0.35):
    """Chân sau khủng long hai chân. L: (bỏ qua, giữ tương thích) — độ dài theo chiều cao hông.
    Đùi to (đùi gà), gối hướng về trước (trái), cổ chân ra sau, bàn chân ba ngón."""
    Hh = -hip[1]
    a = (walk + ph) * TAU
    fx = hip[0] + math.sin(a) * Hh * 0.38 * stride
    fy = -max(0.0, math.cos(a)) * Hh * 0.2 * stride
    ankle = (fx + Hh * 0.13, fy - Hh * 0.27)
    k1, _ = ik(hip, ankle, Hh * 0.5, Hh * 0.46, bend=1)
    k2, _ = ik(hip, ankle, Hh * 0.5, Hh * 0.46, bend=-1)
    knee = k1 if k1[0] < k2[0] else k2
    _limb(cv, ankle, (fx, fy - w * 0.25), w * 0.48, w * 0.4, c)
    _limb(cv, knee, ankle, w * 0.72, w * 0.5, c)
    shape(cv, capsule(hip, knee, w * 1.55, w * 0.78), c, 5)
    for k in (-1, 0, 1):              # ba ngón
        cv.drawLine(fx, fy - 2, fx - w * 1.0 + k * w * 0.18, fy + 2 + abs(k) * 2, stroke(OUT, max(4, w * 0.36)))
        cv.drawLine(fx, fy - 2, fx - w * 1.0 + k * w * 0.18, fy + 2 + abs(k) * 2, stroke(c, max(2, w * 0.2)))


def _feathers(cv, path_pts, c, n=14, amp=14, seed=0):
    """Viền lông tua tủa dọc một đường."""
    for i in range(len(path_pts) - 1):
        (x0, y0), (x1, y1) = path_pts[i], path_pts[i + 1]
        for k in range(n):
            u = k / n; x = lerp(x0, x1, u); y = lerp(y0, y1, u)
            dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1
            nx, ny = dy / L, -dx / L
            a = amp * (0.7 + 0.3 * math.sin(k * 2.3 + seed))
            cv.drawPath(P([(x - dx / L * 6, y - dy / L * 6), (x + nx * a, y + ny * a), (x + dx / L * 6, y + dy / L * 6)], tension=0.2), fill(c))


# ====================================================================== Anzu (kẻ trộm có lông)
def anzu(cv, t, walk=0.0, stride=0.0, crystal=False, brood=0.0, tilt=0.0, peck=0.0, clip=False, fluff=0.0):
    """Cao ~420. brood 0..1: nằm ấp trên tổ, cánh xòe. tilt: nghiêng đầu (độ)."""
    c, d, belly, stripe = (206, 128, 72), (160, 92, 52), (240, 206, 160), (110, 62, 36)
    crest, beak = (225, 70, 60), (244, 224, 160)
    run = stride > 0.6
    bob = abs(math.sin(walk * TAU)) * 14 * stride
    low = brood * 190
    lean = 14 * stride if run else 0
    cv.save()
    cv.translate(0, -bob + low)
    cv.rotate(-lean * (1 - brood))
    if brood < 0.5:
        _bileg(cv, (40, -230), walk, 0.5, stride, 260, 20, d)
    # đuôi có quạt lông
    sw = math.sin(t * 3 + walk * 2) * 8
    tail = [(90, -250), (190, -270 + sw), (280, -262 + sw * 1.6)]
    _feathers(cv, tail, stripe, n=9, amp=26, seed=1)
    tp = P(tail, closed=False); cv.drawPath(tp, stroke(OUT, 34)); cv.drawPath(tp, stroke(c, 24))
    for k in range(4): shape(cv, P([(260 + k * 4, -262 + sw * 1.6), (330 + k * 10, -300 + k * 22 + sw), (300 + k * 6, -250 + sw * 1.6)], tension=0.3), stripe if k % 2 else d, 3)
    # thân lông xù
    f = 1 + 0.12 * fluff
    body = P([(-70, -290 * f), (0, -320 * f), (90, -300 * f), (120, -240), (60, -190), (-40, -195), (-90, -240)], tension=0.5)
    _feathers(cv, [(-80, -270), (0, -318 * f), (100, -296 * f)], d, n=10, amp=18, seed=2)
    shape(cv, body, lingrad((0, -320), (0, -190), c, belly), 6)
    for k in range(5): cv.drawPath(P([(-30 + k * 30, -310 * f + k * 4), (-18 + k * 30, -270), (-34 + k * 30, -296 * f)], tension=0.3), fill(stripe, 200))
    # cánh (chi trước có lông, móng vuốt); khi ấp: xòe rộng che trứng
    sp = brood
    sh = (-50, -265)
    wr = (lerp(-60, -170, sp) + 6 * math.sin(t * 5) * stride, lerp(-205, -175, sp))
    wing = P([sh, (lerp(-10, 60, sp), lerp(-250, -170, sp)), (lerp(-20, 120, sp), lerp(-200, -150, sp)), wr], tension=0.4)
    shape(cv, wing, d, 5)
    for k in range(4): cv.drawLine(lerp(sh[0], wr[0], k / 4), lerp(sh[1], wr[1], k / 4), lerp(sh[0], wr[0], k / 4) + 30, lerp(sh[1], wr[1], k / 4) + 50, stroke(stripe, 4))
    for k in range(3): cv.drawPath(P([(wr[0] - 2 + k * 5, wr[1]), (wr[0] - 14 + k * 5, wr[1] + 12), (wr[0] + 2 + k * 5, wr[1] + 6)], tension=0.2), stroke(OUT, 3))
    # cổ + đầu
    hx = -105 + (1 - brood) * 0 - peck * 40; hy = -400 + peck * 150 + brood * 40
    neck = P([(-50, -280), (-90, -340), (hx + 10, hy + 20)], closed=False)
    cv.drawPath(neck, stroke(OUT, 46)); cv.drawPath(neck, stroke(c, 36))
    _feathers(cv, [(-40, -300), (-80, -350), (hx + 20, hy + 10)], c, n=5, amp=10, seed=3)
    cv.save(); cv.translate(hx, hy); cv.rotate(tilt)
    # mào cao như đà điểu đầu mào
    shape(cv, P([(-10, -20), (-4, -88), (26, -96), (34, -40), (24, -10)], tension=0.4), lingrad((0, -96), (0, -10), crest, (170, 40, 40)), 5)
    shape(cv, oval(8, 0, 34, 28), c, 5)
    # mỏ vẹt, không răng
    bk = P([(-24, -12), (-62, -2), (-70, 18), (-52, 14), (-34, 20), (-14, 16)], tension=0.35)
    shape(cv, bk, beak, 4)
    cv.drawLine(-60, 8, -20, 8, stroke(OUT, 3))
    eye(cv, 0, -6, 9, look=(-1, 0.2), blink=(t % 3.3) < 0.1)
    shape(cv, P([(18, 18), (26, 44), (8, 36)], tension=0.3), crest, 3)      # yếm đỏ
    if crystal: _crystal(cv, -62, 24, 0.6, t)
    if clip: _clip(cv, -62, 22, 0.8)
    cv.restore()
    if brood < 0.5:
        _bileg(cv, (20, -225), walk, 0.0, stride, 260, 22, c)
    cv.restore()


def _crystal(cv, x, y, s, t):
    g = 0.6 + 0.4 * math.sin(t * 6)
    cv.drawPath(oval(x, y, 60 * s, 60 * s), radgrad((x, y), 60 * s, (120, 230, 255), (120, 230, 255), int(170 * g), 0))
    shape(cv, P([(x, y - 34 * s), (x + 18 * s, y), (x, y + 30 * s), (x - 18 * s, y)], smooth=False), lingrad((x, y - 34 * s), (x, y + 30 * s), (190, 250, 255), (40, 150, 230)), 4)
    cv.drawLine(x - 6 * s, y - 16 * s, x - 2 * s, y + 6 * s, stroke((255, 255, 255), 3))


def crystal(cv, x, y, s, t):
    _crystal(cv, x, y, s, t)


def _clip(cv, x, y, s):
    shape(cv, rrect(x - 30 * s, y - 8 * s, x + 30 * s, y + 8 * s, 8 * s), (250, 120, 180), 3)
    for k in range(3): cv.drawPath(oval(x - 16 * s + k * 16 * s, y, 4 * s, 4 * s), fill((255, 255, 255)))


def nest(cv, x, y, s, t, n=7, front=False):
    """Tổ đất có trứng dài xếp vòng. front=True: chỉ vẽ mép trước (vẽ sau con mẹ)."""
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    if not front:
        shape(cv, oval(0, -10, 210, 60), (150, 110, 70), 6)
        cv.drawPath(oval(0, -18, 170, 40), fill((110, 80, 50)))
        for k in range(n):
            a = -math.pi + k / (n - 1) * math.pi
            ex, ey = 120 * math.cos(a), -18 + 26 * math.sin(a) - 16
            cv.save(); cv.translate(ex, ey); cv.rotate(math.degrees(a) * 0.4 + 90 * 0)
            shape(cv, oval(0, 0, 20, 34), lingrad((0, -34), (0, 34), (250, 240, 220), (200, 180, 150)), 4)
            cv.drawPath(oval(-5, -8, 4, 6), fill((160, 140, 110), 160))
            cv.restore()
    else:
        p = skia.Path(); p.addArc(skia.Rect(-210, -70, 210, 50), 10, 160)
        cv.drawPath(p, stroke(OUT, 26)); cv.drawPath(p, stroke((160, 118, 76), 18))
        for k in range(9): cv.drawLine(-170 + k * 42, 30 + 10 * math.sin(k), -140 + k * 42, 18, stroke((110, 80, 50), 4))
    cv.restore()


# ====================================================================== Edmontosaurus (mỏ vịt)
def edmonto(cv, t, walk=0.0, stride=0.0, graze=0.0, chew=0.0):
    """Dài ~1150, hông cao ~430."""
    c, d, belly = (128, 146, 116), (92, 110, 86), (196, 200, 170)
    legs = [(160, -290, 0, 0.0, True), (-200, -220, 0, 0.5, True), (160, -290, 0, 0.5, False), (-200, -220, 0, 0.0, False)]
    quad_legs(cv, t, legs, walk, 60 * stride, 34 * stride, c, 50, False, hoof=(90, 84, 70))
    sw = math.sin(t * 1.5 + walk) * 10
    tail = P([(280, -360), (500, -390 + sw), (720, -380 + sw * 1.8)], closed=False)
    cv.drawPath(tail, stroke(OUT, 84)); cv.drawPath(tail, stroke(c, 72))
    body = P([(-320, -300), (-170, -400), (120, -440), (330, -380), (310, -240), (40, -190), (-260, -200)], tension=0.45)
    shape(cv, body, lingrad((0, -470), (0, -250), c, belly), 6)
    for k in range(9): cv.drawPath(P([(-200 + k * 55, -440 + abs(k - 4) * 6), (-180 + k * 55, -380), (-210 + k * 55, -420)], tension=0.3), fill(d, 170))
    # cổ + đầu mỏ vịt (graze: cúi xuống)
    hx, hy = lerp(-430, -480, graze), lerp(-430, -150, graze)
    neck = P([(-250, -320), (lerp(-350, -400, graze), lerp(-410, -290, graze)), (hx + 30, hy + 10)], closed=False)
    cv.drawPath(neck, stroke(OUT, 120)); cv.drawPath(neck, stroke(c, 106))
    cv.save(); cv.translate(hx, hy); cv.rotate(lerp(0, -35, graze))
    head = P([(70, -30), (10, -50), (-70, -40), (-150, -26), (-160, 2), (-120, 20), (-40, 26), (50, 24)], tension=0.4)
    shape(cv, head, c, 6)
    jaw = chew * 8 * abs(math.sin(t * 9))
    shape(cv, P([(-172, -14), (-130, -22), (-120, 8 + jaw), (-170, 10 + jaw)], tension=0.4), (226, 206, 160), 5)   # mỏ dẹt
    cv.drawPath(oval(-118, -26, 7, 5), fill(OUT))
    eye(cv, 6, -24, 11, look=(-1, 0.1), blink=(t % 4.1) < 0.1)
    cv.restore()
    quad_legs(cv, t, legs, walk, 60 * stride, 34 * stride, c, 50, True, hoof=(90, 84, 70))


# ====================================================================== Pachycephalosaurus (đầu cứng)
def pachy(cv, t, walk=0.0, stride=0.0, butt=0.0, paw=0.0, angry=False):
    """Cao ~460. butt 0..1: cúi đầu húc. paw: cào chân."""
    c, d, belly, dome = (176, 140, 96), (130, 100, 70), (232, 210, 170), (226, 196, 150)
    lean = butt * 32
    cv.save(); cv.rotate(-lean * 0.6, 0, -260)
    _bileg(cv, (40, -250), walk + (0.15 * math.sin(t * 10) * paw), 0.5, max(stride, paw * 0.4), 270, 24, d)
    sw = math.sin(t * 2 + walk) * 8
    tail = P([(80, -280), (220, -300 + sw), (360, -270 + sw * 1.5)], closed=False)
    cv.drawPath(tail, stroke(OUT, 46)); cv.drawPath(tail, stroke(c, 36))
    body = P([(-90, -300), (0, -350), (110, -330), (130, -260), (40, -210), (-70, -220)], tension=0.5)
    shape(cv, body, lingrad((0, -350), (0, -210), c, belly), 6)
    for k in range(5): cv.drawPath(oval(-40 + k * 34, -320 + (k % 2) * 10, 9, 6), fill(d))
    _limb(cv, (-70, -270), (-110, -225), 10, 8, d, 4)
    neck = P([(-60, -300), (-100, -330), (-125, -345)], closed=False)
    cv.drawPath(neck, stroke(OUT, 74)); cv.drawPath(neck, stroke(c, 62))
    cv.save(); cv.translate(-140, -360); cv.rotate(-butt * 50)
    shape(cv, P([(-60, 10), (-74, 30), (-30, 40), (20, 34), (40, 10)], tension=0.4), c, 5)          # mặt + mõm
    shape(cv, oval(-4, -22, 58, 50), lingrad((0, -72), (0, 20), dome, mix(dome, (0, 0, 0), 0.2)), 6)   # vòm sọ
    for k in range(7):
        a = math.pi * (0.95 + k * 0.17)
        shape(cv, oval(-4 + 60 * math.cos(a), -22 + 52 * math.sin(a) * -1 * -1, 8, 8), mix(dome, (0, 0, 0), 0.3), 3)
    for k in range(4): cv.drawPath(oval(-30 + k * 16, -44 + (k % 2) * 8, 6, 4), fill(mix(dome, (0, 0, 0), 0.25)))
    eye(cv, -36, 6, 9, look=(-1, 0.1), blink=(t % 3.7) < 0.1, angry=angry)
    cv.drawLine(-72, 30, -40, 32, stroke(OUT, 3))
    cv.restore()
    _bileg(cv, (20, -245), walk, 0.0, stride, 270, 26, c)
    cv.restore()


# ====================================================================== Ankylosaurus (bọc giáp)
def ankylo(cv, t, walk=0.0, stride=0.0, swing=0.0, tuck=0.0, breath=0.0):
    """Dài ~1150, cao ~330. swing -1..1: quất chùy đuôi. tuck 0..1: thu đầu chân như tảng đá."""
    c, d, plate, belly = (140, 124, 96), (100, 88, 68), (176, 160, 126), (186, 170, 136)
    rock = mix(c, (130, 126, 120), tuck * 0.6)
    sink = tuck * 90
    cv.save(); cv.translate(0, sink)
    legs = [(220, -170, 0, 0.0, True), (-220, -170, 0, 0.5, True), (220, -170, 0, 0.5, False), (-220, -170, 0, 0.0, False)]
    quad_legs(cv, t, legs, walk, 50 * stride, 26 * stride, rock, 46, False)
    # đuôi + chùy
    cv.save(); cv.translate(330, -230); cv.rotate(-28 * swing)
    tl = P([(0, 0), (200, -10), (420, -20)], closed=False)
    cv.drawPath(tl, stroke(OUT, 54)); cv.drawPath(tl, stroke(rock, 44))
    for k in range(5): shape(cv, P([(60 + k * 70, -20), (80 + k * 70, -42), (100 + k * 70, -20)], tension=0.3), plate, 3)
    shape(cv, oval(470, -18, 64, 46), lingrad((470, -64), (470, 28), plate, d), 6)
    shape(cv, oval(430, -16, 40, 34), plate, 5)
    cv.restore()
    br = 1 + 0.03 * breath * math.sin(t * 2.2)
    cv.save(); cv.translate(0, -180); cv.scale(1, br); cv.translate(0, 180)
    body = P([(-340, -190), (-220, -320), (0, -360), (240, -320), (360, -210), (200, -140), (-200, -140)], tension=0.5)
    shape(cv, body, lingrad((0, -360), (0, -140), rock, mix(rock, belly, 0.5)), 7)
    for row in range(3):        # hàng giáp
        for k in range(8 - row):
            x = -270 + row * 40 + k * 80; y = -300 + row * 50 - 30 * math.cos((k - 3.5) / 4)
            shape(cv, oval(x, y, 26 - row * 3, 16 - row * 2), plate, 4)
            cv.drawPath(oval(x, y - 3, 8, 4), fill(mix(plate, (255, 255, 255), 0.4), 180))
    for k in range(7):          # gai hông
        x = -300 + k * 95
        shape(cv, P([(x - 20, -160), (x, -120 - 6 * (k % 2)), (x + 20, -160)], tension=0.25), plate, 4)
    cv.restore()
    # đầu nhỏ có sừng sau
    hd = tuck
    hx, hy = lerp(-400, -320, hd), lerp(-200, -170, hd)
    if hd < 0.95:
        cv.save(); cv.translate(hx, hy)
        shape(cv, P([(60, -60), (-30, -70), (-90, -40), (-100, 0), (-50, 20), (40, 20)], tension=0.4), rock, 6)
        for sx_, sy_ in ((40, -70), (40, 14)): shape(cv, P([(sx_ - 10, sy_), (sx_ + 28, sy_ + (-18 if sy_ < 0 else 18)), (sx_ + 12, sy_ - 2)], tension=0.2), plate, 3)
        shape(cv, P([(-100, -6), (-120, 4), (-100, 18)], tension=0.3), (210, 190, 150), 3)
        eye(cv, -40, -34, 9, look=(-1, 0.1), blink=(t % 4.4) < 0.12 or tuck > 0.5)
        cv.restore()
    quad_legs(cv, t, legs, walk, 50 * stride, 26 * stride, rock, 46, True)
    cv.restore()


# ====================================================================== Triceratops (ba sừng)
def trike(cv, t, walk=0.0, stride=0.0, chew=0.0, head_down=0.0, look_up=0.0, scar=True):
    """Dài ~1150, cao ~520."""
    c, d, belly, frill_c, horn = (150, 116, 84), (110, 84, 60), (206, 180, 140), (206, 140, 88), (240, 228, 200)
    legs = [(220, -210, 0, 0.0, True), (-200, -190, 0, 0.5, True), (220, -210, 0, 0.5, False), (-200, -190, 0, 0.0, False)]
    quad_legs(cv, t, legs, walk, 50 * stride, 28 * stride, c, 58, False, hoof=(90, 80, 70))
    sw = math.sin(t * 1.6 + walk) * 8
    tail = P([(300, -290), (460, -270 + sw), (600, -220 + sw * 1.4)], closed=False)
    cv.drawPath(tail, stroke(OUT, 74)); cv.drawPath(tail, stroke(c, 62))
    body = P([(-280, -280), (-130, -440), (150, -460), (340, -370), (340, -200), (60, -130), (-240, -150)], tension=0.45)
    shape(cv, body, lingrad((0, -450), (0, -180), c, belly), 7)
    for k in range(8): cv.drawPath(oval(-150 + k * 60, -410 + abs(k - 3.5) * 8, 14, 9), fill(d, 190))
    # đầu + diềm cổ
    ang = head_down * 22 - look_up * 14
    cv.save(); cv.translate(-250, -290); cv.rotate(ang); cv.scale(1.3, 1.3)
    fr = P([(60, -40), (40, -200), (-40, -250), (-120, -200), (-140, -80), (-60, 20)], tension=0.45)
    shape(cv, fr, lingrad((0, -250), (0, 20), frill_c, mix(frill_c, (0, 0, 0), 0.2)), 7)
    for k in range(9):
        a = math.radians(-40 - k * 20)
        x, y = -40 + 150 * math.cos(a) * 0.9, -90 + 150 * math.sin(a) * 1.0
        shape(cv, P([(x - 12, y + 6), (x + 18 * math.cos(a), y + 18 * math.sin(a)), (x + 12, y + 6)], tension=0.2), horn, 3)
    if scar:
        for k in range(3): cv.drawLine(-70 + k * 18, -170 + k * 6, -40 + k * 18, -130 + k * 6, stroke((140, 60, 50), 6))
    hd = P([(-20, -60), (-120, -70), (-230, -40), (-270, 10), (-230, 50), (-110, 60), (-10, 40)], tension=0.4)
    shape(cv, hd, c, 7)
    jaw = chew * 10 * abs(math.sin(t * 7))
    shape(cv, P([(-270, 10), (-300, 30), (-250, 50 + jaw), (-220, 40 + jaw)], tension=0.3), (210, 190, 150), 4)   # mỏ
    shape(cv, P([(-200, -40), (-230, -110), (-180, -50)], tension=0.2), horn, 4)                              # sừng mũi
    for dx_, dy_ in ((0, 0), (14, 6)):                                                                        # 2 sừng mày dài
        shape(cv, P([(-120 + dx_, -70 + dy_), (-250 + dx_, -240 + dy_), (-90 + dx_, -60 + dy_)], tension=0.25), horn if dx_ else mix(horn, (0, 0, 0), 0.15), 5)
    eye(cv, -110, -30, 12, look=(-1, -0.2 * look_up), blink=(t % 3.9) < 0.1)
    cv.restore()
    quad_legs(cv, t, legs, walk, 50 * stride, 28 * stride, c, 58, True, hoof=(90, 80, 70))


# ====================================================================== Khủng long bạo chúa
def trex(cv, t, walk=0.0, stride=0.0, open_=0.0, roar=0.0, sniff=0.0, look=0.0):
    """Dài ~1500, đầu cao ~800. open_ 0..1 há miệng; roar 0..1 rung đầu."""
    c, d, belly, stripe = (120, 108, 84), (84, 74, 58), (204, 186, 150), (70, 60, 46)
    bob = abs(math.sin(walk * TAU)) * 22 * stride
    cv.save(); cv.translate(0, -bob)
    _bileg(cv, (80, -470), walk, 0.5, stride, 480, 50, d, lift=0.25)
    sw = math.sin(t * 1.4 + walk * 1.5) * 18
    tail = P([(200, -520), (450, -560 + sw), (700, -540 + sw * 2), (860, -500 + sw * 2.6)], closed=False)
    cv.drawPath(tail, stroke(OUT, 120)); cv.drawPath(tail, stroke(c, 106))
    cv.drawPath(P([(720, -520 + sw * 2), (900, -496 + sw * 2.6)], closed=False), stroke(c, 60))
    body = P([(-280, -660), (-60, -730), (220, -670), (320, -520), (190, -380), (-130, -380), (-300, -500)], tension=0.45)
    shape(cv, body, lingrad((0, -700), (0, -400), c, belly), 8)
    for k in range(8): cv.drawPath(P([(-200 + k * 60, -690 + abs(k - 3) * 8), (-180 + k * 60, -620), (-212 + k * 60, -670)], tension=0.3), fill(stripe, 200))
    # tay bé tí
    _limb(cv, (-220, -520), (-270, -470), 14, 11, d, 5); _limb(cv, (-270, -470), (-296, -490), 10, 8, d, 4)
    # cổ + đầu
    shake = math.sin(t * 30) * 6 * roar
    hx, hy = -360 + sniff * -20, -700 + sniff * 30 - look * 30
    neck = P([(-140, -690), (-300, -740), (hx + 60, hy - 40), (hx + 90, hy + 70), (-230, -520), (-120, -560)], tension=0.45)
    shape(cv, neck, lingrad((0, -760), (0, -520), c, mix(c, belly, 0.4)), 8)
    cv.save(); cv.translate(hx, hy); cv.rotate(shake - look * 8)
    ja = open_ * 30
    # hàm dưới
    cv.save(); cv.rotate(-ja, 60, 40)
    lo = P([(60, 30), (-200, 40), (-300, 30), (-310, 60), (-200, 100), (40, 100)], tension=0.35)
    shape(cv, lo, mix(c, belly, 0.4), 7)
    if open_ > 0.05:
        cv.drawPath(P([(40, 36), (-280, 36), (-200, 70), (30, 70)], tension=0.4), fill((170, 60, 70)))
    for k in range(9): cv.drawPath(P([(-290 + k * 34, 34), (-282 + k * 34, 8), (-274 + k * 34, 34)], smooth=False), fill((250, 246, 230)))
    cv.restore()
    # hàm trên + sọ
    up = P([(80, -60), (-40, -100), (-220, -80), (-320, -40), (-320, 30), (-160, 40), (60, 40), (100, 0)], tension=0.4)
    shape(cv, up, lingrad((0, -100), (0, 40), c, mix(c, belly, 0.3)), 8)
    for k in range(9): cv.drawPath(P([(-306 + k * 34, 30), (-298 + k * 34, 62), (-290 + k * 34, 30)], smooth=False), fill((250, 246, 230)))
    cv.drawPath(oval(-296, -24, 10, 7), fill(OUT))
    for k in range(4): cv.drawPath(oval(-150 + k * 36, -78 + k * 2, 10, 6), fill(stripe, 200))
    eye(cv, -30, -50, 18, look=(-1, 0.1), blink=(t % 4.6) < 0.1, slit=True, angry=True)
    cv.restore()
    _bileg(cv, (40, -460), walk, 0.0, stride, 480, 56, c, lift=0.25)
    cv.restore()


DRAW5 = dict(anzu=anzu, edmonto=edmonto, pachy=pachy, ankylo=ankylo, trike=trike, trex=trex, trex5=trex)


def draw5(cv, kind, x, y, s, t, face=-1, rot=0, **kw):
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s * (-face), s)
    DRAW5[kind](cv, t, **kw)
    cv.restore()


# ====================================================================== cảnh Hell Creek
def magnolia(cv, x, y, s, t, c=(70, 120, 60), seed=0):
    """Cây lá rộng (thời cuối khủng long đã có cây có hoa)."""
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    shape(cv, P([(-22, 0), (-14, -220), (-40, -330), (0, -260), (30, -340), (16, -220), (24, 0)], tension=0.35), (110, 80, 56), 5)
    sw = math.sin(t * 0.8 + seed) * 6
    for k, (dx, dy, r) in enumerate(((-90, -360, 110), (80, -380, 120), (0, -460, 130), (-150, -290, 80), (150, -300, 84))):
        cc = mix(c, (255, 255, 255), 0.08 * (k % 2))
        shape(cv, oval(dx + sw * (0.5 + k * 0.1), dy, r, r * 0.78), cc, 5)
        for j in range(3):
            fx, fy = dx + math.cos(j * 2.1 + seed) * r * 0.5, dy + math.sin(j * 2.1 + seed) * r * 0.4
            cv.drawPath(oval(fx, fy, 9, 9), fill((250, 236, 240)))
            cv.drawPath(oval(fx, fy, 3, 3), fill((240, 200, 90)))
    cv.restore()


def hell_creek(cv, t, ground_y=820, sky=((126, 196, 236), (246, 232, 196)), far=(150, 178, 130), near=(116, 150, 96), dusk=0.0,
               trees=True, river=False, seed=0):
    top = mix(sky[0], (90, 60, 110), dusk); bot = mix(sky[1], (250, 150, 90), dusk)
    canh.sky(cv, top, bot)
    if dusk < 0.5: canh.sun(cv, 1640, 160, 64)
    else: canh.sun(cv, 1500, ground_y - 160, 90, (255, 170, 100))
    canh.cloud(cv, (400 + t * 6 + seed * 300) % (W + 400) - 200, 150, 1.1)
    canh.cloud(cv, (1300 + t * 4 + seed * 200) % (W + 400) - 200, 100, 0.8)
    canh.hills(cv, ground_y - 160, 90, mix(far, (130, 110, 140), dusk * 0.5), 2 + seed, 0, 0.2)
    if trees:
        for k, (x, s_) in enumerate(((140, 0.8), (560, 0.65), (1380, 0.7), (1800, 0.85))):
            if (k + seed) % 2: canh.conifer(cv, x + seed * 37 % 90, ground_y - 30, s_, t, mix((50, 100, 70), (60, 40, 70), dusk * 0.4))
            else: magnolia(cv, x + seed * 41 % 90, ground_y - 20, s_ * 0.8, t, mix((70, 120, 60), (60, 50, 70), dusk * 0.4), seed=k)
    canh.ground(cv, ground_y, mix(near, (120, 90, 90), dusk * 0.4), mix(mix(near, (0, 0, 0), 0.2), (80, 60, 70), dusk * 0.4))
    if river:
        canh.water(cv, ground_y + 60, t, (70, 140, 170), 220)


def ferns_front(cv, t, y=1010, seed=0, n=8):
    for k in range(n):
        canh.fern(cv, (k * 263 + seed * 97) % (W + 200) - 100, y + (k * 37) % 60, 1.1 + 0.2 * (k % 3), t, seed=k + seed)


def meteor(cv, t, k, x0=1700, y0=40, x1=500, y1=420):
    """Vệt thiên thạch: k 0..1 tiến độ bay ngang trời."""
    if k <= 0: return
    x, y = lerp(x0, x1, k), lerp(y0, y1, k)
    dx, dy = x0 - x, y0 - y; L = math.hypot(dx, dy) or 1
    tail = min(700, L)
    ex, ey = x + dx / L * tail, y + dy / L * tail
    cv.drawPath(P([(x, y - 14), (ex, ey), (x, y + 14)], smooth=False), lingrad((x, y), (ex, ey), (255, 240, 200), (255, 120, 60), 230, 0))
    cv.drawPath(oval(x, y, 90, 90), radgrad((x, y), 90, (255, 230, 170), (255, 140, 60), 220, 0))
    shape(cv, oval(x, y, 16, 16), (255, 250, 230), 0)


def speed_lines(cv, t, a=1.0, n=26, dirx=1, seed=3):
    """Vệt tốc độ ngang khi rượt đuổi."""
    if a <= 0.01: return
    import random
    rng = random.Random(seed + int(t * 20))
    for i in range(n):
        y = rng.uniform(80, H - 80); L = rng.uniform(140, 420); x = rng.uniform(-200, W)
        cv.drawLine(x, y, x - dirx * L, y, stroke((255, 255, 255), rng.uniform(2, 5), int(110 * a)))


def dust(cv, x, y, t, t0, s=1.0):
    """Bụi tung lên dưới chân (một nhát)."""
    u = (t - t0) / 0.6
    if not (0 <= u <= 1): return
    for k in range(5):
        a = math.pi * (0.1 + 0.2 * k)
        r = 18 + 40 * u
        cv.drawPath(oval(x + math.cos(a) * r * 1.6 * s * (1 if k % 2 else -1), y - math.sin(a) * r * 0.6 * s, (12 + 16 * u) * s, (10 + 12 * u) * s),
                    fill((200, 180, 140), int(170 * (1 - u))))


def footprint(cv, x, y, s=1.0, a=200):
    cv.save(); cv.translate(x, y); cv.scale(s, s * 0.5)
    for k in (-1, 0, 1): cv.drawPath(P([(0, 0), (k * 30 - 24, -40), (k * 30 - 30, -36)], tension=0.2), stroke((90, 70, 50), 10, a))
    cv.restore()
