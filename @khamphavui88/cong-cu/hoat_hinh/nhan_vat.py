"""Đô & Xu dạng vector có khớp (rig 2D): đi, chỉ tay, vẫy, ôm má, nhảy; mắt, chân mày, miệng đổi theo cảm xúc.

draw(cv, who, pose)   who: "do" | "xu"
pose (dict): x, y (chân chạm đất), face (+1 nhìn phải / -1 trái), s (tỉ lệ), lean (độ), hop (px nhảy lên),
  squash, crouch (0..1), head_tilt (độ), turn (-1..1: mặt xoay về phía nhìn),
  hands: {"r": (x, y, kiểu), "l": (x, y, kiểu)}  tọa độ cục bộ (chân = gốc, phía nhìn = +x), kiểu: open|fist|point|palm
  walk (pha bước 0..1), stride (0..1), eyes: open|blink|happy|wide|half|closed, look (dx, dy),
  brows: neutral|up|worried|angry|flat, mouth (0..1 độ mở), mshape: smile|o|frown|grin|flat, shiver
"""
import math
import skia
from ve import *

SKIN, SKIN_D = (247, 206, 172), (226, 170, 138)
CHEEK = (255, 120, 130)

DIM = {
    "do": dict(hip=-122, neck=-246, sh_y=-232, sh_x=48, hy=-340, hr=90, l1=62, l2=58, aw=13, legx=21, legw=15),
    "xu": dict(hip=-100, neck=-208, sh_y=-198, sh_x=40, hy=-292, hr=86, l1=52, l2=50, aw=11.5, legx=17, legw=13),
}


def pose0(who):
    d = DIM[who]
    return dict(x=0, y=0, face=1, s=1.0, lean=0, hop=0, squash=0, crouch=0, head_tilt=0, turn=0.45,
                hands={"r": (d["sh_x"] + 24, d["sh_y"] + 120, "open"), "l": (-d["sh_x"] - 24, d["sh_y"] + 120, "open")},
                walk=0, stride=0, eyes="open", look=(0.5, 0), brows="neutral", mouth=0, mshape="smile", shiver=0)


# ------------------------------------------------------------------ bộ phận
def draw_hand(cv, wrist, elbow, kind, c=SKIN):
    dx, dy = wrist[0] - elbow[0], wrist[1] - elbow[1]; L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    cx, cy = wrist[0] + ux * 9, wrist[1] + uy * 9
    if kind == "point":
        tip = (cx + ux * 30, cy + uy * 30)
        shape(cv, capsule((cx, cy), tip, 6.5), c, 4)
    shape(cv, oval(cx, cy, 15, 15), c, 4.5)
    if kind in ("open", "palm"):     # ngón cái
        nx, ny = -uy, ux
        th = (cx + nx * 13 + ux * 4, cy + ny * 13 + uy * 4)
        shape(cv, oval(th[0], th[1], 6.5, 6.5), c, 4)
        cv.drawPath(oval(cx, cy, 13, 13), fill(c))


def draw_arm(cv, d, side, hand, sleeve, sleeve_len=0.45, puff=False):
    sh = (d["sh_x"] * side, d["sh_y"])
    hx, hy, kind = hand
    # khuỷu tay chĩa ra ngoài (xa thân)
    bend = -1 if side > 0 else 1
    if hy < d["sh_y"] - 10 and abs(hx) > abs(sh[0]): bend = -bend if False else bend
    e, w = ik(sh, (hx, hy), d["l1"], d["l2"], bend)
    # nếu khuỷu đâm vào thân thì đổi phía
    if (e[0] - sh[0]) * side < -6:
        e, w = ik(sh, (hx, hy), d["l1"], d["l2"], -bend)
    aw = d["aw"]
    shape(cv, capsule(sh, e, aw, aw * 0.95), SKIN, 5)
    shape(cv, capsule(e, w, aw * 0.95, aw * 0.85), SKIN, 5)
    cv.drawPath(oval(e[0], e[1], aw * 0.9, aw * 0.9), fill(SKIN))
    # tay áo
    sl = (sh[0] + (e[0] - sh[0]) * sleeve_len, sh[1] + (e[1] - sh[1]) * sleeve_len)
    r = aw + (7 if puff else 4)
    shape(cv, capsule(sh, sl, r + 2, r), sleeve, 5)
    draw_hand(cv, w, e, kind)


