"""Dựng phim kiểu HÌNH VẼ TAY: nền, nhân vật, con vật đều là ảnh vẽ (Flow + bộ hình Đô Xu của chủ kênh),
chuyển động, đổi màu, hiệu ứng làm bằng code. Dùng lại khung của dung_phim (timeline, camera, âm thanh, Remotion).

Dàn cảnh (tapXX.py) đặt KIEU = "ve" rồi viết build(ep) như thường, dùng:
  S.scene = nen("n2")                         hình nền (tập/hinh/san/n2.png), phủ kín khung 1920x1080
  do, xu = kids(S, (x, y, cao), (x, y, cao))  hai bạn nhỏ: tự đổi tư thế theo ngữ điệu câu thoại, nhún khi nói
  c = Prop(S, "t2", x, y, rong)                con vật / đồ vật (ảnh nền trong suốt): thở, lắc lư, đổi màu, phồng...
  S.trans = "iris" | "may" | "cat"             kiểu chuyển sang đoạn kế
"""
import os, math
import numpy as np
import skia
from PIL import Image
from ve import *
import dung_phim as D

W, H = D.W, D.H
HERE = os.path.dirname(os.path.abspath(__file__))
DIRS = [os.path.join(HERE, "..", "nhan_vat_ve")]
SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
_C = {}


def IMG(name, maxdim=1500):
    k = (name, maxdim)
    if k in _C: return _C[k]
    for d in DIRS:
        p = os.path.join(d, name + ".png")
        if os.path.exists(p): break
    else:
        raise FileNotFoundError(name)
    im = Image.open(p).convert("RGBA")
    if max(im.size) > maxdim:
        r = maxdim / max(im.size); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    a = np.ascontiguousarray(np.asarray(im))
    sk = skia.Image.fromarray(a, colorType=skia.ColorType.kRGBA_8888_ColorType,
                              alphaType=skia.AlphaType.kUnpremul_AlphaType).withDefaultMipmaps()
    _C[k] = sk
    return sk


def sprite(cv, name, x, y, h=None, w=None, ax=0.5, ay=1.0, flip=False, rot=0.0, sx=1.0, sy=1.0, alpha=1.0, cf=None, maxdim=1500, deco=None, t=0, clip=None):
    """Vẽ ảnh: (x,y) là điểm neo (ax,ay theo tỉ lệ ảnh). deco(cv, t, s): vẽ thêm trong tọa độ điểm ảnh GỐC của ảnh."""
    if alpha <= 0.003: return
    im = IMG(name, maxdim); iw, ih = im.width(), im.height()
    s = (h / ih) if h else (w / iw)
    cv.save(); cv.translate(x, y)
    if rot: cv.rotate(rot)
    cv.scale(s * sx * (-1 if flip else 1), s * sy)
    cv.translate(-ax * iw, -ay * ih)
    p = skia.Paint(AntiAlias=True)
    if alpha < 1: p.setAlphaf(alpha)
    if cf is not None: p.setColorFilter(cf)
    layer = bool(deco) and (alpha < 1 or cf is not None)
    if layer:                                    # chi tiết vẽ thêm cũng đổi màu / mờ theo ảnh
        lp = skia.Paint(); lp.setAlphaf(alpha)
        if cf is not None: lp.setColorFilter(cf)
        cv.saveLayer(None, lp); p = skia.Paint(AntiAlias=True)
    if clip:
        r0 = iw / orig_size(name)[0]; cv.save(); cv.clipRect(skia.Rect(clip[0] * r0, clip[1] * r0, clip[2] * r0, clip[3] * r0))
    cv.drawImage(im, 0, 0, SAMP, p)
    if clip: cv.restore()
    if deco:
        o = orig_size(name); r = iw / o[0]
        cv.save(); cv.scale(r, r); deco(cv, t, s * r); cv.restore()
    if layer: cv.restore()
    cv.restore()


_OS = {}
def orig_size(name):
    if name not in _OS:
        for d in DIRS:
            p = os.path.join(d, name + ".png")
            if os.path.exists(p): _OS[name] = Image.open(p).size; break
    return _OS[name]


# ------------------------------------------------------------------ ma trận màu (đổi màu tắc kè hoa)
I5 = np.array([[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0]], np.float64)


