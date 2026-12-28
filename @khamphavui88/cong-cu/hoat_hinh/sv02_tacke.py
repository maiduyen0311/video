"""Dàn cảnh Sinh vật Tập 2: TRUY TÌM BẬC THẦY ĐỔI MÀU (tacke01). Kiểu hình vẽ tay (phim_ve).
python dung_phim.py tacke01 sv02_tacke preview 20 90 ...
Hình: tacke01/hinh/san/ (cắt từ hình Flow bằng cat_hinh_flow.py) + cong-cu/nhan_vat_ve/ (tư thế Đô Xu)."""
import math, random
import skia
from ve import *
from phim_ve import *
import phim_ve as PV

KIEU = "ve"
CAPTION = False                             # chỉ có tiếng nói, không hiện chữ thoại
WARP_SFX = False                            # bỏ tiếng "phù" khi chuyển đoạn
ZOOM = False                                # máy quay không phóng to: chuyển cảnh bằng hòa dần + trôi nhẹ
PV.PROP_K.update({n: 0.75 for n in ("t2", "t4", "t5", "t6", "t8", "t9")})   # con vật nhỏ lại 25%
THANLAN = mm(m_sat(0.12), m_mul(0.92, 38, (1.05, 1.0, 0.9)))            # thằn lằn nhà: xám be nhạt
GW = 230                                    # chiều dài con thằn lằn trên tường
W, H = 1920, 1080
GY = 1055                                   # chân các bạn nhỏ
HD, HX = 540, 455                           # chiều cao Đô, Xu (cảnh vừa)

# ------------------------------------------------------------------ cuốn sổ dán hình (5 ô)
SLOTS = [(444, 330, -8), (824, 744, 5), (1360, 620, -8), (1692, 326, 5), (1756, 820, 5)]   # tâm ô, độ nghiêng (ảnh d2 gốc)
STICK = [("t2", "MẮT XOAY", None), ("t4", "ĐỔI MÀU", None), ("t3", "LƯỠI THẦN TỐC", None), ("t8", "CHÂN KẸP", None), ("t2", "PHÁT SÁNG", "uv")]
FILL = {}                                    # ô k -> thời điểm dán


def sticker(cv, k, t, tf, s_world):
    x, y, r = SLOTS[k]; name, lab, col = STICK[k]
    a = t - tf; kk = eback(a / 0.45) if a < 0.45 else 1
    cv.save(); cv.translate(x, y); cv.rotate(r); cv.scale(kk * (1 + 0.5 * max(0, 1 - a / 0.25)), kk * (1 + 0.5 * max(0, 1 - a / 0.25)))
    cv.drawPath(rrect(-150, -150, 150, 150, 26), fill((0, 0, 0), 50))
    cv.drawPath(rrect(-158, -160, 148, 146, 26), fill((255, 255, 252)))
    cv.drawPath(rrect(-158, -160, 148, 146, 26), stroke((235, 170, 60), 8))
    sprite(cv, name, -5, -30, w=250, ay=0.5, cf=cf_of(COLOR[col]) if col else None, maxdim=700)
    if col == "uv": glow_dots(cv, -5 - 125, -30 - 250 * 1149 / 2139 / 2, 250 / 2139, t)
    text(cv, lab, -5, 122, 34 if len(lab) < 10 else 28, (150, 70, 20))
    cv.restore()


def book(S, t_in, t_out, x=960, y=520, w=1350, fill_k=None, t_fill=None, hi=()):
    """Sổ dán hình (lớp trên cùng). fill_k: ô được dán lúc t_fill (kèm lấp lánh). hi: [(k, t)] nhấn ô."""
    if fill_k is not None:
        FILL[fill_k] = t_fill; S.sfx.append((t_fill, "sparkle", 0.7)); S.sfx.append((t_fill + 0.05, "pop", 0.5))
    def f(cv, t):
        if not (t_in <= t < t_out + 0.4): return
        k = eback((t - t_in) / 0.45) * (1 - smooth((t - t_out) / 0.4))
        if k <= 0.01: return
        def deco(c, tt, s):
            for j in range(5):
                if FILL.get(j, 1e9) <= tt: sticker(c, j, tt, FILL[j], s)
            for j, th in hi:
                if 0 <= tt - th < 1.6:
                    sx_, sy_, _ = SLOTS[j]; c.drawCircle(sx_, sy_, 200 + 12 * math.sin((tt - th) * 9), stroke((255, 210, 0), 16, 230))
        cv.drawRect(skia.Rect(0, 0, W, H), fill((0, 0, 0), int(90 * k)))
        sprite(cv, "d2", x, y, w=w * k, ay=0.5, rot=-2 + 1.2 * math.sin(t * 1.3), deco=deco, t=t, maxdim=2200)
        if fill_k is not None:
            sx_, sy_, _ = SLOTS[fill_k]; sc = w / 2194
            sparkles(cv, x + (sx_ - 1097) * sc, y + (sy_ - 589) * sc, t, t_fill, n=14, r=220)
    S.over.append(f)


# ------------------------------------------------------------------ chi tiết vẽ thêm trên tắc kè hoa (tọa độ ảnh t2 gốc)
EYE = (430, 250)            # tâm con mắt
SNOUT = (160, 330)          # chóp mõm
CREST = [(250, 300), (262, 236), (290, 180), (330, 132), (385, 96), (445, 70), (510, 56), (575, 58), (630, 80), (668, 120)]


def eye_deco(look, blink=(), closed=None):
    """look(t) -> (dx, dy) -1..1 hướng con ngươi. blink: các thời điểm chớp. closed(t) -> 0..1 nhắm mắt."""
    def f(cv, t, s):
        ex, ey = EYE
        dx, dy = look(t)
        cv.drawCircle(ex, ey, 30, fill((196, 205, 92)))
        cv.drawCircle(ex, ey, 30, stroke((70, 80, 30), 3, 120))
        px, py = ex + dx * 22, ey + dy * 22
        cv.drawCircle(px, py, 14, fill((20, 20, 15))); cv.drawCircle(px - 4, py - 5, 4.5, fill((255, 255, 255)))
        c = closed(t) if closed else 0
        for tb in blink:
            u = (t - tb) / 0.28
            if 0 <= u <= 1: c = max(c, math.sin(math.pi * u))
        if c > 0.02:
            cv.save(); cv.translate(ex, ey); cv.scale(1, max(0.02, c))
            cv.drawCircle(0, 0, 84, fill((122, 176, 86))); cv.drawCircle(0, 0, 84, stroke((60, 80, 40), 5))
            cv.restore()
            if c > 0.9: cv.drawPath(P([(ex - 70, ey + 4), (ex, ey + 22), (ex + 70, ey + 4)], closed=False), stroke((50, 60, 30), 6))
    return f


def glow_dots(cv, ox, oy, sc, t, k=1.0):
    """Các u xương phát sáng xanh trên mũ đầu (ox,oy: góc ảnh t2, sc: tỉ lệ)."""
    for i, (x, y) in enumerate(CREST):
        fl = 0.75 + 0.25 * math.sin(t * 5 + i * 1.3)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(0.45, 0.9, 1.0, 0.85 * k * fl))
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22 * sc + 3))
        cv.drawCircle(ox + x * sc, oy + y * sc, (26 * sc + 3) * 1.6, p)
        cv.drawCircle(ox + x * sc, oy + y * sc, 11 * sc + 1.5, fill((210, 250, 255), int(255 * k)))


def glow_deco(t_on, t_off=1e9):
    def f(cv, t, s):
        if t < t_on or t > t_off + 0.5: return
        k = smooth((t - t_on) / 0.8) * (1 - smooth((t - t_off) / 0.5))
        glow_dots(cv, 0, 0, 1.0, t, k)
    return f


def tongue_deco(t0, target, out=0.12, back=0.16, prey=None, hold=0.0):
    """Lưỡi phóng từ chóp mõm tới target (tọa độ ảnh gốc), dính mồi rồi rút về. prey: tên ảnh con mồi."""
    def f(cv, t, s):
        a = t - t0
        if a < 0 or a > out + hold + back + 0.05: return
        if a < out: u = eout(a / out)
        elif a < out + hold: u = 1
        else: u = 1 - smooth((a - out - hold) / back)
        sx, sy = SNOUT; tx, ty = target
        ex, ey = sx + (tx - sx) * u, sy + (ty - sy) * u
        pth = skia.Path(); pth.moveTo(sx + 20, sy); pth.lineTo(ex, ey)
        cv.drawPath(pth, stroke((150, 50, 70), 30)); cv.drawPath(pth, stroke((235, 110, 130), 22))
        cv.drawCircle(ex, ey, 34, fill((150, 50, 70))); cv.drawCircle(ex, ey, 28, fill((240, 120, 140)))
        cv.drawCircle(ex - 8, ey - 8, 8, fill((255, 200, 210)))
        if prey and a >= out:
            sprite(cv, prey, ex - 40, ey + 10, w=430, ax=0.3, ay=0.6, maxdim=600)
    return f