def draw_eye(cv, x, y, kind, look, sc=1.0, lash=False):
    rx, ry = 15 * sc, 19 * sc
    lx, ly = look[0] * 5 * sc, look[1] * 4 * sc
    if kind in ("blink", "closed"):
        p = skia.Path(); p.moveTo(x - rx, y + 2); p.quadTo(x, y + 9, x + rx, y + 2)
        cv.drawPath(p, stroke(OUT, 5)); return
    if kind == "happy":
        p = skia.Path(); p.moveTo(x - rx, y + 5); p.quadTo(x, y - 14, x + rx, y + 5)
        cv.drawPath(p, stroke(OUT, 5.5)); return
    if kind == "wide": rx, ry = rx * 1.12, ry * 1.15
    shape(cv, oval(x, y, rx, ry), (255, 255, 255), 4)
    ir = (9 if kind == "wide" else 12) * sc
    cv.save(); cv.clipPath(oval(x, y, rx - 1, ry - 1), doAntiAlias=True)
    cv.drawPath(oval(x + lx, y + ly + 2, ir, ir * 1.1), fill((92, 56, 34)))
    cv.drawPath(oval(x + lx, y + ly + 3, ir * 0.6, ir * 0.65), fill((28, 18, 16)))
    cv.drawPath(oval(x + lx - ir * 0.35, y + ly - ir * 0.3, ir * 0.32, ir * 0.32), fill((255, 255, 255)))
    cv.drawPath(oval(x + lx + ir * 0.35, y + ly + ir * 0.45, ir * 0.15, ir * 0.15), fill((255, 255, 255)))
    if kind == "half":    # mí trên sụp xuống: mặt tỉnh bơ
        cv.drawRect(skia.Rect(x - rx - 2, y - ry - 2, x + rx + 2, y - 1), fill(SKIN))
    cv.restore()
    if kind == "half":
        cv.drawLine(x - rx, y - 1, x + rx, y - 1, stroke(OUT, 5))
    if lash:
        for k in (-1, 0):
            sx = x + rx * (0.62 if k else 0.9) * (1 if x > 0 else -1)
            cv.drawLine(sx, y - ry * (0.55 if k else 0.1), sx + 7 * (1 if x > 0 else -1), y - ry * (0.85 if k else 0.35), stroke(OUT, 3.5))


def draw_brows(cv, fx, y, kind, sp=33):
    for side in (-1, 1):
        x = fx + side * sp
        if kind == "up": a, b, dy = -8, -8, -10
        elif kind == "worried": a, b, dy = 6 * side * -1, -6 * side * -1, -6
        elif kind == "angry": a, b, dy = -6 * side * -1, 6 * side * -1, 0
        elif kind == "flat": a, b, dy = 0, 0, 2
        else: a, b, dy = -2, 2, -2
        # a: độ cao đầu trong, b: đầu ngoài
        x_in, x_out = x - side * 11, x + side * 12
        p = skia.Path(); p.moveTo(x_in, y + dy + a); p.quadTo(x, y + dy - 5 + (a + b) / 2, x_out, y + dy + b)
        cv.drawPath(p, stroke((60, 36, 30), 6.5))