def m_hue(deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    lr, lg, lb = 0.213, 0.715, 0.072
    m = np.array([[lr + c * (1 - lr) + s * (-lr), lg + c * (-lg) + s * (-lg), lb + c * (-lb) + s * (1 - lb)],
                  [lr + c * (-lr) + s * 0.143, lg + c * (1 - lg) + s * 0.140, lb + c * (-lb) + s * (-0.283)],
                  [lr + c * (-lr) + s * (-(1 - lr)), lg + c * (-lg) + s * lg, lb + c * (1 - lb) + s * lb]])
    o = I5.copy(); o[:3, :3] = m; return o


def m_sat(k):
    lr, lg, lb = 0.213, 0.715, 0.072
    m = np.array([[lr * (1 - k) + k, lg * (1 - k), lb * (1 - k)], [lr * (1 - k), lg * (1 - k) + k, lb * (1 - k)], [lr * (1 - k), lg * (1 - k), lb * (1 - k) + k]])
    o = I5.copy(); o[:3, :3] = m; return o


def m_mul(k, add=0.0, tint=(1, 1, 1)):
    o = I5.copy()
    for i in range(3): o[i, i] = k * tint[i]; o[i, 4] = add / 255.0
    return o


def mm(*ms):
    """Ghép ma trận: áp lần lượt từ trái sang phải."""
    r = I5.copy()
    for m in ms:
        A = np.vstack([m, [0, 0, 0, 0, 1]]); B = np.vstack([r, [0, 0, 0, 0, 1]]); r = (A @ B)[:4]
    return r


COLOR = {
    "goc": I5,
    "la": mm(m_hue(-12), m_sat(0.85), m_mul(0.92)),                         # hòa vô lá
    "toi": mm(m_sat(0.55), m_mul(0.55, 0, (1.0, 0.95, 0.85))),             # lạnh: sẫm lại
    "nhat": mm(m_sat(0.45), m_mul(0.75, 70)),                               # nóng: nhạt ra
    "ngu": mm(m_sat(0.25), m_mul(0.68, 85, (1, 1, 0.97))),                # ngủ đêm: gần như trắng bệch
    "do": mm(m_hue(-75), m_sat(1.5), m_mul(1.0, 0, (1.25, 0.8, 0.6))),                      # đực: sáng rực đỏ cam
    "thua": mm(m_sat(0.15), m_mul(0.62, 6, (1.0, 0.86, 0.68))),            # thua: nâu xám
    "sang": mm(m_sat(1.35), m_mul(1.12, 12)),                               # vui, chào: sáng lên
    "dem": mm(m_sat(0.6), m_mul(0.55, 0, (0.75, 0.85, 1.15))),             # dưới ánh trăng
    "uv": mm(m_sat(0.35), m_mul(0.62, 15, (0.85, 0.7, 1.15))),              # đèn tím
    "xam": mm(m_sat(0.0), m_mul(0.85, 20)),
    "labordi": mm(m_hue(35), m_sat(1.2)),
}


def cf_of(m):
    return skia.ColorFilters.Matrix([float(v) for v in np.asarray(m).ravel()])


def color_at(keys, t):
    """keys: [(t, tên|ma trận, thời gian chuyển)] -> ColorFilter (None nếu màu gốc)."""
    cur = I5
    for tk, m, dur in keys:
        if t < tk: break
        m = COLOR[m] if isinstance(m, str) else m
        u = smooth((t - tk) / dur) if dur > 0.01 else 1
        cur = cur + (m - cur) * u
    return None if np.allclose(cur, I5) else cf_of(cur)


# ------------------------------------------------------------------ nền
def nen(name, color=None, ken=0.0):
    """Hàm vẽ nền phủ kín khung 1920x1080. color: ma trận màu (vd "dem"). ken: trôi nhẹ (px)."""
    cf = cf_of(COLOR[color] if isinstance(color, str) else color) if color is not None else None
    def f(cv, t):
        im = IMG(name, 2400); s = max(W / im.width(), H / im.height()) * (1 + (0.02 if ken else 0))
        dx = ken * math.sin(t * 0.07)
        p = skia.Paint(AntiAlias=True)
        if cf is not None: p.setColorFilter(cf)
        cv.save(); cv.translate(W / 2 + dx, H / 2); cv.scale(s, s); cv.translate(-im.width() / 2, -im.height() / 2)
        cv.drawImage(im, 0, 0, SAMP, p); cv.restore()
    return f


def keyval(keys, t, default):
    """keys [(t, v, dur)] -> giá trị nội suy (số hoặc tuple)."""
    v = default
    for tk, val, dur in keys:
        if t < tk: break
        u = smooth((t - tk) / dur) if dur > 0.01 else 1
        if isinstance(val, tuple): v = tuple(a + (b - a) * u for a, b in zip(v, val))
        else: v = v + (val - v) * u
    return v


# ------------------------------------------------------------------ con vật / đồ vật
PROP_K = {}          # tên ảnh -> hệ số cỡ (dàn cảnh đặt, vd {"t2": 0.75}: con vật nhỏ lại 25%)


class Prop:
    def __init__(self, S, name, x, y, w, ax=0.5, ay=0.5, flip=False, z=0, t_in=None, t_out=None, breathe=True, front=False, rot=0.0):
        self.name, self.z, self.front = name, z, front
        self.k = PROP_K.get(name, 1.0); w = w * self.k
        self.pos = [(-1e9, (x, y, w, rot), 0)]
        self.flip = flip; self.ax, self.ay = ax, ay
        self.cols, self.swaps, self.sways, self.puffs, self.hops, self.shakes = [], [], [], [], [], []
        self.t_in, self.t_out, self.pop_in = t_in, t_out, "pop"
        self.breathe = breathe; self.alpha = [(-1e9, 1.0, 0)]
        self.deco = []                     # fn(cv, t, s) trong tọa độ điểm ảnh gốc
        self.clip = None                   # (x0, y0, x1, y1) điểm ảnh gốc: chỉ vẽ phần này
        self.extra = []                    # fn(cv, t) vẽ sau, trong tọa độ thế giới
        (S.front_layers if front else S.layers).append(self)

    def move(self, t, x=None, y=None, w=None, dur=0.8, rot=None):
        x0, y0, w0, r0 = keyval(self.pos, t, self.pos[0][1])
        self.pos.append((t, (x if x is not None else x0, y if y is not None else y0, w * self.k if w is not None else w0, rot if rot is not None else r0), dur))
        self.pos.sort(key=lambda k: k[0]); return self

    def color(self, t, m, dur=1.2): self.cols.append((t, m, dur)); self.cols.sort(key=lambda k: k[0]); return self
    def swap(self, t, name, dur=0.6): self.swaps.append((t, name, dur)); return self
    def sway(self, t0, t1, amp=4.0, per=1.8): self.sways.append((t0, t1, amp, per)); return self
    def puff(self, t0, t1, k=0.08): self.puffs.append((t0, t1, k)); return self
    def hop(self, t, hgt=40, dur=0.45): self.hops.append((t, hgt, dur)); return self
    def shake(self, t0, t1, amp=6): self.shakes.append((t0, t1, amp)); return self
    def fade(self, t, a, dur=0.6): self.alpha.append((t, a, dur)); self.alpha.sort(key=lambda k: k[0]); return self

    def state(self, t):
        x, y, w, rot = keyval(self.pos, t, self.pos[0][1])
        k = 1.0
        if self.t_in is not None:
            if t < self.t_in: return None
            if self.pop_in == "pop": k *= eback((t - self.t_in) / 0.45)
        if self.t_out is not None and t >= self.t_out:
            u = (t - self.t_out) / 0.35
            if u >= 1: return None
            k *= 1 - smooth(u)
        sx = sy = 1.0
        if self.breathe:
            b = math.sin(t * 2.1 + self.z) * 0.006; sy += b; sx -= b * 0.5
        for t0, t1, amp, per in self.sways:
            if t0 <= t < t1:
                e = smooth((t - t0) / 0.6) * (1 - smooth((t - t1 + 0.6) / 0.6))
                rot += amp * e * math.sin(2 * math.pi * (t - t0) / per)
                x += amp * 3 * e * math.sin(2 * math.pi * (t - t0) / per)
        for t0, t1, kk in self.puffs:
            if t0 <= t < t1 + 0.6:
                e = eout((t - t0) / 0.5) * (1 - smooth((t - t1) / 0.6)); sx *= 1 + kk * e; sy *= 1 + kk * 1.2 * e
                y -= 10 * e
        for t0, hgt, dur in self.hops:
            u = (t - t0) / dur
            if 0 <= u <= 1: y -= hgt * 4 * u * (1 - u)
        for t0, t1, amp in self.shakes:
            if t0 <= t < t1: x += amp * math.sin(t * 53); y += amp * 0.6 * math.cos(t * 41)
        a = keyval(self.alpha, t, 1.0)
        return x, y, w * k, rot, sx, sy, a

    def draw(self, cv, t, ep=None):
        st = self.state(t)
        if not st or st[2] <= 1: return
        x, y, w, rot, sx, sy, a = st
        cf = color_at(self.cols, t)
        deco = (lambda c, tt, s: [f(c, tt, s) for f in self.deco]) if self.deco else None
        name, prev, u = self.name, None, 1.0
        for ts, nm, dur in self.swaps:
            if t >= ts: prev, name, u = name, nm, smooth((t - ts) / dur)
        if prev and u < 1:
            sprite(cv, prev, x, y, w=w, ax=self.ax, ay=self.ay, flip=self.flip, rot=rot, sx=sx, sy=sy, alpha=a * (1 - u), cf=cf)
        sprite(cv, name, x, y, w=w, ax=self.ax, ay=self.ay, flip=self.flip, rot=rot, sx=sx, sy=sy, alpha=a * (u if prev else 1), cf=cf, deco=deco, t=t, clip=self.clip)
        for f in self.extra: f(cv, t)

    def world(self, t, px, py):
        """Điểm ảnh gốc (px, py) -> tọa độ thế giới (bỏ qua thở/phồng)."""
        x, y, w, rot = keyval(self.pos, t, self.pos[0][1])
        ow, oh = orig_size(self.name)
        s = w / ow; dx = (px - self.ax * ow) * s * (-1 if self.flip else 1); dy = (py - self.ay * oh) * s
        c, si = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        return x + dx * c - dy * si, y + dx * si + dy * c


# ------------------------------------------------------------------ hai bạn nhỏ (bộ hình vẽ của chủ kênh)
POOL = {
    "do": {"": ["do_dung", "do_ok", "do_vaytay", "do_cuoi", "do_dung"], "!": ["do_nhay2", "do_cuoi", "do_tinhnghich", "do_nhay"],
           "~": ["do_tinhnghich", "do_ok"], "?": ["do_suynghi", "do_rut"], "#": ["p4"], "^": ["do_rut", "do_nhay2"]},
    # bỏ xu_tomo, xu_cui (tay đặt trên nón, hình bị lỗi)
    "xu": {"": ["xu_dung", "xu_cuoi2", "xu_dung"], "!": ["xu_nhay", "xu_cuoi", "xu_nhay2", "xu_tinhnghich", "xu_cuoi2"],
           "~": ["xu_ngai", "xu_tinhnghich"], "?": ["xu_ngacnhien2", "xu_ngai", "xu_dung"], "#": ["xu_ngai"], "^": ["xu_ngacnhien", "xu_ngacnhien2"]},
}
IDLE = {"do": "do_dung", "xu": "xu_dung"}
# chiều cao thân (đầu tới chân) so với chiều cao ảnh: tay giơ cao / ngồi xổm làm ảnh cao khác thân
POSE_H = {"do_nhay": 0.98, "do_nhay2": 1.04, "xu_nhay": 0.95, "xu_nhay2": 0.98, "xu_cui": 0.92, "p1": 0.78, "p2": 0.97,
          "p5": 1.0, "p6": 1.02, "p8": 1.0, "xu_ngacnhien": 1.0}
POSE_AX = {"p3": 0.42, "p2": 0.45, "p6": 0.5, "p1": 0.45, "do_chi": 0.44, "xu_chi": 0.44}


class Kid:
    def __init__(self, S, who, x, y, h, flip=False):
        self.who, self.tag = who, ("A" if who == "do" else "B")
        self.pos = [(-1e9, (x, y, h), 0)]
        self.flips = [(-1e9, flip)]
        self.poses = []                    # (t0, t1, tên) ép tư thế
        self.shows = [(-1e9, True)]
        self.sways, self.hops = [], []
        self.z = 0
        S.layers.append(self); self.S = S

    def move(self, t, x=None, y=None, h=None, dur=0.9):
        x0, y0, h0 = keyval(self.pos, t, self.pos[0][1])
        self.pos.append((t, (x if x is not None else x0, y if y is not None else y0, h if h is not None else h0), dur))
        self.pos.sort(key=lambda k: k[0]); return self

    def pose(self, t0, name, t1=1e9): self.poses.append((t0, t1, name)); return self
    def face(self, t, flip): self.flips.append((t, flip)); self.flips.sort(key=lambda k: k[0]); return self
    def show(self, t, on=True): self.shows.append((t, on)); self.shows.sort(key=lambda k: k[0]); return self
    def sway(self, t0, t1, amp=6, per=1.4): self.sways.append((t0, t1, amp, per)); return self
    def hop(self, t, hgt=60, dur=0.45): self.hops.append((t, hgt, dur)); return self

    def pose_at(self, t, ep):
        forced = [p for p in self.poses if p[0] <= t < p[1]]
        if forced: return forced[-1][2], forced[-1][0]
        # câu của mình đang nói (hoặc vừa nói xong < 0.5 s)
        mine = [(i, l) for i, l in enumerate(ep.lines) if l["who"] == self.tag and l["t0"] - 0.08 <= t <= l["t1"] + 0.5]
        if mine:
            i, l = mine[-1]; pool = POOL[self.who].get(l["tone"], POOL[self.who][""])
            return pool[(i * 7 + 3) % len(pool)], l["t0"] - 0.08
        ln = ep.director.speaking(t)
        if ln is not None and ln["tone"] == "^" and t - ln["t0"] < 1.6:
            return POOL[self.who]["^"][0], ln["t0"]
        return IDLE[self.who], None

    def draw(self, cv, t, ep):
        on = True; ton = -1e9
        for ts, v in self.shows:
            if t >= ts: on, ton = v, ts
        u_show = (t - ton) / 0.35
        if not on and u_show >= 1: return
        k = eback(u_show) if on and u_show < 1 else (1 - smooth(u_show) if not on else 1)
        x, y, h = keyval(self.pos, t, self.pos[0][1])
        moving = any(tk <= t < tk + dur for tk, _, dur in self.pos[1:])
        flip = [f for tf, f in self.flips if t >= tf][-1]
        name, tp = self.pose_at(t, ep)
        hh = h * POSE_H.get(name, 1.0)
        rot, sx, sy, dy = 0.0, 1.0, 1.0, 0.0
        b = math.sin(t * 2.3 + (0 if self.who == "do" else 1.7)); sy += 0.007 * b; rot += 0.7 * math.sin(t * 0.9 + len(self.who))
        talk = ep.director.speaking(t)
        if talk is not None and talk["who"] == self.tag:
            lv = ep.level(t); dy -= 12 * lv * abs(math.sin(t * 8.6)); sy *= 1 + 0.02 * lv; rot += 2.2 * lv * math.sin(t * 4.3)
        if tp is not None and 0 <= t - tp < 0.22:                      # đổi tư thế: bật nhẹ
            e = (t - tp) / 0.22; sx *= 1 + 0.06 * (1 - e); sy *= 1 - 0.05 * (1 - e) + 0.08 * math.sin(math.pi * e)
        if moving: dy -= 14 * abs(math.sin(t * 11)); rot += 3 * math.sin(t * 11)
        for t0, t1, amp, per in self.sways:
            if t0 <= t < t1:
                e = smooth((t - t0) / 0.4) * (1 - smooth((t - t1 + 0.4) / 0.4)); rot += amp * e * math.sin(2 * math.pi * (t - t0) / per)
        for t0, hgt, dur in self.hops:
            u = (t - t0) / dur
            if 0 <= u <= 1: dy -= hgt * 4 * u * (1 - u)
        # bóng dưới chân
        sh = max(0.3, 1 + dy / 200)
        cv.drawOval(skia.Rect(x - h * 0.2 * sh, y - 9, x + h * 0.2 * sh, y + 9), fill((20, 30, 10), int(60 * k)))
        sprite(cv, name, x, y + dy, h=hh * k, ax=POSE_AX.get(name, 0.5), ay=1.0, flip=flip, rot=rot, sx=sx, sy=sy, maxdim=1100)


def kids(S, do_xyh, xu_xyh, do_flip=False, xu_flip=False):
    d = Kid(S, "do", *do_xyh, flip=do_flip); x = Kid(S, "xu", *xu_xyh, flip=xu_flip)
    return d, x


# ------------------------------------------------------------------ hiệu ứng vẽ bằng code
def ring(cv, x, y, r, t, t0, col=(255, 230, 60)):
    a = t - t0
    if a < 0: return
    k = eback(a / 0.4); pul = 1 + 0.06 * math.sin(a * 7)
    cv.drawCircle(x, y, r * k * pul, stroke(col, 10, 230))
    cv.drawCircle(x, y, r * k * pul + 14, stroke((255, 255, 255), 4, 160))


def bubble_text(cv, x, y, s, t, t0, dur=1.6, col=(255, 250, 235), tc=(60, 40, 20), size=56, tail=(0, 1)):
    a = t - t0
    if not (0 <= a < dur): return
    k = eback(a / 0.3) * (1 - smooth((a - dur + 0.25) / 0.25))
    w = text_w(s, size) + 60; hh = size + 40
    cv.save(); cv.translate(x, y); cv.scale(k, k); cv.rotate(-4 + 3 * math.sin(a * 9))
    pth = rrect(-w / 2, -hh / 2, w / 2, hh / 2, hh / 2)
    tl = skia.Path(); tl.moveTo(-18, hh / 2 - 4); tl.lineTo(tail[0] * 40 - 30 * tail[0] + 6, hh / 2 + 34); tl.lineTo(18, hh / 2 - 4); tl.close()
    cv.drawPath(tl, fill(col)); cv.drawPath(tl, stroke(tc, 5))
    cv.drawPath(pth, fill(col)); cv.drawPath(pth, stroke(tc, 6))
    cv.drawRect(skia.Rect(-14, hh / 2 - 8, 14, hh / 2 + 2), fill(col))
    text(cv, s, 0, size * 0.36, size, tc)
    cv.restore()


def label(cv, s, x, y, t, t0, dur=3.0, size=50, col=(255, 255, 255), bg=(30, 120, 60), rot=-2):
    a = t - t0
    if not (0 <= a < dur): return
    k = eback(a / 0.35) * (1 - smooth((a - dur + 0.3) / 0.3))
    w = text_w(s, size) + 56
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(k, k)
    cv.drawPath(rrect(-w / 2 + 6, -size * 0.75 + 8, w / 2 + 6, size * 0.6 + 8, 22), fill((0, 0, 0), 70))
    cv.drawPath(rrect(-w / 2, -size * 0.75, w / 2, size * 0.6, 22), fill(bg))
    text(cv, s, 0, size * 0.18, size, col)
    cv.restore()


def magnifier(cv, cx, cy, r, t, t0, t1, draw_inside, handle=(1, 1)):
    """Kính lúp: vòng tròn, bên trong vẽ draw_inside(cv, t) (tọa độ thế giới đã đặt tâm (cx,cy))."""
    if not (t0 <= t < t1 + 0.35): return
    k = eback((t - t0) / 0.4) * (1 - smooth((t - t1) / 0.35))
    if k <= 0.01: return
    cv.save(); cv.translate(cx, cy); cv.scale(k, k)
    hx, hy = handle
    cv.drawPath(capsule((r * 0.7 * hx, r * 0.7 * hy), (r * 1.45 * hx, r * 1.45 * hy), 26), fill((90, 60, 35)))
    cv.drawCircle(0, 0, r + 12, fill((60, 60, 70)))
    cv.save(); pth = skia.Path(); pth.addCircle(0, 0, r); cv.clipPath(pth, doAntiAlias=True)
    cv.drawCircle(0, 0, r, fill((250, 248, 240)))
    draw_inside(cv, t)
    cv.drawCircle(-r * 0.35, -r * 0.4, r * 0.5, radgrad((-r * 0.35, -r * 0.4), r * 0.5, (255, 255, 255), (255, 255, 255), 70, 0))
    cv.restore()
    cv.drawCircle(0, 0, r + 6, stroke((200, 200, 210), 12))
    cv.restore()


def sparkles(cv, x, y, t, t0, n=10, r=160, col=(255, 230, 80)):
    a = t - t0
    if not (0 <= a < 1.2): return
    for i in range(n):
        ang = i / n * 2 * math.pi + i; d = r * eout(a / 0.8) * (0.6 + 0.4 * ((i * 37) % 10) / 10)
        px, py = x + d * math.cos(ang), y + d * math.sin(ang); s = 16 * (1 - a / 1.2)
        star = skia.Path()
        for j in range(8):
            rr = s if j % 2 == 0 else s * 0.38; an = j * math.pi / 4 + a * 3
            (star.moveTo if j == 0 else star.lineTo)(px + rr * math.cos(an), py + rr * math.sin(an))
        star.close(); cv.drawPath(star, fill(col, int(255 * (1 - a / 1.2))))


def iris(cv, r):
    """Che đen ngoài vòng tròn bán kính r ở giữa khung."""
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    p.addRect(skia.Rect(-10, -10, W + 10, H + 10)); p.addCircle(W / 2, H / 2, max(0.1, r))
    cv.drawPath(p, fill((12, 24, 14)))
    if r > 2: cv.drawCircle(W / 2, H / 2, r, stroke((120, 190, 80), 14))


# ------------------------------------------------------------------ âm thanh thêm
def _more_sfx(base):
    def bank():
        b = base(); SR = D.SR; rng = np.random.default_rng(11)
        def x(d): return np.arange(int(d * SR)) / SR
        def croak(f0, d):
            t = x(d); n = np.convolve(rng.standard_normal(len(t)), np.ones(8) / 8, "same")
            v = np.sign(np.sin(2 * np.pi * np.cumsum(f0 * (1 - 0.25 * t / d)) / SR)) * 0.5 + n * 0.8
            return v * np.sin(np.pi * t / d) ** 0.6 * 0.7
        gap = np.zeros(int(0.09 * SR))
        b["gecko"] = np.concatenate([croak(330, 0.16), gap, croak(260, 0.3)])
        def click(d=0.035):                       # tiếng "chắc" của thằn lằn nhà: tặc lưỡi khô, ngắn
            t = x(d); n = rng.standard_normal(len(t)); n = n - np.convolve(n, np.ones(5) / 5, "same")
            return (n * 0.7 + 0.5 * np.sin(2 * np.pi * 2300 * t)) * np.exp(-t * 110)
        cl = [click()]
        for i in range(5): cl += [np.zeros(int((0.11 - 0.006 * i) * SR)), click() * (1 - 0.08 * i)]
        b["thanlan"] = np.concatenate(cl) * 0.9
        t = x(0.25); b["zip"] = np.sin(2 * np.pi * np.cumsum(300 + 2600 * t / 0.25) / SR) * np.exp(-t * 6) * 0.5
        t = x(1.2); b["sparkle"] = sum(np.sin(2 * np.pi * f * t) * np.exp(-(t - d0).clip(0) * 7) * (t >= d0) for f, d0 in
                                       ((2093, 0), (2637, 0.08), (3136, 0.16), (4186, 0.24))) * 0.3
        t = x(0.18); b["chirp"] = np.sin(2 * np.pi * np.cumsum(3200 + 1400 * np.sin(2 * np.pi * 14 * t)) / SR) * np.sin(np.pi * t / 0.18) * 0.25
        t = x(0.5); b["cricket"] = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 30 * t) > 0) * np.sin(np.pi * t / 0.5) * 0.15
        t = x(0.4); b["dig"] = np.convolve(rng.standard_normal(len(t)), np.ones(12) / 12, "same") * np.exp(-t * 7) * 1.5
        t = x(0.12); b["crack"] = rng.standard_normal(len(t)) * np.exp(-t * 45) * 0.8
        return b
    return bank


