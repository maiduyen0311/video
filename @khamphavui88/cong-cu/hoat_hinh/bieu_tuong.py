"""Biểu tượng so sánh ("mỏ neo" trực quan): gốc ở giữa, đáy khoảng y=+40, cao khoảng 200 đơn vị.
draw_icon(cv, kind, x, y, s, t) nhận cả: biểu tượng ở đây, con_vat.icon, con vật Tập 3 / Tập 4."""
import math
import skia
from ve import *

SKIN, HAT, DRESS = (247, 206, 172), (236, 200, 120), (70, 130, 220)


def xu(cv, t):
    shape(cv, P([(-50, 40), (-40, -40), (40, -40), (50, 40)], tension=0.2), DRESS, 5)
    for k in range(5): cv.drawPath(oval(-30 + k * 15, -10 + (k % 2) * 24, 5, 5), fill((255, 255, 255)))
    shape(cv, oval(0, -86, 40, 40), SKIN, 5)
    shape(cv, oval(0, -112, 70, 14), HAT, 5); shape(cv, oval(0, -122, 36, 22), HAT, 5)
    for sx in (-14, 14): cv.drawPath(oval(sx, -86, 5, 6), fill(OUT))
    cv.drawPath(P([(-10, -70), (0, -64), (10, -70)], closed=False), stroke(OUT, 4))


def heo(cv, t):
    for lx in (-50, -20, 30, 56): shape(cv, rrect(lx - 10, 0, lx + 10, 40, 5), (240, 160, 170), 4)
    shape(cv, oval(0, -20, 90, 50), (248, 176, 186), 5)
    shape(cv, oval(-86, -30, 24, 20), (248, 176, 186), 5)
    shape(cv, rrect(-118, -40, -100, -18, 8), (235, 140, 156), 4)
    for k in (-1, 1): cv.drawPath(oval(-110, -29 + k * 5, 2.5, 3), fill(OUT))
    cv.drawPath(oval(-80, -40, 5, 5), fill(OUT))
    shape(cv, P([(-70, -60), (-60, -84), (-50, -58)], tension=0.2), (235, 140, 156), 4)
    cv.drawPath(P([(90, -24), (106, -34), (100, -14), (114, -20)], closed=False), stroke(OUT, 4))