def lick_deco(t0, eye=(266, 630), dur=0.9):
    """Tắc kè thè lưỡi liếm mắt (ảnh t1)."""
    def f(cv, t, s):
        a = (t - t0) / dur
        if not (0 <= a <= 1): return
        ex, ey = eye; ang = math.radians(-60 + 120 * a); L = 110 * math.sin(math.pi * a)
        x0, y0 = 40, 640; tx, ty = ex + 60 * math.cos(ang) - 30, ey - 70 * math.sin(ang)
        pth = skia.Path(); pth.moveTo(x0, y0); pth.quadTo(ex - 120, ey + 60, tx, ty)
        cv.drawPath(pth, stroke((150, 50, 70), 34, int(255 * min(1, L / 40)))); cv.drawPath(pth, stroke((235, 110, 130), 26, int(255 * min(1, L / 40))))
    return f


def flower_bubble(cv, t, t0, t1, x, y):
    """Bong bóng suy nghĩ của Xu: tắc kè hoa mặc áo bông."""
    if not (t0 <= t < t1 + 0.3): return
    k = eback((t - t0) / 0.4) * (1 - smooth((t - t1) / 0.3))
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    for i, (bx, by, br) in enumerate(((-260, 250, 18), (-220, 200, 28))):
        cv.drawCircle(bx, by, br, fill((255, 255, 255))); cv.drawCircle(bx, by, br, stroke((90, 90, 110), 5))
    cv.drawOval(skia.Rect(-250, -150, 250, 160), fill((255, 255, 255))); cv.drawOval(skia.Rect(-250, -150, 250, 160), stroke((90, 90, 110), 6))
    cv.saveLayer(None)
    sprite(cv, "t2", 0, 10, w=400, ay=0.5, cf=cf_of(mm(m_hue(70), m_sat(0.9))), maxdim=700)
    rnd = random.Random(3); p = skia.Paint(AntiAlias=True); p.setBlendMode(skia.BlendMode.kSrcATop)
    for i in range(70):
        fx, fy = rnd.uniform(-200, 200), rnd.uniform(-110, 120); c = rnd.choice([(240, 90, 160), (255, 255, 255), (250, 200, 60), (150, 90, 220)])
        p.setColor(skia.Color(*c))
        for j in range(5):
            an = j * 2 * math.pi / 5; cv.drawCircle(fx + 7 * math.cos(an), fy + 7 * math.sin(an), 5.5, p)
    cv.restore()
    cv.restore()


def africa(cv, x, y, sc, t, t0, t_mad, dur):
    """Bản đồ châu Phi + Madagascar (vẽ tay đơn giản)."""
    a = t - t0
    if not (0 <= a < dur): return
    k = eback(a / 0.45) * (1 - smooth((a - dur + 0.35) / 0.35))
    AF = [(-17, 21), (-16, 12), (-12, 6), (-8, 4.5), (-3, 5), (5, 6), (9, 4), (9.5, 1), (12, -5), (13, -12), (12, -18), (15, -27), (18, -34.5),
          (20, -35), (26, -34), (30, -31), (33, -26), (35, -22), (40, -16), (40.5, -11), (39, -5), (42, -1), (48, 5), (51, 11.5), (44, 11),
          (43, 12.5), (38, 18), (35, 23), (33, 28), (32, 31), (25, 32), (20, 31), (15, 32.5), (10, 34), (10, 37), (3, 37), (-2, 35),
          (-6, 35.8), (-10, 30), (-13, 27)]
    MG = [(49.3, -12), (50.5, -15.5), (49.5, -17), (48, -22), (47, -25), (45, -25.5), (43.5, -22), (44, -18), (46, -16), (47.5, -14)]
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    cv.drawPath(rrect(-420, -380, 420, 400, 40), fill((0, 0, 0), 60))
    cv.drawPath(rrect(-430, -390, 410, 390, 40), fill((170, 215, 235)))
    cv.drawPath(rrect(-430, -390, 410, 390, 40), stroke((255, 255, 255), 10))
    pj = lambda p: ((p[0] - 17) * sc, -(p[1] + 2) * sc)
    cv.drawPath(P([pj(p) for p in AF], tension=0.2), fill((235, 205, 140))); cv.drawPath(P([pj(p) for p in AF], tension=0.2), stroke((120, 90, 50), 5))
    text(cv, "CHÂU PHI", -20, -10, 46, (120, 80, 30))
    if t >= t_mad:
        u = t - t_mad; mg = P([pj(p) for p in MG], tension=0.3)
        cv.drawPath(mg, fill((90, 200, 90))); cv.drawPath(mg, stroke((30, 100, 30), 5))
        mx, my = pj((47, -19)); r = 30 + 60 * ((u * 0.8) % 1)
        cv.drawCircle(mx, my, r, stroke((230, 50, 50), 6, int(255 * (1 - (u * 0.8) % 1))))
        cv.save(); cv.translate(mx + 10, my + 120); cv.scale(eback(u / 0.4), eback(u / 0.4))
        cv.drawPath(rrect(-170, -42, 170, 26, 16), fill((230, 60, 60))); text(cv, "MADAGASCAR", 0, 2, 40, (255, 255, 255))
        cv.restore()
    else:
        cv.drawPath(P([pj(p) for p in MG], tension=0.3), fill((235, 205, 140))); cv.drawPath(P([pj(p) for p in MG], tension=0.3), stroke((120, 90, 50), 5))
    cv.restore()


def eye_panel(cv, t, t0, t1, mode_fn):
    """Bảng hai con mắt xoay riêng. mode_fn(t) -> ((dx1,dy1),(dx2,dy2))."""
    if not (t0 <= t < t1 + 0.35): return
    k = eback((t - t0) / 0.4) * (1 - smooth((t - t1) / 0.35))
    cv.save(); cv.translate(1470, 300); cv.scale(k, k)
    cv.drawPath(rrect(-330, -170, 330, 190, 36), fill((255, 252, 235))); cv.drawPath(rrect(-330, -170, 330, 190, 36), stroke((60, 140, 60), 9))
    (a1, a2) = mode_fn(t)
    for j, (dx, dy) in enumerate((a1, a2)):
        cx = -150 + 300 * j
        for r, c in ((112, (70, 140, 60)), (95, (110, 180, 80)), (78, (150, 200, 90)), (60, (180, 210, 100))):
            cv.drawCircle(cx + dx * (112 - r) * 0.6, dy * (112 - r) * 0.6, r, fill(c)); cv.drawCircle(cx + dx * (112 - r) * 0.6, dy * (112 - r) * 0.6, r, stroke((50, 90, 40), 3))
        cv.drawCircle(cx + dx * 52, dy * 52, 24, fill((20, 20, 20))); cv.drawCircle(cx + dx * 52 - 7, dy * 52 - 8, 7, fill((255, 255, 255)))
    text(cv, "MẮT TRÁI", -150, 165, 30, (60, 110, 50)); text(cv, "MẮT PHẢI", 150, 165, 30, (60, 110, 50))
    cv.restore()


def crystals(cv, t, t0, t1, t_wide):
    """Tinh thể trong da: sát nhau -> xanh; giãn ra -> vàng cam đỏ."""
    if not (t0 <= t < t1 + 0.35): return
    k = eback((t - t0) / 0.4) * (1 - smooth((t - t1) / 0.35))
    u = smooth((t - t_wide) / 1.6) if t >= t_wide else 0
    cv.save(); cv.translate(560, 330); cv.scale(k, k)
    col = mix((60, 150, 240), (245, 120, 40), u)
    cv.drawPath(rrect(-400, -230, 400, 250, 36), fill((25, 30, 45)))
    cv.drawPath(rrect(-400, -230, 400, 250, 36), stroke(col, 10))
    gap = 46 + 34 * u
    for i in range(-4, 5):
        for j in range(-2, 3):
            x, y = i * gap + (j % 2) * gap / 2, j * gap * 0.85 - 10
            if abs(x) > 360 or abs(y) > 160: continue
            cv.drawCircle(x, y, 17, fill((235, 240, 250))); cv.drawCircle(x - 5, y - 5, 6, fill((255, 255, 255)))
    cv.drawRect(skia.Rect(-380, 175, 380, 225), fill(col))
    text(cv, "GIÃN RA → VÀNG, CAM, ĐỎ" if u > 0.5 else "SÁT NHAU → XANH", 0, 214, 38, (255, 255, 255))
    text(cv, "TINH THỂ TRONG DA", 0, -180, 40, (255, 230, 120))
    cv.restore()


def soap_bubble(cv, t, t0, t1, x, y):
    if not (t0 <= t < t1): return
    a = t - t0; k = eback(a / 0.5) * (1 - smooth((a - (t1 - t0) + 0.4) / 0.4)); r = 150 * k
    yy = y - 40 * a
    sh = skia.GradientShader.MakeSweep(x, yy, [skia.Color(255, 120, 200, 110), skia.Color(120, 200, 255, 110), skia.Color(255, 240, 120, 110),
                                             skia.Color(140, 255, 160, 110), skia.Color(255, 120, 200, 110)], localMatrix=skia.Matrix.RotateDeg(a * 120, (x, yy)))
    p = skia.Paint(AntiAlias=True, Shader=sh)
    cv.drawCircle(x, yy, r, p); cv.drawCircle(x, yy, r, stroke((255, 255, 255), 4, 200))
    cv.drawOval(skia.Rect(x - r * 0.55, yy - r * 0.65, x - r * 0.1, yy - r * 0.35), fill((255, 255, 255), 170))