def draw_mouth(cv, x, y, op, shp, w=26):
    if shp == "o":
        h = 8 + 18 * op
        shape(cv, oval(x, y + h * 0.3, 9 + 5 * op, h), (120, 38, 48), 4); return
    if op < 0.08:
        p = skia.Path()
        if shp == "frown": p.moveTo(x - w * 0.45, y + 6); p.quadTo(x, y - 6, x + w * 0.45, y + 6)
        elif shp == "flat": p.moveTo(x - w * 0.35, y + 2); p.lineTo(x + w * 0.35, y + 2)
        elif shp == "grin":
            p.moveTo(x - w * 0.7, y - 3); p.quadTo(x, y + 22, x + w * 0.7, y - 3); p.close()
            shape(cv, p, (120, 38, 48), 4)
            cv.save(); cv.clipPath(p, doAntiAlias=True); cv.drawRect(skia.Rect(x - w, y - 6, x + w, y + 3), fill((255, 255, 255))); cv.restore()
            cv.drawPath(p, stroke(OUT, 4)); return
        else: p.moveTo(x - w * 0.5, y - 1); p.quadTo(x, y + 10, x + w * 0.5, y - 1)
        cv.drawPath(p, stroke(OUT, 4.5)); return
    h = 6 + 26 * op; ww = w * (0.85 + 0.3 * op) * (1.15 if shp == "grin" else 1)
    p = skia.Path()
    top = -h * 0.22 if shp != "frown" else h * 0.1
    p.moveTo(x - ww / 2, y + top); p.quadTo(x, y - h * 0.2, x + ww / 2, y + top)
    p.quadTo(x + ww * 0.45, y + h * 0.95, x, y + h * 0.9); p.quadTo(x - ww * 0.45, y + h * 0.95, x - ww / 2, y + top)
    p.close()
    shape(cv, p, (118, 34, 44), 4)
    cv.save(); cv.clipPath(p, doAntiAlias=True)
    cv.drawPath(oval(x, y + h * 0.85, ww * 0.32, h * 0.38), fill((236, 110, 120)))
    if op > 0.25: cv.drawRect(skia.Rect(x - ww / 2, y - h, x + ww / 2, y + 2), fill((255, 255, 255)))
    cv.restore()
    cv.drawPath(p, stroke(OUT, 4))


def draw_leg(cv, d, side, walk, stride, crouch, sock, shoe):
    hip = (d["legx"] * side, d["hip"] + 18)
    ph = walk * 2 * math.pi + (0 if side > 0 else math.pi)
    fx = d["legx"] * side * 1.1 + math.sin(ph) * 26 * stride
    lift = max(0, math.cos(ph)) * 16 * stride
    foot = (fx, -10 - lift - crouch * 2)
    hip = (hip[0], hip[1] + crouch * 30)
    shape(cv, capsule(hip, foot, d["legw"], d["legw"] * 0.92), SKIN, 5)
    if sock: shape(cv, capsule((foot[0], foot[1] - 14), foot, d["legw"] + 1), sock, 4)
    shape(cv, P([(foot[0] - 18, foot[1] + 10), (foot[0] - 16, foot[1] - 8), (foot[0] + 6, foot[1] - 10),
                 (foot[0] + 26, foot[1] + 2), (foot[0] + 24, foot[1] + 11)]), shoe, 5)


# ------------------------------------------------------------------ Đô
def body_do(cv, d, p):
    # quần short
    shape(cv, P([(-44, d["hip"] - 10), (44, d["hip"] - 10), (46, d["hip"] + 30), (6, d["hip"] + 34),
                 (0, d["hip"] + 18), (-6, d["hip"] + 34), (-46, d["hip"] + 30)], smooth=False), (42, 58, 98), 5)
    # áo thun xám
    t = d["neck"]
    pth = P([(-30, t - 2), (-52, t + 10), (-54, t + 60), (-50, d["hip"] + 2), (50, d["hip"] + 2),
             (54, t + 60), (52, t + 10), (30, t - 2)], tension=0.35)
    shape(cv, pth, lingrad((-50, 0), (50, 0), (104, 108, 116), (82, 86, 94)), 5)
    cv.drawPath(oval(0, t + 2, 26, 11), fill((70, 72, 80)))
    cv.drawPath(oval(0, t - 1, 20, 8), fill(SKIN_D))