D.sfx_bank = _more_sfx(D.sfx_bank)


# ------------------------------------------------------------------ tập phim
class EpisodeVe(D.Episode):
    def __init__(self, code, spec_name):
        p = os.path.join(D.ROOT, code, "hinh", "san")
        if p not in DIRS: DIRS.insert(0, p)
        _orig = D.Sec.__init__
        def sec_init(S, *a, **k):
            _orig(S, *a, **k)
            S.layers, S.front_layers, S.trans, S.tint = [], [], "iris", None
        D.Sec.__init__ = sec_init
        try:
            super().__init__(code, spec_name)
        finally:
            D.Sec.__init__ = _orig
        import importlib
        sp = importlib.import_module(spec_name)
        self.caption = getattr(sp, "CAPTION", True)       # False: bỏ chữ thoại dưới màn hình
        self.warp_sfx = getattr(sp, "WARP_SFX", True)     # False: bỏ tiếng "phù" khi chuyển đoạn
        self.zoom = getattr(sp, "ZOOM", True)             # False: máy quay không phóng to (không cắt nhân vật)

    def world(self, cv, S, t, cam=True):
        if cam:
            z, cx, cy = S.cam_at(t)
            if not self.zoom: z = 1.0
            z *= 1 + 0.012 * (0.5 + 0.5 * math.sin(t * 0.23))
            cx += 7 * math.sin(t * 0.17); cy += 4 * math.sin(t * 0.21 + 1)
            z = max(1.0, z); hw, hh = W / 2 / z, H / 2 / z
            cx = min(max(cx, hw), W - hw); cy = min(max(cy, hh), H - hh)
            for t0s, dur, amp in S.shakes:
                u = (t - t0s) / dur
                if 0 <= u <= 1: kk = amp * (1 - u); cx += kk * math.sin(t * 61); cy += kk * math.cos(t * 47)
        scene, prev_scene, shot = S.scene_at(t)
        cv.save()
        if cam: cv.translate(W / 2, H / 2); cv.scale(z, z); cv.translate(-cx, -cy)
        xf = shot is not None and shot[2] == "mo" and prev_scene is not None and t - shot[0] < 0.9
        if xf:                                           # đổi cảnh trong đoạn: hòa dần cảnh cũ sang cảnh mới
            prev_scene(cv, t); cv.saveLayerAlpha(None, int(255 * smooth((t - shot[0]) / 0.9)))
        if scene: scene(cv, t)
        if xf: cv.restore()
        for f in S.mid: f(cv, t)
        items = sorted(S.layers, key=lambda o: o.z if isinstance(o, Prop) else keyval(o.pos, t, o.pos[0][1])[1] / 1000 + o.z)
        for o in items: o.draw(cv, t, self)
        for f in S.front: f(cv, t)
        for o in S.front_layers: o.draw(cv, t, self)
        cv.restore()
        if shot and shot[2] == "flash" and t - shot[0] < 0.22:
            cv.drawRect(skia.Rect(0, 0, W, H), fill((255, 255, 255), int(255 * (1 - (t - shot[0]) / 0.22))))
        if shot and shot[2] == "fade" and t - shot[0] < 0.5:
            cv.drawRect(skia.Rect(0, 0, W, H), fill((0, 0, 0), int(255 * (1 - (t - shot[0]) / 0.5))))

    def frame(self, cv, t):
        S = self.sec_at(t); i = self.secs.index(S)
        nxt = self.secs[i + 1] if i + 1 < len(self.secs) else None
        if nxt and t >= S.t1 + 0.35:
            self.transition(cv, t, S, nxt)
        else:
            self.world(cv, S, t)
            cv.drawRect(skia.Rect(0, 0, W, H), radgrad((W / 2, H / 2), W * 0.64, (0, 0, 0), (0, 0, 0), 0, 70))
            for f in S.over: f(cv, t)
            if i > 0 and t - S.start < 0.5 and self.secs[i - 1].trans == "iris" and self.zoom:
                iris(cv, (W * 0.62) * eout((t - S.start + 0.0) / 0.5) + 2 if t - S.start < 0.5 else W)
        if D.HUD:
            D.logo(cv, 34, 30)
            if S.id != "INTRO": D.title_banner(cv, S.title.upper(), t, S.start + 0.15, "")
        D.draw_fx(cv, S.fx, t); D.draw_fx2(cv, S.fx, t)
        for f in getattr(S, "top", []): f(cv, t)         # vẽ đè lên thẻ/câu đố
        if D.HUD: D.caption(cv, self.lines, t)

    def transition(self, cv, t, S, nxt):
        a = t - (S.t1 + 0.35); dur = max(0.3, nxt.start - (S.t1 + 0.35))
        if S.trans == "may":
            import canh
            fi = 0.5 if self.zoom is False else 0.2          # hòa vô / hòa ra thay cho chớp trắng
            k_in = smooth(a / fi); k_out = smooth((dur - a) / fi)
            if k_in < 1: self.world(cv, S, t)
            elif k_out < 1: self.world(cv, nxt, t)
            cv.saveLayerAlpha(None, int(255 * min(k_in, k_out)))
            canh.tunnel(cv, t, hue=0.25)
            sx = 1 + 0.04 * math.sin(t * 40)
            sprite(cv, "d1", W / 2 + 30 * math.sin(t * 3), H / 2 + 24 * math.sin(t * 4.3), h=430 * sx, ay=0.5, rot=6 * math.sin(t * 5))
            cv.restore()
            return
        if S.trans == "mo" or (not self.zoom and S.trans == "iris"):
            # hòa dần sang đoạn mới, cảnh mới trôi nhẹ từ phải vào (không phóng to, không che đen)
            u = smooth(a / dur)
            self.world(cv, S, t)
            cv.drawRect(skia.Rect(0, 0, W, H), radgrad((W / 2, H / 2), W * 0.64, (0, 0, 0), (0, 0, 0), 0, 70))
            cv.saveLayerAlpha(None, int(255 * u)); cv.save(); cv.translate(90 * (1 - u), 0)
            self.world(cv, nxt, t); cv.restore()
            cv.drawRect(skia.Rect(0, 0, W, H), radgrad((W / 2, H / 2), W * 0.64, (0, 0, 0), (0, 0, 0), 0, 70))
            cv.restore(); return
        if S.trans == "cat":
            (self.world(cv, S, t) if a < dur / 2 else self.world(cv, nxt, t)); return
        # iris: thu nhỏ vòng tròn trên cảnh cũ, giữ đen, rồi mở trên cảnh mới (mở nốt ở đầu đoạn mới)
        if a < dur * 0.5:
            self.world(cv, S, t); iris(cv, W * 0.62 * (1 - smooth(a / (dur * 0.5))))
        else:
            cv.drawRect(skia.Rect(0, 0, W, H), fill((12, 24, 14)))
            k = (a - dur * 0.5) / (dur * 0.5)
            cv.save(); cv.translate(W / 2, H / 2); cv.scale(0.8 + 0.2 * eback(k), 0.8 + 0.2 * eback(k)); cv.rotate(-6 + 6 * k)
            sprite(cv, "t2", 0, 0, w=300, ay=0.5, alpha=min(1, k * 3) * (1 - smooth((k - 0.8) / 0.2)), cf=cf_of(COLOR["sang"]))
            cv.restore()