def temp_overlay(cv, t, keys):
    """Phủ màu lạnh/nóng: keys [(t0, t1, 'lanh'|'nong')]."""
    for t0, t1, kind in keys:
        if t0 <= t < t1 + 0.6:
            k = smooth((t - t0) / 0.6) * (1 - smooth((t - t1) / 0.6))
            if kind == "lanh":
                cv.drawRect(skia.Rect(0, 0, W, H), fill((70, 120, 220), int(70 * k)))
                for i in range(40):
                    sx = (i * 197 + t * 60) % W; sy = (i * 131 + t * 90 * (1 + i % 3)) % H
                    cv.drawCircle(sx, sy, 4 + i % 3, fill((255, 255, 255), int(200 * k)))
            else:
                cv.drawRect(skia.Rect(0, 0, W, H), radgrad((1700, 120), 1100, (255, 220, 80), (255, 140, 40), int(140 * k), 0))
                cv.drawCircle(1700, 120, 90 + 6 * math.sin(t * 4), fill((255, 230, 90), int(230 * k)))


def flashlight(cv, t, x0, y0, x1, y1, t_on, t_uv, t_off=1e9):
    if t < t_on or t > t_off: return
    k = smooth((t - t_on) / 0.3)
    uv = smooth((t - t_uv) / 0.4) if t >= t_uv else 0
    col = mix((255, 250, 210), (170, 80, 255), uv)
    ang = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0) * 1.25; wd = 330
    pth = skia.Path(); pth.moveTo(x0, y0)
    pth.lineTo(x0 + L * math.cos(ang) - wd * math.sin(ang), y0 + L * math.sin(ang) + wd * math.cos(ang))
    pth.lineTo(x0 + L * math.cos(ang) + wd * math.sin(ang), y0 + L * math.sin(ang) - wd * math.cos(ang)); pth.close()
    p = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(x0, y0), (x1, y1)], [skia.Color(*col, int(170 * k)), skia.Color(*col, int(40 * k))]))
    p.setBlendMode(skia.BlendMode.kScreen); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18))
    cv.drawPath(pth, p)


def fly(cv, t, t0, t1, cx, cy):
    """Con ruồi bay vòng vòng (chấm đen + cánh)."""
    if not (t0 <= t < t1): return
    x = cx + 120 * math.sin(t * 5.3) + 50 * math.sin(t * 13); y = cy + 70 * math.cos(t * 4.1) + 30 * math.sin(t * 17)
    w = 9 + 5 * math.sin(t * 90)
    cv.drawOval(skia.Rect(x - 16, y - 8 - w, x - 2, y), fill((210, 230, 255), 200)); cv.drawOval(skia.Rect(x + 2, y - 8 - w, x + 16, y), fill((210, 230, 255), 200))
    cv.drawOval(skia.Rect(x - 11, y - 7, x + 11, y + 7), fill((30, 30, 30)))


def eggs(cv, t, cx, cy, t_lay, n, t_cover, t_hatch, babies_out):
    """Ổ trứng: hiện dần n trứng, lấp đất, (nhiều tháng sau) nứt và nở."""
    if t < t_lay: return
    if t > babies_out + 2.5:
        k = 1 - smooth((t - babies_out - 2.5) / 1.0)
        if k <= 0: return
        cv.saveLayerAlpha(None, int(255 * k))
    cv.drawOval(skia.Rect(cx - 230, cy - 60, cx + 230, cy + 60), fill((70, 45, 25)))
    cv.drawOval(skia.Rect(cx - 230, cy - 60, cx + 230, cy + 60), stroke((40, 25, 10), 5))
    covered = t_cover <= t < t_hatch
    m = min(n, int((t - t_lay) / 0.12) + 1)
    rnd = random.Random(5)
    pos = [(cx + rnd.uniform(-170, 170), cy + rnd.uniform(-30, 30)) for _ in range(n)]
    pos.sort(key=lambda p: p[1])
    if not covered:
        for i, (x, y) in enumerate(pos[:m]):
            hatched = t >= t_hatch + 0.5 + i * 0.05
            if hatched and t > babies_out: continue
            cv.drawOval(skia.Rect(x - 22, y - 30, x + 22, y + 26), fill((248, 244, 228)))
            cv.drawOval(skia.Rect(x - 22, y - 30, x + 22, y + 26), stroke((150, 130, 100), 3))
            if t >= t_hatch:
                cv.drawPath(P([(x - 18, y - 4), (x - 8, y - 12), (x, y - 2), (x + 8, y - 12), (x + 18, y - 4)], closed=False, smooth=False), stroke((90, 70, 50), 3))
    if t >= t_cover:
        k = smooth((t - t_cover) / 0.8) * (1 - smooth((t - t_hatch + 0.6) / 0.6))
        cv.drawOval(skia.Rect(cx - 240, cy - 66, cx + 240, cy + 64), fill((120, 85, 50), int(255 * k)))
        for i in range(30):
            rx = cx + ((i * 73) % 440) - 220; ry = cy + ((i * 37) % 100) - 50
            cv.drawCircle(rx, ry, 6 + i % 4, fill((90, 60, 35), int(255 * k)))
    if t > babies_out + 2.5: cv.restore()