def head_do(cv, d, p):
    hy, hr = d["hy"], d["hr"]; fx = p["turn"] * 12
    # tóc sau gáy + tai
    shape(cv, oval(-fx * 0.4, hy + 6, hr + 4, hr * 0.92), (40, 30, 30), 5)
    for s in (-1, 1):
        shape(cv, oval(s * (hr - 2) - fx * 0.5, hy + 14, 17, 21), SKIN, 5)
        cv.drawPath(oval(s * (hr - 2) - fx * 0.5, hy + 14, 8, 11), fill(SKIN_D))
    # mặt
    face = oval(fx * 0.25, hy + 8, hr - 4, hr * 0.92)
    shape(cv, face, radgrad((fx - 20, hy - 10), hr * 1.2, (252, 216, 184), (236, 186, 150)), 5)
    # tóc mái lộ dưới quai mũ
    shape(cv, P([(-62 + fx, hy - 40), (-30 + fx, hy - 22), (0 + fx, hy - 30), (30 + fx, hy - 20), (62 + fx, hy - 40),
                 (40 + fx, hy - 58), (-40 + fx, hy - 58)], tension=0.4), (40, 30, 30), 0)
    # mũ đỏ đội ngược
    cap = skia.Path()
    cap.moveTo(-hr - 2 + fx * 0.3, hy - 26)
    cap.cubicTo(-hr - 6 + fx * 0.3, hy - hr * 1.32, hr + 6 + fx * 0.3, hy - hr * 1.32, hr + 2 + fx * 0.3, hy - 26)
    cap.quadTo(fx * 0.3, hy - 50, -hr - 2 + fx * 0.3, hy - 26); cap.close()
    shape(cv, cap, lingrad((0, hy - hr * 1.1), (0, hy - 30), (238, 50, 56), (192, 22, 32)), 5)
    # quai sau (đen) + lỗ thấy tóc
    band = skia.Path()
    band.moveTo(-58 + fx * 0.6, hy - 44); band.quadTo(fx * 0.6, hy - 66, 58 + fx * 0.6, hy - 44)
    band.lineTo(56 + fx * 0.6, hy - 26); band.quadTo(fx * 0.6, hy - 46, -56 + fx * 0.6, hy - 26); band.close()
    shape(cv, band, (34, 30, 34), 4)
    hole = skia.Path(); hole.moveTo(-26 + fx * 0.6, hy - 52); hole.quadTo(fx * 0.6, hy - 86, 26 + fx * 0.6, hy - 52)
    hole.quadTo(fx * 0.6, hy - 60, -26 + fx * 0.6, hy - 52); hole.close()
    shape(cv, hole, (40, 30, 30), 4)
    cv.drawPath(oval(fx * 0.3 - 30, hy - hr * 0.95, 18, 7), fill((255, 255, 255), 70))
    # mặt: mắt, mày, mũi, miệng, má
    ey = hy + 10
    for s in (-1, 1): draw_eye(cv, fx + s * 32, ey, p["eyes"], p["look"])
    draw_brows(cv, fx, ey - 30, p["brows"], 32)
    pn = skia.Path(); pn.moveTo(fx + 3, hy + 30); pn.quadTo(fx + 8, hy + 37, fx + 1, hy + 39)
    cv.drawPath(pn, stroke(SKIN_D, 4))
    for s in (-1, 1): cv.drawPath(oval(fx + s * 52, hy + 38, 13, 7), fill(CHEEK, 70))
    draw_mouth(cv, fx, hy + 52, p["mouth"], p["mshape"], 26)