def huou(cv, t):
    c = (240, 190, 90)
    for lx in (-30, -10, 30, 46): shape(cv, rrect(lx - 7, -40, lx + 7, 40, 4), c, 4)
    shape(cv, oval(8, -54, 56, 30), c, 5)
    nk = P([(-30, -60), (-50, -150), (-56, -200)], closed=False)
    cv.drawPath(nk, stroke(OUT, 26)); cv.drawPath(nk, stroke(c, 18))
    shape(cv, oval(-66, -204, 24, 14), c, 4)
    for k in range(6): cv.drawPath(oval(-20 + (k % 3) * 22, -62 + (k // 3) * 16, 7, 6), fill((190, 120, 50)))
    cv.drawLine(-56, -216, -56, -232, stroke(OUT, 4)); cv.drawPath(oval(-56, -234, 5, 5), fill(OUT))
    cv.drawPath(oval(-72, -206, 3, 3), fill(OUT))


def dia(cv, t):
    shape(cv, oval(0, 0, 100, 34), (250, 250, 250), 5)
    cv.drawPath(oval(0, -2, 70, 22), stroke((180, 200, 230), 4))


def trex(cv, t):
    c = (110, 150, 90)
    shape(cv, P([(40, -60), (150, -70), (190, -60), (150, -40), (40, -30)], tension=0.3), c, 5)
    for lx in (0, 30): shape(cv, capsule((lx, -40), (lx - 6, 36), 14, 9), c, 4)
    shape(cv, oval(10, -70, 54, 38), c, 5)
    shape(cv, P([(-30, -100), (-110, -104), (-120, -80), (-60, -70), (-20, -70)], tension=0.3), c, 5)
    cv.drawPath(oval(-70, -94, 4, 4), fill(OUT))
    cv.drawLine(-40, -70, -52, -50, stroke(OUT, 5))


def may_bay(cv, t):
    shape(cv, rrect(-130, -30, 110, 0, 14), (240, 240, 245), 5)
    shape(cv, P([(-20, -24), (20, -24), (40, 40), (10, 40)], smooth=False), (200, 60, 60), 4)
    shape(cv, P([(-20, -24), (20, -24), (30, -90), (0, -90)], smooth=False), (200, 60, 60), 4)
    shape(cv, P([(80, -26), (110, -26), (130, -70), (110, -70)], smooth=False), (200, 60, 60), 4)
    for k in range(4): cv.drawPath(oval(-90 + k * 22, -16, 6, 6), fill((140, 200, 240)))


def ngon_tay(cv, t):
    shape(cv, capsule((0, 40), (0, -40), 22, 18), SKIN, 5)
    shape(cv, rrect(-12, -56, 12, -36, 8), (255, 236, 236), 3)
    for k in range(3): cv.drawLine(-10, 8 - k * 20, 10, 8 - k * 20, stroke((200, 150, 120), 3))
    # thước 4 cm bên cạnh
    shape(cv, rrect(40, -56, 64, 40, 4), (250, 220, 80), 4)
    for k in range(5): cv.drawLine(40, 40 - k * 24, 52, 40 - k * 24, stroke(OUT, 3))


def oc_sen(cv, t):
    shape(cv, P([(-90, 30), (-100, 10), (-60, 0), (80, 10), (100, 34)], tension=0.3), (200, 190, 150), 4)
    shape(cv, oval(10, -30, 56, 56), (190, 120, 70), 5)
    sp = skia.Path()
    for k in range(120):
        u = k / 119; a = u * 2.2 * 2 * math.pi; r = 50 * (1 - u)
        (sp.moveTo if k == 0 else sp.lineTo)(10 + r * math.cos(a), -30 + r * math.sin(a))
    cv.drawPath(sp, stroke(OUT, 4))
    for sx in (-90, -76): cv.drawLine(sx, 4, sx - 8, -30, stroke(OUT, 4))


def giuong(cv, t):
    shape(cv, rrect(-130, -20, 130, 20, 8), (150, 110, 80), 5)
    shape(cv, rrect(-120, -40, 120, -16, 10), (230, 230, 250), 4)
    shape(cv, rrect(-116, -60, -60, -34, 12), (255, 255, 255), 4)
    for lx in (-120, 120): shape(cv, rrect(lx - 8, 10, lx + 8, 40, 3), (120, 84, 60), 4)


SC = dict(ngon_tay=1.3, huou=0.72, trex=0.9)
ICONS = dict(xu=xu, heo=heo, huou=huou, dia=dia, trex=trex, may_bay=may_bay, ngon_tay=ngon_tay, oc_sen=oc_sen, giuong=giuong)


# (tỉ lệ, dịch dọc) để mỗi con vừa khung ~260x220
FIT3 = dict(trilobite=(1.2, 20, 0), anomalocaris=(0.6, -10, 0), dunkleosteus=(0.36, -20, -20), tiktaalik=(0.62, 40, -20),
            meganeura=(0.7, -10, -50), arthropleura=(0.5, 30, 0), dimetrodon=(0.45, 40, -40), lystrosaurus=(0.8, 40, 0), eoraptor=(0.62, 50, -20))
FIT4 = dict(pteranodon=(0.6, 0, 0), quetzal=(0.4, 70, 40), quetzal_fly=(0.5, 0, 20), archaeopteryx=(0.9, 40, -20),
            spinosaurus=(0.16, 50, -10), ophthalmo=(0.38, 0, -10), elasmo=(0.2, 0, 70), archelon=(0.38, 0, 20),
            cuc_da=(0.9, 0, 10), mosasaurus=(0.17, 0, -10))


FIT5 = dict(anzu=(0.36, 80, -10), edmonto=(0.19, 55, 10), pachy=(0.34, 80, 0), ankylo=(0.22, 45, 0), trike=(0.2, 55, 10),
            trex5=(0.15, 70, 20))


def draw_icon(cv, kind, x, y, s, t=0, **kw):
    if kind in ICONS:
        s *= SC.get(kind, 1.0); cv.save(); cv.translate(x, y); cv.scale(s, s); ICONS[kind](cv, t); cv.restore(); return
    import ve_tap03, ve_tap04, ve_tap05, con_vat
    if kind in ve_tap05.DRAW5:
        f, dy, dx = FIT5.get(kind, (0.25, 60, 0)); ve_tap05.draw5(cv, kind, x + dx * s, y + dy * s, s * f, t, **kw); return
    if kind in ve_tap04.DRAW4:
        f, dy, dx = FIT4.get(kind, (0.35, 0, 0)); ve_tap04.draw4(cv, kind, x + dx * s, y + dy * s, s * f, t, **kw); return
    if kind in ve_tap03.DRAW3:
        f, dy, dx = FIT3.get(kind, (0.5, 30, 0)); ve_tap03.draw3(cv, kind, x + dx * s, y + dy * s, s * f, t, **kw); return
    if kind in con_vat.DRAW:
        con_vat.draw_animal(cv, kind, x, y + 40 * s, s * 0.9, t, **kw); return
    con_vat.icon(cv, kind, x, y, s, t)


_BB = {}
def bbox(kind):
    """Khung bao (x0, x1, y0, y1) của biểu tượng khi vẽ ở (0,0) tỉ lệ 1 — để căn giữa trong ô."""
    if kind not in _BB:
        import skia, numpy as np
        sf = skia.Surface(1600, 1600); c = sf.getCanvas(); c.clear(0); c.translate(800, 800)
        draw_icon(c, kind, 0, 0, 1.0, 0)
        a = sf.makeImageSnapshot().toarray()[..., 3]; ys, xs = np.nonzero(a)
        _BB[kind] = (xs.min() - 800, xs.max() - 800, ys.min() - 800, ys.max() - 800) if len(xs) else (-50, 50, -50, 50)
    return _BB[kind]