def threat(cv, t, t0, t1, t_red):
    if not (t0 <= t < t1 + 0.35): return
    k = eback((t - t0) / 0.4) * (1 - smooth((t - t1) / 0.35))
    cv.save(); cv.translate(W / 2, 360); cv.scale(k, k)
    cv.drawPath(rrect(-560, -230, 560, 250, 40), fill((255, 250, 238))); cv.drawPath(rrect(-560, -230, 560, 250, 40), stroke((200, 70, 50), 10))
    for i in range(10):
        x = -420 + (i % 5) * 210; y = -90 + (i // 5) * 170
        red = i < 4 and t >= t_red + i * 0.3
        m = mm(m_sat(0.2), m_mul(0.8, 20, (1.4, 0.55, 0.5))) if red else COLOR["goc"]
        sprite(cv, "t2", x, y, w=170, ay=0.5, cf=cf_of(m) if red else None, maxdim=500)
        if red:
            u = t - t_red - i * 0.3; cv.drawCircle(x + 70, y - 50, 24 * eback(u / 0.3), fill((220, 40, 40)))
            text(cv, "!", x + 70, y - 38, 34, (255, 255, 255))
    text(cv, "CỨ 10 LOÀI THÌ GẦN 4 LOÀI BỊ ĐE DỌA", 0, 220, 42, (190, 50, 40))
    cv.restore()


def measure_bar(cv, x0, x1, y, lab, t, t0, dur, col=(255, 255, 255)):
    a = t - t0
    if not (0 <= a < dur): return
    k = smooth(a / 0.6) * (1 - smooth((a - dur + 0.3) / 0.3)); xe = x0 + (x1 - x0) * smooth(a / 0.6)
    cv.drawLine(x0, y, xe, y, stroke((0, 0, 0), 14, int(120 * k))); cv.drawLine(x0, y, xe, y, stroke(col, 8, int(255 * k)))
    for xx in (x0, xe): cv.drawLine(xx, y - 22, xx, y + 22, stroke(col, 8, int(255 * k)))
    label(cv, lab, (x0 + x1) / 2, y - 60, t, t0 + 0.3, dur - 0.3, size=44, bg=(200, 80, 40), rot=0)


def amb(S, kind, t0, t1, seed=1):
    """Âm nền rừng: chim hót (ngày) / dế kêu (đêm)."""
    rnd = random.Random(seed); t = t0 + rnd.uniform(0.3, 1.5)
    while t < t1:
        if kind == "ngay":
            for j in range(rnd.randint(2, 4)): S.sfx.append((t + j * 0.13, "chirp", rnd.uniform(0.12, 0.25)))
            t += rnd.uniform(1.8, 4.0)
        else:
            S.sfx.append((t, "cricket", rnd.uniform(0.2, 0.35))); t += rnd.uniform(0.9, 2.2)


def leaves_wind(cv, t, t0, t1):
    if not (t0 <= t < t1): return
    k = smooth((t - t0) / 0.6) * (1 - smooth((t - t1 + 0.6) / 0.6))
    for i in range(14):
        ph = (t * (0.25 + 0.05 * (i % 4)) + i * 0.137) % 1
        x = -100 + ph * (W + 200); y = 120 + (i * 83) % 700 + 40 * math.sin(t * 2 + i)
        cv.save(); cv.translate(x, y); cv.rotate(t * 120 + i * 40)
        cv.drawOval(skia.Rect(-18, -8, 18, 8), fill((110, 160, 60), int(220 * k))); cv.restore()


# ================================================================== dàn cảnh
def build(ep):
    S = {s.id: s for s in ep.secs}

    # -------------------------------------------------------------- INTRO: chiếc lá nháy mắt
    def _doan0():
        s = S["INTRO"]; s.scene = nen("n3", ken=10); s.amb = "forest"; amb(s, "ngay", 0, s.t1 + 1)
        c = Prop(s, "t2", 1060, 560, 1500).color(0, "la", 0.01)
        t_blink = s.L(0)["t0"] - 0.7
        look = lambda t: ((math.sin(t * 2.2), math.cos(t * 1.7) * 0.7) if t < s.L(1)["t0"] else (-0.9, 0.1))
        c.deco.append(eye_deco(look, blink=(t_blink, t_blink + 0.45, s.L(0)["t1"] - 0.2)))
        hx, hy = c.world(0, *EYE)
        s.cam(0, 2.3, hx + 40, hy + 60, 0.01)
        s.cam(s.L(0)["t0"] + 0.3, 1.0, W / 2, H / 2, 1.6)
        do, xu = kids(s, (560, GY, HD), (300, GY, HX))
        xu.show(-1, False).show(s.L(0)["t0"] + 0.4); do.show(-1, False).show(s.L(1)["t0"])
        tc = s.cue("đổi màu")
        c.color(tc, "do", 0.5).color(tc + 0.7, "sang", 0.5).color(tc + 1.4, "goc", 0.6)
        s.over.append(lambda cv, t, tc=tc: sparkles(cv, 1000, 420, t, tc, n=16, r=320))
        s.sfx += [(t_blink, "boing", 0.35), (tc, "sparkle", 0.6)]
        s.trans = "mo"

    _doan0()

    # -------------------------------------------------------------- S01: tắc kè trên tường nhà
    def _doan1():
        s = S["S01"]; s.scene = nen("n1")
        G = (1480, 400)                                     # chỗ con thằn lằn trên tường
        cfl = THANLAN
        gk = Prop(s, "t1", G[0], G[1], GW, rot=90).color(0, cfl, 0.01)          # đầu hướng lên
        gk.clip = (0, 0, 1520, 1153)
        tail = Prop(s, "t1", G[0], G[1], GW, rot=90).color(0, cfl, 0.01); tail.clip = (1520, 0, 2141, 1153); tail.breathe = False
        do, xu = kids(s, (1020, GY, HD), (760, GY, HX))       # đứng gần tường, quay mặt vô con thằn lằn
        for k in (0, 1):
            tt = s.start + 0.3 + k * 0.8; s.sfx.append((tt, "thanlan", 0.8))
            s.over.append(lambda cv, t, tt=tt: bubble_text(cv, G[0] - 60, G[1] - 210, "CHẮC CHẮC!", t, tt, 1.0, size=48))
        tt = s.L(0)["t1"] + 0.1
        s.sfx.append((tt, "thanlan", 0.5))
        # hai anh em quay vô tường, chỉ lên con thằn lằn (hình Flow do_chi, xu_chi)
        xu.pose(s.start, "xu_chi", s.L(1)["t1"] + 0.2); do.pose(s.start, "do_chi", s.L(2)["t1"] + 0.2)
        do.pose(s.L(5)["t0"], "do_chi", s.L(5)["t1"] + 0.2); do.pose(s.L(10)["t0"], "do_chi", s.L(10)["t1"] + 0.2)
        xu.pose(s.L(6)["t0"], "xu_chi", s.L(6)["t1"] + 0.2)
        t_ten = s.cue("Con này")
        s.over.append(lambda cv, t, a=t_ten: label(cv, "THẰN LẰN", G[0], G[1] + 200, t, a, 7.5, bg=(110, 110, 140)))
        t_hoa = s.cue("tắc kè hoa", after=s.L(3)["t0"])
        ch = Prop(s, "t2", 1560, 830, 620, t_in=t_hoa, t_out=s.L(4)["t1"]); ch.z = 3
        s.over.append(lambda cv, t, a=t_hoa: label(cv, "TẮC KÈ HOA", 1560, 660, t, a, s.L(4)["t1"] - a, bg=(40, 150, 70)))
        s.over.append(lambda cv, t, a=t_hoa: label(cv, "≠", 1250, 420, t, a + 0.3, s.L(4)["t1"] - a - 0.3, size=90, bg=(230, 80, 60), rot=0))
        # bàn chân dính
        t_chan = s.cue("bàn chân")
        gk.move(s.L(5)["t0"], y=G[1] - 30, dur=3); tail.move(s.L(5)["t0"], y=G[1] - 30, dur=3)
        def foot(cv, t):
            sprite(cv, "t1", 0, 0, w=2141 * 0.75, ax=560 / 2141, ay=150 / 1153, rot=0, cf=cf_of(cfl))
            for i in range(-9, 10):
                for j in range(4): cv.drawLine(i * 18, 60 + j * 24, i * 18 + 6, 78 + j * 24, stroke((90, 90, 110), 2, 150))
        s.over.append(lambda cv, t, a=t_chan: magnifier(cv, 560, 360, 230, t, a, s.L(5)["t1"] + 0.4, foot, handle=(-1, 1)))
        s.over.append(lambda cv, t, a=s.cue("lông"): label(cv, "VÔ SỐ SỢI LÔNG NHỎ XÍU", 560, 650, t, a, 3.0, size=40, bg=(60, 90, 160)))
        # rụng đuôi
        t_bo = s.cue("bỏ luôn")
        gk.move(t_bo + 0.4, y=G[1] - 110, dur=0.9).sway(t_bo + 0.4, t_bo + 1.4, 6, 0.3)
        tail.shake(t_bo + 0.4, s.L(8)["t1"], 7)
        s.sfx.append((t_bo + 0.35, "pop", 0.6))
        t_moc = s.cue("mọc ra")
        tail.fade(t_moc - 0.6, 0.0, 0.6)
        newt = Prop(s, "t1", G[0], G[1] - 110, GW, rot=90, t_in=t_moc).color(0, cfl, 0.01); newt.pop_in = None
        newt.alpha = [(-1e9, 0.0, 0), (t_moc, 1.0, 0.8)]; newt.clip = (1520, 0, 2141, 1153); newt.breathe = False
        s.over.append(lambda cv, t, a=t_moc: label(cv, "ĐUÔI MỚI MỌC LẠI", G[0] + 20, 210, t, a, 2.4, size=42, bg=(40, 150, 70)))
        # liếm mắt
        t_liem = s.cue("liếm")
        licks = (lick_deco(t_liem - 0.2, dur=1.1), lick_deco(t_liem + 1.0, dur=1.0))
        gk.deco += list(licks)
        def head(cv, t):                                    # kính lúp: cận mặt thằn lằn đang liếm mắt
            sprite(cv, "t1", 0, 0, w=2141 * 0.62, ax=300 / 2141, ay=600 / 1153, cf=cf_of(cfl), t=t,
                   deco=lambda c, tt, sc: [f(c, tt, sc) for f in licks])
        s.over.append(lambda cv, t, a=s.L(10)["t0"]: magnifier(cv, 1640, 660, 230, t, a, s.L(11)["t1"], head, handle=(1, 1)))
        # bản đồ
        t_phi = s.cue("châu Phi"); t_mad = s.cue("Madagascar", after=t_phi)
        s.over.append(lambda cv, t: africa(cv, t=t, x=1350, y=470, sc=7.4, t0=t_phi - 0.3, t_mad=t_mad, dur=s.L(13)["t1"] - t_phi + 0.2))
        # sổ dán hình
        t_so = s.cue("Thử thách"); do.pose(t_so, "p7", s.L(14)["t1"])
        book(s, t_so + 0.2, s.L(14)["t1"] + 0.2, x=1250, y=470, w=1100)
        # máy thời gian
        t_may = s.cue("Máy thời gian"); t_di = s.cue("đi!", after=t_may)
        mt = Prop(s, "d1", 1500, 760, 560, t_in=t_may); mt.shake(t_di, s.t1 + 1, 5)
        mt.move(t_may, 1500, 760, 560)
        xu.pose(t_may - 1, "xu_nhay", t_di)
        for k_ in (do, xu): k_.hop(t_di - 0.1, 140); k_.show(t_di + 0.25, False)
        s.sfx.append((t_di, "boing", 0.4)); s.trans = "may"

    _doan1()

    # -------------------------------------------------------------- S02: trốn tìm trong rừng
    def _doan2():
        s = S["S02"]; s.scene = nen("n2", ken=12); s.amb = "forest"; amb(s, "ngay", s.start, s.t1 + 1, 2)
        mt = Prop(s, "d1", 1560, 760, 520).move(s.start, 1560, -400, 520, dur=0.01).move(s.start + 0.1, 1560, 760, 520, dur=0.6)
        mt.puffs.append((s.start + 0.7, s.start + 0.8, -0.08)); s.shake(s.start + 0.7, 0.4, 10); s.sfx.append((s.start + 0.7, "thud", 0.7))
        do, xu = kids(s, (620, GY, HD), (360, GY, HX))
        for k_, dt in ((xu, 1.0), (do, 1.25)): k_.show(-1, False).show(s.start + dt)
        # con tắc kè hoa (đã bỏ cành vẽ sẵn) bám ngay trên cành cây lớn của hình nền n2
        hid = Prop(s, "t2c", 1390, 272, 330, ax=0.45, ay=0.70, z=1, rot=-17, t_out=s.L(7)["t0"] + 0.85).color(0, "la", 0.01)
        hid.pop_in = None; hid.t_in = None; hid.breathe = False
        HC = hid.world(0, 1070, 520)                       # giữa thân
        t_tim = s.L(3)["t1"]
        s.over.append(lambda cv, t, a=t_tim: label(cv, "BẠN TÌM THẤY CHƯA?", W / 2, 200, t, a, 4.2, size=64, bg=(230, 120, 30), rot=0))
        for j, w_ in enumerate(("Ba", "hai", "một")):
            tw = s.cue(w_, after=s.L(4)["t0"] - 0.1)
            s.fx.append((tw, "big", (str(3 - j), (255, 214, 0)), 0.8)); s.sfx.append((tw, "tick", 0.5))
        t_a = s.L(5)["t0"]
        hid.color(t_a, "goc", 0.4)
        s.over.append(lambda cv, t, a=t_a: None)
        s.front.append(lambda cv, t, a=t_a: ring(cv, HC[0], HC[1], 150, t, a) if a <= t < a + 3.5 else None)
        s.sfx.append((t_a, "ding", 0.5))
        s.over.append(lambda cv, t, a=s.L(6)["t0"]: label(cv, "TẮC KÈ HOA BÁO", W / 2, 200, t, a + 0.4, 3.6, bg=(40, 150, 70)))
        # cận mặt: hai con mắt
        t_cut = s.L(7)["t0"] - 0.05
        s.shot(t_cut, scene=nen("n3"), kind="mo", cam=(1.0, W / 2, H / 2), sfx=False)
        big = Prop(s, "t2", 1180, 520, 1350, t_in=t_cut); big.pop_in = None; big.alpha = [(-1e9, 0.0, 0), (t_cut, 1.0, 0.9)]
        mt.fade(t_cut, 0.0, 0.8); hid.fade(t_cut, 0.0, 0.8)
        t_cung = s.cue("cùng quay")
        def look2(t):
            if t >= t_cung: return (-1.0, 0.15)
            return (math.sin(t * 1.9), math.cos(t * 1.3) * 0.8)
        big.deco.append(eye_deco(look2, blink=(t_cut + 2.5, t_cut + 8.0)))
        def modes(t):
            if t >= t_cung: return ((-0.9, 0.0), (-0.9, 0.0))
            if t >= s.cue("ngó lên", after=t_cut) and t < s.L(9)["t1"]: return ((0.0, -1.0), (1.0, 0.1))
            return ((math.sin(t * 2.1), math.cos(t * 1.4)), (math.cos(t * 1.7), math.sin(t * 2.6)))
        s.over.append(lambda cv, t: eye_panel(cv, t, s.L(7)["t0"] + 0.3, s.t1, modes))
        s.over.append(lambda cv, t: fly(cv, t, t_cung, s.t1 + 0.4, 330, 300))
        for k_ in (do, xu): k_.move(t_cut, h=(390 if k_ is do else 330), dur=0.01)
        do.move(t_cut, x=330, dur=0.01); xu.move(t_cut, x=140, dur=0.01)
        t1_ = s.cue("số một"); book(s, t1_ - 0.2, t1_ + 2.6, x=1450, y=740, w=760, fill_k=0, t_fill=t1_ + 0.3)
        s.trans = "mo"

    _doan2()

    # -------------------------------------------------------------- S03: bí mật đổi màu
    def _doan3():
        s = S["S03"]; s.scene = nen("n3", ken=8); s.amb = "forest"; amb(s, "ngay", s.start, s.t1 + 1, 3)
        c = Prop(s, "t2", 1180, 520, 1150)
        look3 = lambda t: (-0.7 + 0.3 * math.sin(t * 0.7), 0.3 * math.sin(t * 1.1))
        c.deco.append(eye_deco(look3, blink=(s.start + 3, s.start + 14, s.start + 27, s.start + 40)))
        do, xu = kids(s, (1720, GY, HD), (430, GY, HX))
        xu.pose(s.start, "p1", s.L(1)["t1"])
        s.over.append(lambda cv, t: flower_bubble(cv, t, s.cue("áo bông") - 0.4, s.L(1)["t1"], 460, 330))
        s.over.append(lambda cv, t, a=s.cue("máy in"): label(cv, "NÓ ĐÂU PHẢI MÁY IN!", 1200, 180, t, a, 2.2, bg=(230, 80, 60)))
        t_nen = s.cue("giống cái nền")
        c.color(t_nen, "la", 0.6)
        s.over.append(lambda cv, t, a=t_nen: label(cv, "ĐỔI MÀU ĐỂ GIỐNG NỀN?", 1180, 180, t, a, 2.4, bg=(120, 120, 140)))
        t_sai = s.cue("hông phải vậy")
        c.color(t_sai, "goc", 0.4); s.stamp(t_sai, "SAI RỒI!")
        t_noi = s.cue("nói chuyện", after=s.L(4)["t0"]); t_am = s.cue("giữ ấm", after=t_noi)
        s.over.append(lambda cv, t, a=t_noi: label(cv, "1. NÓI CHUYỆN", 560, 200, t, a, s.L(4)["t1"] - a + 1.6, bg=(40, 150, 70)))
        s.over.append(lambda cv, t, a=t_am: label(cv, "2. GIỮ ẤM, LÀM MÁT", 1360, 200, t, a, s.L(4)["t1"] - a + 1.6, bg=(230, 120, 30)))
        t_l = s.cue("Lạnh"); t_n = s.cue("Nóng", after=t_l)
        c.color(t_l + 0.2, "toi", 1.0).color(t_n + 0.2, "nhat", 1.0).color(s.L(6)["t1"] + 0.2, "goc", 0.8)
        s.over.append(lambda cv, t: temp_overlay(cv, t, [(t_l, t_n - 0.2, "lanh"), (t_n, s.L(6)["t1"], "nong")]))
        s.over.append(lambda cv, t, a=t_l: label(cv, "LẠNH → SẪM MÀU", 560, 200, t, a, t_n - a, bg=(50, 100, 200)))
        s.over.append(lambda cv, t, a=t_n: label(cv, "NÓNG → NHẠT MÀU", 560, 200, t, a, s.L(6)["t1"] - a, bg=(230, 120, 30)))
        for w_, m_ in (("giận", "do"), ("vui", "sang"), ("làm quen", "labordi")):
            tw = s.cue(w_, after=s.L(7)["t0"] - 0.1); c.color(tw, m_, 0.5); c.puff(tw, tw + 0.5, 0.04)
        c.color(s.L(7)["t1"] + 0.3, "goc", 0.8)
        t_tt = s.cue("tinh thể", after=s.L(9)["t0"]); t_gian = s.cue("Giãn", after=t_tt)
        s.over.append(lambda cv, t: crystals(cv, t, t_tt, s.L(10)["t1"] + 0.3, t_gian))
        c.color(s.L(10)["t0"], mm(m_hue(45), m_sat(1.2)), 0.8).color(t_gian + 0.3, "do", 1.4).color(s.L(10)["t1"] + 0.6, "goc", 1.0)
        s.over.append(lambda cv, t: soap_bubble(cv, t, s.L(11)["t0"], s.L(11)["t1"] + 0.6, 520, 420))
        t2_ = s.cue("số hai"); book(s, t2_ - 0.2, t2_ + 2.4, x=1400, y=420, w=760, fill_k=1, t_fill=t2_ + 0.3)

    _doan3()

    # -------------------------------------------------------------- S04: trận đấu màu sắc
    def _doan4():
        s = S["S04"]; s.scene = nen("n4", ken=8); s.amb = "forest"; amb(s, "ngay", s.start, s.t1 + 1, 4)
        a1 = Prop(s, "t4", 560, 500, 720)                       # con đực rực đỏ (bên trái, nhìn sang phải)
        b1 = Prop(s, "t2", 1400, 470, 820)                     # con đực thứ hai (nhìn sang trái)
        do, xu = kids(s, (1720, GY, 470), (1500, GY, 400))
        t_d = s.L(0)["t0"]
        b1.color(t_d + 0.3, "do", 1.2); a1.puff(t_d + 0.2, s.L(2)["t1"], 0.07); b1.puff(t_d + 0.6, s.L(2)["t1"], 0.06)
        a1.sway(t_d, s.L(2)["t1"], 3, 1.3); b1.sway(t_d + 0.3, s.L(2)["t1"], 3, 1.5)
        s.cam(t_d, 1.1, W / 2, 470, 1.0)
        s.over.append(lambda cv, t, a=s.cue("chỗ này"): bubble_text(cv, 640, 170, "CHỖ NÀY CỦA TAO!", t, a, 2.6, size=48))
        # con cái
        t_cai = s.L(3)["t0"] + 0.4
        fem = lambda cv, t: None
        def female(cv, t, a=t_cai, b=s.L(4)["t1"]):
            if not (a <= t < b + 0.35): return
            k = eback((t - a) / 0.4) * (1 - smooth((t - b) / 0.35))
            cv.save(); cv.translate(W / 2, 430); cv.scale(k, k)
            cv.drawPath(rrect(-420, -260, 420, 270, 40), fill((255, 250, 238))); cv.drawPath(rrect(-420, -260, 420, 270, 40), stroke((150, 90, 60), 10))
            sprite(cv, "t5", 0, 10, w=720, ay=0.5, cf=cf_of(mm(m_sat(0.9), m_mul(0.85, 0, (1.15, 0.9, 0.85)))), maxdim=900)
            text(cv, "CON CÁI MANG TRỨNG", 0, -200, 44, (150, 80, 40)); cv.restore()
        s.over.append(female)
        s.over.append(lambda cv, t, a=s.cue("đừng làm phiền"): bubble_text(cv, 1240, 250, "ĐỪNG LÀM PHIỀN TUI!", t, a, 2.4, size=46))
        # con thua
        t_thua = s.L(5)["t1"] + 0.3
        b1.color(t_thua, "thua", 2.0).move(t_thua + 0.8, x=1620, y=520, w=700, dur=2.0)
        s.over.append(lambda cv, t, a=s.cue("thôi, tui"): bubble_text(cv, 1560, 250, "THÔI, TUI ĐI ĐÂY...", t, a, 2.2, size=46, col=(230, 230, 235)))
        s.over.append(lambda cv, t, a=s.L(8)["t0"]: label(cv, "MÀU SẮC = TIẾNG NÓI", W / 2, 180, t, a, 2.8, bg=(200, 70, 40)))
        s.over.append(lambda cv, t, a=s.L(8)["t0"]: sparkles(cv, 560, 380, t, a, 12, 260))

    _doan4()

    # -------------------------------------------------------------- S05: cái lưỡi thần tốc
    def _doan5():
        s = S["S05"]; s.scene = nen("n3", color=mm(m_mul(1.05, 10)), ken=6); s.amb = "forest"; amb(s, "ngay", s.start, s.t1 + 1, 5)
        c = Prop(s, "t2", 1380, 500, 1050)
        CR = (-780, 360)                                             # chỗ con dế (tọa độ ảnh t2, bên trái mõm)
        crx, cry = c.world(0, *CR)
        t_ban = s.L(1)["t1"] + 0.6                                   # phóng lưỡi (trong khoảng lặng)
        cric = Prop(s, "t9", crx, cry, 210, t_out=t_ban + 0.12); cric.pop_in = None
        def look5(t):
            if t < t_ban - 0.8: return (math.sin(t * 1.7), 0.5 * math.cos(t))
            return (-1, 0.1)
        c.deco.append(eye_deco(look5, blink=(s.start + 2.0,)))
        c.deco.append(tongue_deco(t_ban, (CR[0] + 40, CR[1] + 20), prey="t9", hold=0.02))
        s.sfx.append((t_ban, "zip", 0.8))
        do, xu = kids(s, (560, GY, HD), (250, GY, HX))
        xu.pose(s.start, "p5", s.L(0)["t1"] + 0.4)
        s.over.append(lambda cv, t: fly(cv, t, s.start, s.L(1)["t0"] + 1, 380, 520))
        # quay chậm
        t_slow = s.L(4)["t1"] + 0.15
        slow_out = 1.1
        cric2 = Prop(s, "t9", crx, cry, 210, t_in=t_slow, t_out=t_slow + slow_out); cric2.pop_in = None
        c.deco.append(tongue_deco(t_slow, (CR[0] + 40, CR[1] + 20), out=slow_out, back=1.3, prey="t9", hold=0.1))
        s.cam(t_slow - 0.2, 1.5, 1000, 470, 0.7); s.cam(t_slow + 2.8, 1.0, W / 2, H / 2, 0.8)
        def slowmo(cv, t, a=t_slow - 0.2, b=t_slow + 2.7):
            if not (a <= t < b): return
            k = smooth((t - a) / 0.3) * (1 - smooth((t - b + 0.3) / 0.3))
            cv.drawRect(skia.Rect(0, 0, W, H), fill((60, 40, 10), int(60 * k)))
            for y in (0, H - 70): cv.drawRect(skia.Rect(0, y, W, y + 70), fill((0, 0, 0), int(220 * k)))
            if int(t * 2) % 2 == 0: cv.drawCircle(120, 160, 16, fill((230, 40, 40), int(255 * k)))
            text(cv, "QUAY CHẬM", 250, 175, 50, (255, 255, 255), outline=8, oc=(0, 0, 0), a=int(255 * k))
        s.over.append(slowmo)
        # lưỡi gấp đôi thân: lưỡi duỗi thẳng
        t_dai = s.L(5)["t0"]
        c.deco.append(tongue_deco(t_dai, (-1700, 340), out=0.5, back=0.4, hold=s.L(5)["t1"] - t_dai - 0.3))
        s.cam(t_dai, 1.0, W / 2, H / 2, 0.4)
        def dai(cv, t):
            x_m = c.world(t, *SNOUT)[0]; x_t = c.world(t, -1700, 340)[0]; x_b = c.world(t, 1090, 340)[0]
            measure_bar(cv, x_m, x_b, 300, "THÂN", t, t_dai + 0.4, s.L(5)["t1"] - t_dai)
            measure_bar(cv, max(40, x_t), x_m, 300, "LƯỠI ≈ GẤP ĐÔI", t, t_dai + 0.9, s.L(5)["t1"] - t_dai - 0.4, col=(255, 150, 170))
        s.front.append(dai)
        s.over.append(lambda cv, t, a=s.cue("bánh"): bubble_text(cv, 420, 330, "BÁNH ƠI LẠI ĐÂY!", t, a, 2.4, size=44))
        s.over.append(lambda cv, t, a=s.cue("càng nhỏ"): label(cv, "CÀNG NHỎ, PHÓNG LƯỠI CÀNG MẠNH", W / 2, 180, t, a, 3.2, size=46, bg=(200, 70, 40)))
        t_an = s.cue("côn trùng")
        s.over.append(lambda cv, t, a=t_an: label(cv, "DẾ · CHÂU CHẤU · RUỒI · BƯỚM", W / 2, 180, t, a, 4.0, size=46, bg=(40, 150, 70)))
        # giọt sương
        t_suong = s.cue("giọt sương")
        def drops(cv, t, a=t_suong, b=s.L(12)["t1"]):
            if not (a - 0.2 <= t < b + 0.3): return
            x0, y0 = c.world(t, -120, 300)
            for i in range(3):
                if i == 0 and t > a + 1.3: continue
                x, y = x0 - i * 70, y0 + 30 + (i % 2) * 20; k = eback((t - a - i * 0.15) / 0.3)
                cv.drawCircle(x, y, 20 * k, fill((150, 210, 255), 210)); cv.drawCircle(x - 6, y - 6, 6 * k, fill((255, 255, 255)))
        s.front.append(drops)
        c.deco.append(tongue_deco(t_suong + 0.9, (-120, 300), out=0.15, back=0.2))
        s.sfx.append((t_suong + 0.9, "bubble", 0.5))
        t3_ = s.cue("số ba"); book(s, t3_ - 0.2, t3_ + 2.4, x=1400, y=420, w=760, fill_k=2, t_fill=t3_ + 0.3)

    _doan5()

    # -------------------------------------------------------------- S06: bàn chân cái kẹp
    def _doan6():
        s = S["S06"]; s.scene = nen("n4", ken=14); s.amb = "forest"; amb(s, "ngay", s.start, s.t1 + 1, 6)
        c = Prop(s, "t2", 1500, 520, 1000).move(s.start, 1500).move(s.start + 0.5, x=1180, dur=s.L(1)["t1"] - s.start)
        c.sway(s.start, s.L(1)["t1"] + 0.6, 4, 1.7)
        c.deco.append(eye_deco(lambda t: (-0.8, 0.2 * math.sin(t)), blink=(s.start + 4,)))
        s.front.append(lambda cv, t: leaves_wind(cv, t, s.start, s.L(2)["t1"] + 2))
        do, xu = kids(s, (560, GY, HD), (300, GY, HX))
        t_la = s.L(2)["t0"]; xu.pose(t_la, "p6", s.L(4)["t1"]); xu.sway(t_la, s.L(4)["t1"], 9, 1.1)
        s.over.append(lambda cv, t, a=s.L(3)["t0"]: label(cv, "LÁ GÌ MÀ ĐỘI NÓN RƠM?", 520, 250, t, a, 2.0, bg=(200, 140, 40)))
        t_ch = s.L(5)["t0"]
        s.cam(t_ch, 1.25, 1100, 560, 0.9)
        def foot6(cv, t):
            sprite(cv, "t2", 0, 0, w=2139 * 0.9, ax=540 / 2139, ay=740 / 1149, maxdim=1500)
        fx_, fy_ = c.world(t_ch + 1, 540, 740)
        s.over.append(lambda cv, t, a=s.cue("hai nhóm"): magnifier(cv, 480, 430, 250, t, a - 0.3, s.L(5)["t1"] + 0.3, foot6, handle=(1, 1)))
        s.over.append(lambda cv, t, a=s.cue("hai nhóm"): label(cv, "2 NHÓM NGÓN = CÁI KẸP", 480, 760, t, a, s.L(5)["t1"] - a + 0.3, size=42, bg=(60, 90, 160)))
        t_duoi = s.L(6)["t0"]
        s.front.append(lambda cv, t: ring(cv, *c.world(t, 1670, 970), 120, t, t_duoi) if t_duoi <= t < s.L(7)["t1"] else None)
        s.over.append(lambda cv, t, a=s.cue("cánh tay"): label(cv, "CÁNH TAY THỨ NĂM", W / 2, 180, t, a, 3.0, bg=(40, 150, 70)))
        s.cam(t_duoi, 1.0, W / 2, H / 2, 0.9)
        t4_ = s.cue("số bốn"); book(s, t4_ - 0.2, t4_ + 2.4, x=1400, y=420, w=760, fill_k=3, t_fill=t4_ + 0.3)

    _doan6()

    # -------------------------------------------------------------- S07: trứng và em bé
    def _doan7():
        s = S["S07"]; s.scene = nen("n2", ken=6); s.amb = "forest"; amb(s, "ngay", s.start, s.t1 + 1, 7)
        s.cam(s.start, 1.12, 1080, 620, 0.01)
        NEST = (1050, 900)
        mom = Prop(s, "t5", 1380, 760, 780).shake(s.start, s.L(1)["t1"], 4)
        mom.color(0, mm(m_sat(0.9), m_mul(0.85, 0, (1.15, 0.9, 0.85))), 0.01)
        for k in range(10): s.sfx.append((s.start + 0.4 + k * 0.7, "dig", 0.35))
        def dust(cv, t, a=s.start, b=s.L(1)["t1"]):
            if not (a <= t < b): return
            for i in range(12):
                ph = (t * 1.6 + i * 0.29) % 1; x = NEST[0] + 60 + ph * 220 * math.cos(i); y = NEST[1] - 40 - 120 * ph * (1 - ph) * 4
                cv.drawCircle(x, y, 7 * (1 - ph) + 2, fill((130, 95, 60), int(200 * (1 - ph))))
        s.front.append(dust)
        t_trung = s.cue("trứng", after=s.L(1)["t0"]); t_lap = s.cue("lấp đất"); t_no = s.cue("chui ra")
        s.mid.append(lambda cv, t: eggs(cv, t, NEST[0], NEST[1], t_trung - 0.2, 24, t_lap + 0.2, t_no - 1.2, t_no + 0.8))
        s.over.append(lambda cv, t, a=s.cue("cả chục"): label(cv, "MỖI LẦN 10 – 40 TRỨNG", W / 2, 180, t, a, 3.4, bg=(150, 90, 50)))
        mom.move(t_lap + 1.0, x=2300, dur=2.0)
        do, xu = kids(s, (560, GY, HD), (300, GY, HX))
        t_th = s.cue("nhiều tháng")
        def months(cv, t, a=t_th, b=t_no - 0.4):
            if not (a <= t < b + 0.3): return
            k = eback((t - a) / 0.4) * (1 - smooth((t - b) / 0.3))
            cv.save(); cv.translate(W / 2, 330); cv.scale(k, k)
            cv.drawCircle(0, 0, 110, fill((255, 252, 240))); cv.drawCircle(0, 0, 110, stroke((80, 60, 40), 10))
            for hnd, sp in ((70, 9), (50, 1.2)):
                an = (t - a) * sp; cv.drawLine(0, 0, hnd * math.sin(an), -hnd * math.cos(an), stroke((80, 60, 40), 9))
            text(cv, "NHIỀU THÁNG SAU...", 0, 175, 46, (255, 255, 255), outline=10, oc=(60, 40, 20))
            cv.restore()
        s.over.append(months)
        for i in range(5):
            bx = NEST[0] - 160 + i * 80
            b = Prop(s, "t2", bx, NEST[1] - 20, 120, t_in=t_no + i * 0.12, z=2, flip=(i % 2 == 0))
            b.move(t_no + 0.8 + i * 0.1, x=bx + (-1 if i % 2 == 0 else 1) * -420, y=NEST[1] + 40 - i * 30, dur=3.5)
            b.hops.append((t_no + i * 0.12, 30, 0.35)); b.t_out = s.L(8)["t0"]
            s.sfx.append((t_no - 1.0 + i * 0.1, "crack", 0.5))
        s.over.append(lambda cv, t, a=t_no: label(cv, "TỰ ĐI KIẾM ĂN LIỀN!", W / 2, 180, t, a, 2.6, bg=(40, 150, 70)))
        t_3s = s.cue("ba sừng")
        jk = Prop(s, "t8", 1350, 620, 820, t_in=t_3s - 0.3, t_out=s.L(8)["t1"])
        for i in range(3):
            Prop(s, "t8", 1080 + i * 150, 930 - (i % 2) * 30, 130, t_in=t_3s + 0.5 + i * 0.25, t_out=s.L(8)["t1"], z=2)
        s.over.append(lambda cv, t, a=t_3s + 0.3: label(cv, "TẮC KÈ HOA BA SỪNG: ĐẺ CON", W / 2, 180, t, a, s.L(8)["t1"] - a, bg=(60, 90, 160)))
        t_lb = s.L(9)["t0"]
        lb = Prop(s, "t2", 1300, 620, 800, t_in=t_lb + 0.3, t_out=s.L(12)["t1"]).color(0, "labordi", 0.01)
        t_th2 = s.cue("bốn, năm tháng", after=t_lb)
        s.stamp(t_th2, "4–5 THÁNG")
        s.over.append(lambda cv, t, a=s.cue("ngắn nhất"): label(cv, "ĐỜI SỐNG NGẮN NHẤT LOÀI BỐN CHÂN", W / 2, 180, t, a, 3.4, size=46, bg=(200, 70, 40)))

    _doan7()

    # -------------------------------------------------------------- S08: tí hon và khổng lồ
    def _doan8():
        s = S["S08"]; s.scene = nen("n5", ken=8); s.amb = "forest"; amb(s, "ngay", s.start, s.t1 + 1, 8)
        do, xu = kids(s, (820, GY, HD), (330, GY, HX))
        do.pose(s.start, "p2", s.L(4)["t1"])
        TI = (1060, 905)
        tiny = Prop(s, "t7", TI[0], TI[1], 60, z=2)
        def inside(cv, t):
            sprite(cv, "t7", 0, 20, w=430, ay=0.5, maxdim=900)
            if t >= s.L(3)["t0"]:
                k = eback((t - s.L(3)["t0"]) / 0.4)
                cv.save(); cv.translate(-30, 150); cv.scale(k, k)
                cv.drawPath(rrect(-210, -60, 230, 50, 16), fill((250, 160, 170))); cv.drawPath(rrect(-210, -60, 230, 50, 16), stroke((150, 70, 80), 5))
                cv.drawRect(skia.Rect(80, -60, 230, 50), fill((70, 130, 220))); text(cv, "CỤC GÔM", -60, 12, 36, (120, 40, 50))
                cv.restore()
        t_mag = s.L(1)["t0"]
        s.over.append(lambda cv, t: magnifier(cv, 1350, 420, 290, t, t_mag, s.L(4)["t1"], inside, handle=(-1, 1)))
        s.over.append(lambda cv, t, a=s.cue("hai phân", after=s.L(2)["t0"]): label(cv, "CHƯA TỚI 2 CM!", 1350, 790, t, a, 3.0, bg=(200, 70, 40)))
        t_bong = s.L(4)["t1"] + 0.2
        def shadow(cv, t, a=t_bong):
            if t < a: return
            k = smooth((t - a) / 0.8) * (1 - smooth((t - s.L(6)["t0"]) / 1.0))
            cv.drawRect(skia.Rect(0, 0, W, H), lingrad((0, 0), (0, H), (10, 20, 10), (10, 20, 10), int(200 * k), 0))
        s.mid.append(shadow)
        s.sfx.append((t_bong + 0.6, "thud", 0.6)); s.shake(t_bong + 0.6, 0.5, 8)
        big = Prop(s, "t6", 1150, 330, 1300, z=-1).move(0, y=-600, dur=0.01).move(t_bong, y=330, dur=1.2)
        for k_ in (do, xu): k_.pose(t_bong + 0.3, "do_rut" if k_ is do else "xu_ngacnhien", s.L(5)["t1"])
        s.cam(t_bong, 1.0, W / 2, 470, 1.0)
        s.over.append(lambda cv, t, a=s.cue("Parson"): label(cv, "TẮC KÈ HOA PARSON", 1150, 110, t, a, 3.2, bg=(40, 150, 70)))
        s.front.append(lambda cv, t: measure_bar(cv, *[big.world(t, 60, 0)[0], big.world(t, 2195, 0)[0]], 720, "GẦN 7 TẤC (~68 cm)", t, s.cue("bảy tấc"), 5.5))
        s.over.append(lambda cv, t, a=s.cue("cánh tay"): label(cv, "DÀI HƠN CÁNH TAY ANH HAI!", 820, 420, t, a, 2.0, size=42, bg=(60, 90, 160)))
        t_s = s.L(9)["t0"]
        s.shot(t_s, scene=nen("n4"), kind="mo", cam=(1.0, W / 2, H / 2), sfx=False)
        big.fade(t_s, 0.0, 0.8); tiny.fade(t_s, 0.0, 0.5)
        jk = Prop(s, "t8", 1150, 500, 1150, t_in=t_s); jk.pop_in = None; jk.alpha = [(-1e9, 0.0, 0), (t_s, 1.0, 0.9)]
        s.front.append(lambda cv, t: ring(cv, *jk.world(t, 170, 200), 190, t, s.cue("ba cái sừng")) if t >= t_s else None)
        def trike(cv, t, a=s.cue("khủng long")):
            if not (a <= t < s.L(10)["t1"] + 0.3): return
            import bieu_tuong
            k = eback((t - a) / 0.4) * (1 - smooth((t - s.L(10)["t1"]) / 0.3))
            cv.save(); cv.translate(380, 330); cv.scale(k, k)
            cv.drawCircle(0, 0, 190, fill((255, 250, 235))); cv.drawCircle(0, 0, 190, stroke((200, 120, 40), 10))
            bb = bieu_tuong.bbox("trike"); sc = 250 / max(bb[1] - bb[0], bb[3] - bb[2])
            bieu_tuong.draw_icon(cv, "trike", -sc * (bb[0] + bb[1]) / 2, -sc * (bb[2] + bb[3]) / 2, sc, t)
            text(cv, "KHỦNG LONG BA SỪNG", 0, 240, 38, (255, 255, 255), outline=8, oc=(80, 40, 10))
            cv.restore()
        s.over.append(trike)
        for k_ in (do, xu): k_.move(t_s, h=(400 if k_ is do else 340), dur=0.01)
        do.move(t_s, x=1780, dur=0.01); xu.move(t_s, x=1600, dur=0.01)

    _doan8()

    # -------------------------------------------------------------- S09: bí mật trong bóng tối
    def _doan9():
        s = S["S09"]; s.scene = nen("n6"); s.amb = "forest"; amb(s, "dem", s.start, s.t1 + 1, 9)
        c = Prop(s, "t2", 1250, 480, 1000).color(0, "dem", 0.01)
        t_ngu = s.cue("nhạt"); c.color(t_ngu - 0.3, "ngu", 1.6)
        do, xu = kids(s, (430, GY, HD), (180, GY, HX))
        t_ro = s.cue("Rọi"); t_uv = s.cue("cực tím"); t_sang = s.L(5)["t0"]
        do.pose(t_ro - 0.3, "p3", s.L(7)["t1"])
        def beam(cv, t):
            if t < t_ro - 0.1: return
            x0, y0 = 430 + 245, GY - 540 * 0.72
            flashlight(cv, t, x0, y0, 1150, 420, t_ro, t_uv)
        s.front.append(beam)
        c.color(t_ro, mm(m_sat(0.15), m_mul(0.6, 140)), 0.5).color(t_uv + 0.2, "uv", 0.6)
        s.over.append(lambda cv, t, a=t_ro: label(cv, "BAN ĐÊM: NGỦ, NHẠT MÀU", 1250, 150, t, a, 3.4, bg=(60, 70, 120)))
        def uvtint(cv, t):
            if t < t_uv: return
            k = smooth((t - t_uv) / 0.6) * (1 - smooth((t - s.L(9)["t1"]) / 0.8))
            p = skia.Paint(Color=skia.Color(80, 30, 140, int(85 * k))); p.setBlendMode(skia.BlendMode.kMultiply)
            cv.drawRect(skia.Rect(0, 0, W, H), p)
        s.over.insert(0, uvtint)
        def glow_w(cv, t, a=t_sang - 0.9, b=s.L(9)["t1"]):
            if t < a or t > b + 0.5: return
            k = smooth((t - a) / 0.8) * (1 - smooth((t - b) / 0.5))
            ox, oy = c.world(t, 0, 0); glow_dots(cv, ox, oy, 1000 * c.k / 2139, t, k)
        s.front.append(glow_w)
        s.sfx.append((t_sang - 0.9, "sparkle", 0.6))
        s.cam(t_sang - 0.9, 1.9, *c.world(t_sang, 460, 180), 1.0); s.cam(s.L(6)["t1"], 1.0, W / 2, H / 2, 1.0)
        s.over.append(lambda cv, t, a=s.cue("cục xương"): label(cv, "XƯƠNG PHÁT SÁNG DƯỚI ĐÈN TÍM", W / 2, 180, t, a, 3.4, size=46, bg=(110, 60, 190)))
        t5_ = s.cue("số năm"); book(s, t5_ - 0.2, s.L(9)["t1"] + 0.3, x=W / 2, y=500, w=1250, fill_k=4, t_fill=t5_ + 0.3)
        xu.pose(s.L(9)["t0"], "xu_nhay", s.L(9)["t1"]); xu.hop(s.L(9)["t0"] + 0.2, 90); do.hop(s.L(9)["t0"] + 0.3, 70)
        s.fx.append((s.L(9)["t0"] + 0.2, "big", ("ĐỦ 5 Ô!", (255, 214, 0)), 1.8))

    _doan9()

    # -------------------------------------------------------------- S10: trước khi về nhà
    def _doan10():
        s = S["S10"]; s.scene = nen("n7", ken=8); s.amb = "forest"; amb(s, "ngay", s.start, s.t1 - 4, 10)
        c = Prop(s, "t2", 1350, 760, 620)
        c.deco.append(eye_deco(lambda t: (-0.9, 0.3), blink=(s.start + 3, s.start + 12)))
        mt = Prop(s, "d1", 280, 820, 470)
        do, xu = kids(s, (620, GY, HD), (900, GY, HX))
        xu.pose(s.start, "p1", s.L(1)["t1"])
        s.over.append(lambda cv, t: threat(cv, t, s.cue("mười loài") - 0.3, s.L(2)["t1"] + 0.3, s.cue("bốn loài")))
        s.over.append(lambda cv, t, a=s.cue("Đừng mua"): label(cv, "ĐỪNG MUA TẮC KÈ HOA BẮT TỪ RỪNG", W / 2, 160, t, a, s.L(4)["t1"] - a, size=46, bg=(200, 70, 40)))
        s.over.append(lambda cv, t, a=s.cue("giữ gìn"): label(cv, "GIỮ GÌN RỪNG", W / 2, 260, t, a, s.L(4)["t1"] - a, size=46, bg=(40, 150, 70)))
        t_tb = s.cue("Tạm biệt")
        c.color(t_tb, "sang", 0.4).color(t_tb + 0.6, "do", 0.4).color(t_tb + 1.2, "sang", 0.4).hop(t_tb + 0.2, 25)
        s.over.append(lambda cv, t, a=t_tb: sparkles(cv, 1350, 650, t, a, 12, 200))
        t_ve = s.L(5)["t1"] + 0.3
        for k_ in (do, xu): k_.move(t_ve, x=330, dur=0.5); k_.show(t_ve + 0.45, False)
        mt.shake(t_ve + 0.6, t_ve + 2.2, 5).move(t_ve + 1.2, y=-500, dur=1.1)
        s.sfx += [(t_ve + 0.6, "boing", 0.3)]
        t_nha = t_ve + 2.1
        s.shot(t_nha, scene=nen("n1"), kind="mo", cam=(1.0, W / 2, H / 2), sfx=False)
        c.fade(t_nha, 0.0, 0.8); mt.fade(t_nha, 0.0, 0.5)
        gk = Prop(s, "t1", 1480, 380, GW, rot=90, t_in=t_nha).color(0, THANLAN, 0.01); gk.pop_in = None
        gk.alpha = [(-1e9, 0.0, 0), (t_nha, 1.0, 0.9)]
        for k_, x_ in ((do, 1020), (xu, 760)): k_.move(t_nha, x=x_, dur=0.01); k_.show(t_nha + 0.5, True)
        do.pose(t_nha, "do_chi", t_nha + 3.5); xu.pose(t_nha, "xu_chi", s.t1 + 0.3)
        for k in (0, 1):
            tt = t_nha + 0.8 + k * 0.8; s.sfx.append((tt, "thanlan", 0.8))
            s.over.append(lambda cv, t, tt=tt: bubble_text(cv, 1420, 170, "CHẮC CHẮC!", t, tt, 1.0, size=48))
        s.trans = "mo"

    _doan10()

    # -------------------------------------------------------------- OUTRO: ôn bài + câu đố
    def _doan11():
        s = S["OUTRO"]; s.scene = nen("n1")
        Prop(s, "t1", 1480, 380, GW, rot=90).color(0, THANLAN, 0.01)
        do, xu = kids(s, (1500, GY, HD), (420, GY, HX))
        hi = []
        for j, w_ in enumerate(("Một", "hai con", "hai đổi", "ba cái", "bốn chân", "năm xương")):
            if j == 1: continue
            hi.append((len(hi), s.cue(w_, after=s.L(0)["t1"] if not hi else hi[-1][1] + 0.1)))
        book(s, s.L(0)["t0"] + 0.2, s.L(3)["t1"] + 0.2, x=W / 2, y=480, w=1250, hi=hi)
        for j, th in hi: s.sfx.append((th, "ting", 0.4))
        tq = s.L(4)["t0"]
        s.quiz(tq, "Tắc kè hoa đổi màu chủ yếu để làm gì?",
               [("Giống cái áo", None), ("Nói chuyện, giữ ấm", None), ("Cho đẹp", None)], dur=s.L(6)["t0"] - tq + 0.3, secs=5)
        qdur = s.L(6)["t0"] - tq + 0.3
        def quiz_pics(cv, t):
            a = t - tq
            if not (0 <= a < qdur): return
            k = eback(a / 0.4) * (1 - smooth((a - qdur + 0.3) / 0.3))
            pics = [("t2", mm(m_hue(70), m_sat(0.9))), ("t4", None), ("t2", "labordi")]
            for j, (nm, m) in enumerate(pics):
                pop = eback((a - 0.4 - j * 0.3) / 0.4)
                if pop <= 0: continue
                cv.save(); cv.translate(W / 2 + (j - 1) * 470 * k, 470 + 85 * k); cv.scale(k * pop, k * pop)
                sprite(cv, nm, 0, -12, w=(230 if nm == "t4" else 320), ay=0.5, cf=cf_of(COLOR[m] if isinstance(m, str) else m) if m is not None else None, maxdim=700)
                cv.restore()
        s.top = [quiz_pics]
        for k_ in (do, xu): k_.pose(s.L(7)["t0"], "do_vaytay" if k_ is do else "xu_nhay2")
        s.fx.append((s.L(7)["t1"] + 0.3, "big", ("HẸN GẶP LẠI!", (255, 214, 0)), 5.0))

    _doan11()