# ------------------------------------------------------------------ Xu
FLOWERS = [((-28, -170), (255, 70, 170)), ((18, -186), (255, 255, 255)), ((30, -150), (80, 220, 230)),
           ((-40, -130), (255, 255, 255)), ((0, -120), (255, 70, 170)), ((44, -110), (255, 70, 170)),
           ((-14, -95), (80, 220, 230)), ((-58, -92), (255, 70, 170)), ((26, -82), (255, 255, 255)),
           ((58, -84), (80, 220, 230)), ((-30, -72), (255, 255, 255)), ((-6, -150), (160, 120, 255)),
           ((50, -135), (255, 255, 255)), ((-50, -112), (160, 120, 255))]


def body_xu(cv, d, p):
    t = d["neck"]
    dress = P([(-26, t - 2), (-44, t + 12), (-50, t + 60), (-74, -72), (-50, -64), (-24, -72), (0, -64), (24, -72),
               (50, -64), (74, -72), (50, t + 60), (44, t + 12), (26, t - 2)], tension=0.35)
    shape(cv, dress, lingrad((0, t), (0, -64), (52, 96, 210), (30, 62, 170)), 5)
    cv.save(); cv.clipPath(dress, doAntiAlias=True)
    for (x, y), c in FLOWERS:
        for k in range(5):
            a = k * 2 * math.pi / 5
            cv.drawPath(oval(x + 5 * math.cos(a), y + 5 * math.sin(a), 4, 4), fill(c))
        cv.drawPath(oval(x, y, 2.6, 2.6), fill((255, 220, 60)))
    cv.restore()
    cv.drawPath(oval(0, t + 1, 18, 7), fill(SKIN_D))


def head_xu(cv, d, p):
    hy, hr = d["hy"], d["hr"]; fx = p["turn"] * 11
    # tóc sau (bob)
    shape(cv, P([(-hr - 12, hy + 52), (-hr - 16, hy - 20), (-hr + 10, hy - 82), (0, hy - 98), (hr - 10, hy - 82),
                 (hr + 16, hy - 20), (hr + 12, hy + 52), (hr - 10, hy + 62), (-hr + 10, hy + 62)], tension=0.45),
          (58, 38, 32), 5)
    # vành mũ phía sau
    shape(cv, oval(fx * 0.3, hy - 64, 150, 40), (214, 178, 118), 5)
    # mặt
    face = oval(fx * 0.25, hy + 10, hr - 6, hr * 0.9)
    shape(cv, face, radgrad((fx - 16, hy - 6), hr * 1.2, (253, 218, 188), (238, 190, 156)), 5)
    # tóc mái
    shape(cv, P([(-hr + 2 + fx * 0.3, hy + 10), (-hr + 8, hy - 40), (-40 + fx, hy - 30), (-14 + fx, hy - 22),
                 (12 + fx, hy - 30), (40 + fx, hy - 24), (hr - 8, hy - 40), (hr - 2 + fx * 0.3, hy + 10),
                 (hr - 4, hy - 70), (-hr + 4, hy - 70)], tension=0.35), (58, 38, 32), 0)
    # vành mũ phía trước + chóp mũ
    br = skia.Path(); cx = fx * 0.3
    br.moveTo(cx - 150, hy - 64); br.quadTo(cx, hy - 6, cx + 150, hy - 64); br.quadTo(cx, hy - 34, cx - 150, hy - 64); br.close()
    shape(cv, br, (226, 192, 134), 5)
    crown = skia.Path(); crown.moveTo(cx - 76, hy - 62)
    crown.cubicTo(cx - 80, hy - 150, cx + 80, hy - 150, cx + 76, hy - 62); crown.quadTo(cx, hy - 50, cx - 76, hy - 62); crown.close()
    shape(cv, crown, lingrad((0, hy - 140), (0, hy - 60), (236, 206, 150), (206, 168, 108)), 5)
    bd = skia.Path(); bd.moveTo(cx - 77, hy - 76); bd.quadTo(cx, hy - 62, cx + 77, hy - 76)
    bd.lineTo(cx + 76, hy - 62); bd.quadTo(cx, hy - 50, cx - 76, hy - 62); bd.close()
    shape(cv, bd, (236, 92, 140), 4)
    for k in range(-3, 4):   # vân cói
        cv.drawLine(cx + k * 20, hy - 100 + abs(k) * 4, cx + k * 22, hy - 80, stroke((190, 150, 96), 2.5))
    # mặt
    ey = hy + 14
    for s in (-1, 1): draw_eye(cv, fx + s * 31, ey, p["eyes"], p["look"], 0.92, lash=True)
    draw_brows(cv, fx, ey - 29, p["brows"], 31)
    pn = skia.Path(); pn.moveTo(fx + 2, hy + 34); pn.quadTo(fx + 6, hy + 40, fx, hy + 42)
    cv.drawPath(pn, stroke(SKIN_D, 3.5))
    for s in (-1, 1): cv.drawPath(oval(fx + s * 50, hy + 42, 15, 9), fill(CHEEK, 95))
    draw_mouth(cv, fx, hy + 54, p["mouth"], p["mshape"], 24)


