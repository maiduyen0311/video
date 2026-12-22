"""Bộ vẽ vector (skia) dùng chung cho hoạt hình Khám Phá Vui: màu, nét viền, hình cơ bản, chữ."""
import math, functools
import numpy as np
import skia

OUT = (44, 30, 34)          # màu nét viền hoạt hình
FONTS = "C:/Windows/Fonts/"


def col(c, a=255):
    if len(c) == 4: c, a = c[:3], c[3]
    return skia.Color(int(c[0]), int(c[1]), int(c[2]), int(a))


def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def fill(c, a=255):
    p = skia.Paint(AntiAlias=True); p.setColor(col(c, a)); return p


def stroke(c=OUT, w=5, a=255, cap=skia.Paint.kRound_Cap):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w)
    p.setColor(col(c, a)); p.setStrokeCap(cap); p.setStrokeJoin(skia.Paint.kRound_Join); return p


def lingrad(p0, p1, c0, c1, a0=255, a1=255):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], [col(c0, a0), col(c1, a1)]))
    return p


def radgrad(c, r, c0, c1, a0=255, a1=255):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(*c), max(1, r), [col(c0, a0), col(c1, a1)]))
    return p


def shape(cv, path, c, w=5, a=255, oc=OUT):
    """Tô màu + viền (kiểu hoạt hình)."""
    if c is not None: cv.drawPath(path, fill(c, a) if not isinstance(c, skia.Paint) else c)
    if w: cv.drawPath(path, stroke(oc, w, a))


def P(pts, closed=True, smooth=True, tension=0.5):
    """Đường cong mượt (Catmull-Rom) đi qua các điểm."""
    path = skia.Path()
    n = len(pts)
    if n < 2: return path
    if not smooth:
        path.moveTo(*pts[0])
        for p in pts[1:]: path.lineTo(*p)
        if closed: path.close()
        return path
    path.moveTo(*pts[0])
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[i]
        p1, p2 = pts[i], pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else p2
        k = tension / 3 * 2
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 2, p1[1] + (p2[1] - p0[1]) * k / 2)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 2, p2[1] - (p3[1] - p1[1]) * k / 2)
        path.cubicTo(*c1, *c2, *p2)
    if closed: path.close()
    return path


def oval(cx, cy, rx, ry):
    p = skia.Path(); p.addOval(skia.Rect(cx - rx, cy - ry, cx + rx, cy + ry)); return p


def rrect(x0, y0, x1, y1, r):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r)); return p


def capsule(a, b, wa, wb=None):
    """Hình chi (tay/chân): hai đầu tròn bán kính wa, wb."""
    wb = wa if wb is None else wb
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1e-3
    nx, ny = -dy / L, dx / L; ang = math.degrees(math.atan2(dy, dx))
    p = skia.Path()
    p.moveTo(a[0] + nx * wa, a[1] + ny * wa)
    p.lineTo(b[0] + nx * wb, b[1] + ny * wb)
    p.arcTo(skia.Rect(b[0] - wb, b[1] - wb, b[0] + wb, b[1] + wb), ang + 90, -180, False)
    p.lineTo(a[0] - nx * wa, a[1] - ny * wa)
    p.arcTo(skia.Rect(a[0] - wa, a[1] - wa, a[0] + wa, a[1] + wa), ang - 90, -180, False)
    p.close(); return p


def ik(sh, target, l1, l2, bend=1):
    """IK hai đoạn: vai -> khuỷu -> cổ tay. bend=±1 chọn phía khuỷu."""
    dx, dy = target[0] - sh[0], target[1] - sh[1]
    d = math.hypot(dx, dy); d = max(1e-3, min(d, l1 + l2 - 1e-3))
    a = math.atan2(dy, dx)
    cosb = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)
    b = math.acos(max(-1, min(1, cosb)))
    e = (sh[0] + l1 * math.cos(a + bend * b), sh[1] + l1 * math.sin(a + bend * b))
    w = (sh[0] + d * math.cos(a), sh[1] + d * math.sin(a))
    return e, w


# ------------------------------------------------------------------ easing
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def smooth(x): x = clamp(x); return x * x * (3 - 2 * x)
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3
def eback(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def lerp(a, b, t): return a + (b - a) * t
def noise(t, seed=0):
    return (math.sin(t * 1.7 + seed) * 0.5 + math.sin(t * 2.9 + seed * 1.3) * 0.3 + math.sin(t * 5.3 + seed * 2.1) * 0.2)


# ------------------------------------------------------------------ chữ
@functools.lru_cache(None)
def typeface(name="seguibl.ttf"):
    return skia.Typeface.MakeFromFile(FONTS + name)


@functools.lru_cache(None)
def fnt(size, name="seguibl.ttf"):
    f = skia.Font(typeface(name), size); f.setEdging(skia.Font.Edging.kAntiAlias); return f


def text_w(s, size, name="seguibl.ttf"):
    return fnt(size, name).measureText(s)


def text(cv, s, x, y, size, c=(255, 255, 255), outline=0, oc=(0, 0, 0), align="c", name="seguibl.ttf", a=255):
    f = fnt(size, name); w = f.measureText(s)
    x0 = x - w / 2 if align == "c" else (x - w if align == "r" else x)
    if outline:
        cv.drawString(s, x0, y, f, stroke(oc, outline, a))
    cv.drawString(s, x0, y, f, fill(c, a))
    return w


def to_array(surface):
    return surface.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