# ------------------------------------------------------------------ toàn thân
def draw(cv, who, p):
    d = DIM[who]
    cv.save()
    shiver = p.get("shiver", 0)
    sx = math.sin(p.get("_t", 0) * 60) * 2.5 * shiver
    cv.translate(p["x"] + sx, p["y"] - p["hop"])
    sq = p["squash"]
    cv.scale(p["face"] * p["s"] * (1 + sq * 0.12), p["s"] * (1 - sq * 0.12))
    # bóng dưới chân được vẽ bởi cảnh (draw_shadow)
    walk, stride, cr = p["walk"], p["stride"], p["crouch"]
    bob = abs(math.sin(walk * 2 * math.pi)) * -6 * stride
    if who == "do":
        for s in (-1, 1): draw_leg(cv, d, s, walk, stride, cr, (255, 255, 255), (230, 60, 60))
    else:
        for s in (-1, 1): draw_leg(cv, d, s, walk, stride, cr, None, (255, 120, 170))
    cv.translate(0, bob + cr * 30)
    cv.rotate(p["lean"], 0, d["hip"])
    (body_do if who == "do" else body_xu)(cv, d, p)
    cv.save()
    cv.rotate(p["head_tilt"], 0, d["neck"])
    (head_do if who == "do" else head_xu)(cv, d, p)
    cv.restore()
    sleeve = (98, 102, 110) if who == "do" else (44, 86, 196)
    for side, key in ((-1, "l"), (1, "r")):
        draw_arm(cv, d, side, p["hands"][key], sleeve, 0.42 if who == "do" else 0.3, puff=(who == "xu"))
    if p.get("helmet"):
        import ve_tap03; ve_tap03.helmet(cv, who, p)
    cv.restore()


def draw_shadow(cv, x, y, s=1.0, hop=0, a=70):
    k = 1 / (1 + hop / 120)
    cv.drawPath(oval(x, y + 2, 70 * s * k, 13 * s * k), fill((0, 0, 0), a * k))


if __name__ == "__main__":
    import numpy as np
    from PIL import Image
    W, H = 2400, 560
    surf = skia.Surface(W, H); cv = surf.getCanvas(); cv.clear(skia.Color(120, 190, 140))
    import dien_xuat as dx
    poses = ["idle", "point", "wave", "cheer", "cheeks", "think", "shrug", "hips", "cold", "whisper", "scared", "laugh"]
    for i, g in enumerate(poses):
        who = "do" if i % 2 == 0 else "xu"
        p = dx.gesture_pose(who, g, 0.6, amp=0.7)
        p["x"], p["y"] = 100 + i * 195, 520; p["s"] = 0.95
        draw_shadow(cv, p["x"], p["y"])
        draw(cv, who, p)
        text(cv, g, p["x"], 40, 30, (255, 255, 255), 6)
    Image.fromarray(to_array(surf)).save("sheet.png"); print("sheet.png")
