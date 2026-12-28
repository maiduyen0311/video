"""Dựng video hoạt hình 2D Đô & Xu (16:9) từ timeline giọng đọc + dàn cảnh.

python dung_phim.py khunglong02 tap02            -> render cả tập (song song nhiều nhân CPU)
python dung_phim.py khunglong02 tap02 preview    -> ảnh xem trước vài khung hình (…/_preview)
python dung_phim.py khunglong02 tap02 thu 60 80  -> render thử đoạn 60s–80s
"""
import os, sys, json, math, random, subprocess, importlib
import numpy as np
import skia
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ve import *
import nhan_vat, dien_xuat, canh, con_vat, bieu_tuong
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H, SR = 1920, 1080, 44100
FPS = int(os.environ.get("DOXU_FPS", "30"))          # 60 cho bản Remotion
HUD = os.environ.get("DOXU_HUD", "1") != "0"           # 0: chữ/huy hiệu do Remotion vẽ
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
YELLOW, PINK, BLUE = (255, 214, 0), (240, 90, 150), (30, 130, 220)


def norm(w):
    return w.lower().strip(".,!?…:;\"'()–-")


# ====================================================================== section
class Sec:
    def __init__(self, sid, title, lines, start, end, level):
        self.id, self.title, self.lines = sid, title, lines
        self.t0, self.t1 = lines[0]["t0"], lines[-1]["t1"]
        self.start, self.end = start, end
        self.words = [(a, norm(w)) for ln in lines for a, b, w in ln["words"]]
        self.ptr = 0
        self.year = ""
        self.scene = None             # hàm vẽ nền (cv, t)
        self.mid, self.front = [], []  # lớp vẽ (cv, t): sau nền / trước nhân vật
        self.over = []                # lớp vẽ sau cùng trong không gian thế giới
        self.cams = [(start, 1.0, W / 2, H / 2, 1.1)]   # (t, zoom, cx, cy, thời gian chuyển)
        self.shots = []               # (t, scene_fn | None, kiểu chuyển "whip"|"cut"|"flash", hướng)
        self.shakes = []              # (t, dur, amp)
        self.fx = []                  # (t, kind, args, dur)
        self.sfx = []                 # (t, name, gain)
        self.do = dien_xuat.Actor("do", 540, canh.GY, 0.85)
        self.xu = dien_xuat.Actor("xu", 320, canh.GY, 0.85)
        self.focus = (1250, 600)
        self.warn = []
        self.amb = None               # âm nền: "lava" | "sea" | "forest" | None
        self.mood = next((l.get("mood", "") for l in lines if l.get("mood")), "")

    # --- tìm thời điểm theo từ kích hoạt (lần lượt)
    def cue(self, word, after=None, d=0.0):
        ws = [norm(x) for x in word.lower().split()]
        start = 0
        if after is not None:
            start = next((i for i, (a, _) in enumerate(self.words) if a >= after), len(self.words))
        for exact in (True, False):
            for i in range(start, len(self.words) - len(ws) + 1):
                ok = all((self.words[i + k][1] == ws[k]) if exact else (ws[k] in self.words[i + k][1]) for k in range(len(ws)))
                if ok:
                    self.ptr = i
                    return self.words[i][0] + d
        self.warn.append(f"{self.id}: không thấy '{word}'")
        return (self.words[self.ptr][0] if self.words else self.t0) + d

    def L(self, i):
        return self.lines[i]

    def cam(self, t, zoom, cx, cy, dur=1.1):
        self.cams.append((t, zoom, cx, cy, dur)); self.cams.sort(key=lambda c: c[0])

    def shot(self, t, scene=None, kind="whip", dirx=1, cam=None, sfx=True):
        """Đổi cảnh quay trong cùng một đoạn: scene mới (hoặc giữ), kiểu chuyển, camera mới (cắt ngay)."""
        self.shots.append((t, scene, kind, dirx)); self.shots.sort(key=lambda s_: s_[0])
        if cam: self.cam(t, *cam, dur=0.001)
        if sfx: self.sfx.append((t - 0.05, "whoosh", 0.55 if kind == "whip" else 0.3))

    def shake(self, t, dur=0.8, amp=14):
        self.shakes.append((t, dur, amp))

    def scene_at(self, t):
        sc = self.scene; prev = None; cur = None
        for s_ in self.shots:
            if t >= s_[0]:
                prev = sc
                if s_[1] is not None: sc = s_[1]
                cur = s_
        return sc, prev, cur

    def cam_at(self, t):
        z, x, y = self.cams[0][1:4]
        for i, (tc, zc, xc, yc, dur) in enumerate(self.cams):
            if t >= tc:
                prev = (z, x, y)
                u = smooth((t - tc) / dur) if dur > 0.01 else 1.0
                z, x, y = lerp(prev[0], zc, u), lerp(prev[1], xc, u), lerp(prev[2], yc, u)
        if not getattr(self, "free_cam", False):   # không để lộ viền ngoài khung cảnh
            z = max(1.0, z); hw, hh = W / 2 / z, H / 2 / z
            x = min(max(x, hw), W - hw); y = min(max(y, hh), H - hh)
        return z, x, y

    def card(self, t, text, icon=None, dur=3.4, col=(30, 150, 80), n=1):
        self.fx.append((t, "card", (text, icon, col, n), dur)); self.sfx.append((t, "pop", 0.5))

    def big(self, t, text, dur=2.6, col=YELLOW):
        self.fx.append((t, "big", (text, col), dur)); self.sfx.append((t, "ding", 0.35))

    def stamp(self, t, text, col=(230, 40, 40), dur=2.0):
        self.fx.append((t, "stamp", (text, col), dur)); self.sfx.append((t, "thud", 0.6))

    def vs(self, t, kinds, label, sizes=None, sep="≈", dur=3.8, col=(30, 120, 200)):
        """Thẻ so sánh: hai (hoặc ba) hình cạnh nhau + nhãn. sizes: tỉ lệ từng hình."""
        self.fx.append((t, "vs", (kinds, label, sizes or [1.0] * len(kinds), sep, col), dur)); self.sfx.append((t, "pop", 0.5))

    def bars(self, t, rows, title, dur=4.5):
        """Biểu đồ cột ngang: rows [(nhãn, giá trị, màu, icon|None)]."""
        self.fx.append((t, "bars", (rows, title), dur)); self.sfx.append((t, "pop", 0.5))
        for k in range(len(rows)): self.sfx.append((t + 0.35 + k * 0.35, "tick", 0.35))

    def extinct(self, t, dur=6.0, n=10, gone=8.5, label="8–9 PHẦN 10 LOÀI BIỂN BIẾN MẤT", kinds=None):
        """Đồ họa tuyệt chủng: n loài, lần lượt tắt dần, bộ đếm lùi. kinds: tên biểu tượng (tùy chọn)."""
        self.fx.append((t, "extinct", (n, gone, label, kinds), dur))
        for k in range(int(gone)): self.sfx.append((t + 0.8 + k * 0.42, "tick", 0.4))
        self.sfx.append((t + 0.8 + int(gone) * 0.42 + 0.2, "thud", 0.6))

    def quiz(self, t, question, options, dur=8.0, secs=5):
        """Câu đố chọn nhanh A/B/C + đồng hồ đếm ngược."""
        self.fx.append((t, "quiz", (question, options, secs), dur)); self.sfx.append((t, "ding", 0.4))
        for k in range(secs): self.sfx.append((t + dur - secs - 0.2 + k, "tick", 0.45))

    def measure(self, t, x0, x1, y, label, dur=3.5, vertical=False):
        self.fx.append((t, "measure", (x0, x1, y, label, vertical), dur)); self.sfx.append((t, "pop", 0.4))


def anim(t, t0, dur=0.6):
    return smooth((t - t0) / dur) if t0 is not None else 0.0


# ====================================================================== HUD
def logo(cv, x, y):
    w = text_w("KHÁM PHÁ VUI", 34) + 90
    cv.drawPath(rrect(x, y, x + w, y + 62, 31), fill((255, 255, 255), 235))
    cv.drawPath(rrect(x, y, x + w, y + 62, 31), stroke((20, 110, 60), 4))
    cv.drawPath(oval(x + 34, y + 31, 22, 22), fill((40, 160, 80)))
    cv.drawPath(oval(x + 34, y + 31, 11, 13), fill((255, 255, 255)))
    cv.drawPath(oval(x + 36, y + 32, 6, 7), fill((20, 40, 30)))
    text(cv, "KHÁM PHÁ VUI", x + 64, y + 44, 34, (16, 90, 50), align="l")


def year_badge(cv, s, t_in, t):
    if not s: return
    k = eback((t - t_in) / 0.45)
    w = text_w(s, 40) + 110; x1 = W - 36; x0 = x1 - w; y0 = 30
    cv.save(); cv.translate(x1, y0 + 34); cv.scale(k, k); cv.translate(-x1, -(y0 + 34))
    cv.drawPath(rrect(x0, y0, x1, y0 + 68, 34), fill((30, 20, 60), 225))
    cv.drawPath(rrect(x0, y0, x1, y0 + 68, 34), stroke((255, 214, 0), 4))
    cx, cy = x0 + 40, y0 + 34
    cv.drawPath(oval(cx, cy, 20, 20), fill((255, 255, 255))); cv.drawPath(oval(cx, cy, 20, 20), stroke((255, 214, 0), 4))
    a = t * 3; cv.drawLine(cx, cy, cx + 13 * math.cos(a), cy + 13 * math.sin(a), stroke((220, 40, 40), 3.5))
    cv.drawLine(cx, cy, cx, cy - 10, stroke(OUT, 3.5))
    text(cv, s, x0 + 72, y0 + 48, 40, (255, 255, 255), align="l")
    cv.restore()


def title_banner(cv, title, t, t_in, year=""):
    a = t - t_in
    if a < 0: return
    if a < 3.0:
        k = eback(a / 0.5); out = smooth((a - 2.5) / 0.5)
        y = lerp(470, 150, out); sc = lerp(1.0, 0.55, out) * k
        cv.save(); cv.translate(W / 2, y); cv.scale(sc, sc)
        w = text_w(title, 86) + 120
        cv.drawPath(rrect(-w / 2 + 8, -70 + 10, w / 2 + 8, 70 + 10, 40), fill((0, 0, 0), 90))
        cv.drawPath(rrect(-w / 2, -70, w / 2, 70, 40), fill((20, 140, 70)))
        cv.drawPath(rrect(-w / 2, -70, w / 2, 70, 40), stroke((255, 255, 255), 8))
        text(cv, title, 0, 30, 86, (255, 214, 0), outline=10, oc=(10, 60, 30))
        cv.restore()
    else:
        x0, x1 = 420, W - 36 - (text_w(year, 40) + 110) - 24   # giữa logo và huy hiệu năm
        fs = 40
        while text_w(title, fs) + 60 > x1 - x0 and fs > 22: fs -= 2
        w = text_w(title, fs) + 60; cx = min(W / 2, (x0 + x1) / 2) if W / 2 + w / 2 > x1 else W / 2
        cv.drawPath(rrect(cx - w / 2, 34, cx + w / 2, 96, 31), fill((20, 140, 70), 225))
        cv.drawPath(rrect(cx - w / 2, 34, cx + w / 2, 96, 31), stroke((255, 255, 255), 4))
        text(cv, title, cx, 65 + fs * 0.35, fs, (255, 255, 255))


def caption(cv, lines, t):
    ln = None
    for l in lines:
        if l["t0"] - 0.1 <= t <= l["t1"] + 0.35: ln = l; break
    if not ln or not ln["words"]: return
    ws = ln["words"]; groups, g = [], []
    for w in ws:
        g.append(w)
        if len(g) >= 7 or w[2][-1:] in ".?!,…:": groups.append(g); g = []
    if g: groups.append(g)
    cur = groups[0]
    for gr in groups:
        if gr[0][0] - 0.05 <= t: cur = gr
    size = 54; sp = text_w(" ", size) * 1.7
    tw = sum(text_w(w[2], size) for w in cur) + sp * (len(cur) - 1)
    who = "Đô" if ln["who"] == "A" else "Xu"; wc = BLUE if ln["who"] == "A" else PINK
    nw = text_w(who, 40) + 36
    total = nw + 16 + tw
    x = W / 2 - total / 2; y = 1018
    cv.drawPath(rrect(x - 26, y - 56, x + total + 26, y + 22, 26), fill((0, 0, 0), 150))
    cv.drawPath(rrect(x - 12, y - 46, x + nw - 12, y + 10, 22), fill(wc))
    text(cv, who, x - 12 + nw / 2, y - 3, 40, (255, 255, 255))
    xx = x + nw + 16
    for w in cur:
        on = w[0] <= t
        active = w[0] <= t < w[1] + 0.08
        c = YELLOW if on else (255, 255, 255)
        if active:
            cv.save(); cv.translate(xx + text_w(w[2], size) / 2, y - 18); cv.scale(1.05, 1.05); cv.translate(-(xx + text_w(w[2], size) / 2), -(y - 18))
        text(cv, w[2], xx, y, size, c, outline=9, oc=(0, 0, 0), align="l")
        if active: cv.restore()
        xx += text_w(w[2], size) + sp


def draw_fx(cv, fx, t):
    cards = [f for f in fx if f[1] == "card" and f[0] <= t < f[0] + f[3]]
    for i, (t0, kind, args, dur) in enumerate(cards[-1:]):
        txt, ic, col, n = args; a = t - t0
        k = eback(a / 0.4) * (1 - smooth((a - dur + 0.3) / 0.3))
        if k <= 0.01: continue
        w = max(420, text_w(txt, 46) + 70); h = 300 if ic else 130
        cx, cy = min(W - 330, W - w / 2 - 50), 330
        cv.save(); cv.translate(cx, cy); cv.scale(k, k); cv.rotate(-3 + 2 * math.sin(a * 2))
        cv.drawPath(rrect(-w / 2 + 10, -h / 2 + 12, w / 2 + 10, h / 2 + 12, 30), fill((0, 0, 0), 80))
        cv.drawPath(rrect(-w / 2, -h / 2, w / 2, h / 2, 30), fill((255, 253, 240)))
        cv.drawPath(rrect(-w / 2, -h / 2, w / 2, h / 2, 30), stroke(col, 9))
        if ic:
            for j in range(n):
                con_vat.icon(cv, ic, (j - (n - 1) / 2) * 150, -30, 0.75 if n > 1 else 0.95, t)
        text(cv, txt, 0, h / 2 - 34, 46, col)
        cv.restore()
    for t0, kind, args, dur in fx:
        a = t - t0
        if not (0 <= a < dur): continue
        fade = 1 - smooth((a - dur + 0.3) / 0.3)
        if kind == "big":
            txt, col = args; k = eback(a / 0.35) * (1 + 0.025 * math.sin(a * 8))
            cv.save(); cv.translate(W / 2, 250); cv.scale(k, k)
            text(cv, txt, 0, 0, 92, col, outline=16, oc=(20, 20, 30), a=int(255 * fade))
            cv.restore()
        elif kind == "stamp":
            txt, col = args; k = lerp(2.2, 1.0, eout(a / 0.22))
            cv.save(); cv.translate(W / 2 + 200, 330); cv.rotate(-8); cv.scale(k, k)
            w = text_w(txt, 84) + 80
            cv.drawPath(rrect(-w / 2, -70, w / 2, 50, 18), fill((255, 255, 255), int(215 * fade)))
            cv.drawPath(rrect(-w / 2, -70, w / 2, 50, 18), stroke(col, 12, int(255 * fade)))
            text(cv, txt, 0, 10, 84, col, a=int(255 * fade))
            cv.restore()


def name_tag(cv, name, spoken, a, dur):
    k = eback(a / 0.35) * (1 - smooth((a - dur + 0.35) / 0.35))
    if k <= 0.01: return
    w = max(text_w(name, 44), text_w("đọc: " + spoken, 28)) + 60
    x0, y0 = 34, 108
    cv.save(); cv.translate(x0, y0); cv.scale(k, k)
    cv.drawPath(rrect(4, 6, w + 4, 112, 22), fill((0, 0, 0), 70))
    cv.drawPath(rrect(0, 0, w, 106, 22), fill((24, 40, 70), 235))
    cv.drawPath(rrect(0, 0, w, 106, 22), stroke((255, 214, 0), 4))
    text(cv, name, 30, 50, 44, (255, 214, 0), align="l")
    text(cv, "đọc: " + spoken, 30, 88, 28, (230, 240, 255), align="l", name="seguisb.ttf")
    cv.restore()


def panel(cv, w, h, col, k, cy=360):
    cx = W - w / 2 - 50
    cv.translate(cx, cy); cv.scale(k, k)
    cv.drawPath(rrect(-w / 2 + 10, -h / 2 + 12, w / 2 + 10, h / 2 + 12, 30), fill((0, 0, 0), 80))
    cv.drawPath(rrect(-w / 2, -h / 2, w / 2, h / 2, 30), fill((255, 253, 240)))
    cv.drawPath(rrect(-w / 2, -h / 2, w / 2, h / 2, 30), stroke(col, 9))


def draw_fx2(cv, fx, t):
    st = [f[0] for f in fx if f[1] == "stamp" and f[0] <= t < f[0] + f[3]]
    if st:      # dấu "đóng mộc" đang hiện: ẩn bảng/thẻ bắt đầu trước nó để không chồng nhau
        fx = [f for f in fx if not (f[1] in ("vs", "bars") and f[0] < max(st))]
    for t0, kind, args, dur in fx:
        a = t - t0
        if not (0 <= a < dur): continue
        k = eback(a / 0.4) * (1 - smooth((a - dur + 0.3) / 0.3))
        if k <= 0.01: continue
        if kind == "name":
            name_tag(cv, args[0], args[1], a, dur)
        elif kind == "vs":
            kinds, label, sizes, sep, col = args
            n = len(kinds); w = max(560, 260 * n + 80, text_w(label, 44) + 70); h = 360
            cv.save(); panel(cv, w, h, col, k)
            for j, (kd, sz) in enumerate(zip(kinds, sizes)):
                x = (j - (n - 1) / 2) * 260
                pop = eback((a - 0.15 - j * 0.25) / 0.4)
                if pop > 0:
                    cv.save(); cv.translate(x, 10); cv.scale(pop, pop)
                    bieu_tuong.draw_icon(cv, kd, 0, 0, 1.15 * sz, t)
                    cv.restore()
                if j < n - 1: text(cv, sep, x + 130, -20, 70, col)
            text(cv, label, 0, h / 2 - 34, 44, col)
            cv.restore()
        elif kind == "bars":
            rows, title = args
            n = len(rows); w = 860; h = 140 + n * 112
            vmax = max(r[1] for r in rows)
            cv.save(); panel(cv, w, h, (30, 120, 200), k, cy=380)
            text(cv, title, 0, -h / 2 + 62, 44, (30, 90, 170))
            for j, (lab, val, col, ic) in enumerate(rows):
                y = -h / 2 + 128 + j * 112
                g = eout((a - 0.35 - j * 0.35) / 0.6)
                x0 = -w / 2 + 40; L = (w - 230) * val / vmax * g
                text(cv, lab, x0, y + 6, 38, (50, 50, 60), align="l")
                cv.drawPath(rrect(x0, y + 22, x0 + max(28, L), y + 72, 16), fill(col))
                cv.drawPath(rrect(x0, y + 22, x0 + max(28, L), y + 72, 16), stroke(OUT, 4))
                if ic and g > 0.2: bieu_tuong.draw_icon(cv, ic, w / 2 - 75, y + 30, 0.42, t)
            cv.restore()
        elif kind == "extinct":
            n, gone, label = args[:3]
            icons = args[3] if len(args) > 3 else None
            w, h = 1240, 400
            cv.save(); cv.translate(W / 2, 420); cv.scale(k, k)
            cv.drawPath(rrect(-w / 2, -h / 2, w / 2, h / 2, 30), fill((20, 16, 24), 230))
            cv.drawPath(rrect(-w / 2, -h / 2, w / 2, h / 2, 30), stroke((230, 60, 50), 8))
            kinds = ["trilobite", "ca", "oc", "ca", "trilobite", "oc", "ca", "trilobite", "oc", "ca"]
            dead = 0
            for j in range(n):
                tj = 0.8 + j * 0.42
                full = j < int(gone); half = (not full) and j < gone
                u = clamp((a - tj) / 0.35) * (1.0 if full else (0.5 if half else 0))
                if full and a > tj: dead += 1
                x = -w / 2 + 80 + j * ((w - 160) / (n - 1)); y = -40
                cv.save(); cv.translate(x, y); cv.scale(1.5, 1.5)
                c = mix((120, 210, 240), (80, 80, 86), u); al = int(255 * (1 - 0.55 * u))
                cv.drawPath(rrect(-38, -38, 38, 38, 12), fill((255, 255, 255), int(30 + 20 * (1 - u))))
                if icons:
                    cv.saveLayerAlpha(None, al)
                    bb = bieu_tuong.bbox(icons[j]); sc = 66 / max(bb[1] - bb[0], bb[3] - bb[2])
                    bieu_tuong.draw_icon(cv, icons[j], -sc * (bb[0] + bb[1]) / 2, -sc * (bb[2] + bb[3]) / 2, sc, t)
                    cv.restore()
                    if u > 0: cv.drawPath(rrect(-38, -38, 38, 38, 12), fill((40, 40, 46), int(170 * u)))
                elif kinds[j] == "trilobite":
                    cv.drawPath(oval(0, 0, 30, 20), fill(c, al)); cv.drawLine(0, -18, 0, 18, stroke((40, 40, 50), 3, al))
                    for q in (-10, 10): cv.drawLine(-26, q * 0.6, 26, q * 0.6, stroke((40, 40, 50), 2, al))
                elif kinds[j] == "oc":
                    cv.drawPath(oval(0, 0, 26, 26), fill(c, al)); cv.drawPath(oval(4, -2, 11, 11), stroke((40, 40, 50), 3, al))
                else:
                    cv.drawPath(P([(-30, 0), (0, -16), (20, 0), (34, -14), (34, 14), (20, 0), (0, 16)], tension=0.4), fill(c, al))
                    cv.drawPath(oval(-16, -3, 3, 3), fill((20, 20, 30), al))
                if full and a > tj + 0.15:
                    kx = eback((a - tj - 0.15) / 0.25)
                    cv.drawLine(-28 * kx, -28 * kx, 28 * kx, 28 * kx, stroke((240, 60, 50), 8)); cv.drawLine(28 * kx, -28 * kx, -28 * kx, 28 * kx, stroke((240, 60, 50), 8))
                if half and a > tj + 0.15: text(cv, "?", 0, 16, 50, (255, 214, 0))
                cv.restore()
            alive = n - dead
            text(cv, f"CÒN LẠI: {alive}/{n}" if (alive > n - int(gone) or gone == int(gone)) else f"CÒN LẠI: 1–2/{n}", 0, 90, 72, (255, 214, 0), outline=10, oc=(60, 10, 10))
            text(cv, label, 0, 160, 44, (255, 255, 255))
            cv.restore()
        elif kind == "quiz":
            q, opts, secs = args
            w, h = 1500, 560
            cv.save(); cv.translate(W / 2, 470); cv.scale(k, k)
            cv.drawPath(rrect(-w / 2 + 12, -h / 2 + 14, w / 2 + 12, h / 2 + 14, 40), fill((0, 0, 0), 90))
            cv.drawPath(rrect(-w / 2, -h / 2, w / 2, h / 2, 40), fill((255, 250, 230)))
            cv.drawPath(rrect(-w / 2, -h / 2, w / 2, h / 2, 40), stroke((240, 120, 40), 10))
            text(cv, "CÂU ĐỐ!", 0, -h / 2 + 80, 70, (240, 110, 30), outline=10, oc=(255, 255, 255))
            text(cv, q, 0, -h / 2 + 150, 42, (40, 40, 60))
            cols = [(230, 70, 70), (40, 150, 80), (40, 110, 210)]
            for j, (lab, ic) in enumerate(opts):
                x = (j - 1) * 470; y = 70
                pop = eback((a - 0.4 - j * 0.3) / 0.4)
                if pop <= 0: continue
                cv.save(); cv.translate(x, y); cv.scale(pop, pop)
                cv.drawPath(rrect(-210, -130, 210, 160, 30), fill((255, 255, 255)))
                cv.drawPath(rrect(-210, -130, 210, 160, 30), stroke(cols[j], 8))
                cv.drawPath(oval(-170, -110, 44, 44), fill(cols[j]))
                text(cv, "ABC"[j], -170, -94, 52, (255, 255, 255))
                if ic: bieu_tuong.draw_icon(cv, ic, 0, 30, 1.0, t)
                text(cv, lab, 0, 136, 38, cols[j])
                cv.restore()
            tc = a - (dur - secs - 0.2)
            if tc > 0:
                left = max(0, secs - int(tc)); u = tc % 1
                cx, cy = w / 2 - 90, -h / 2 + 90
                cv.drawPath(oval(cx, cy, 62, 62), fill((40, 40, 60)))
                arc = skia.Path(); arc.addArc(skia.Rect(cx - 52, cy - 52, cx + 52, cy + 52), -90, 360 * (1 - tc / secs))
                cv.drawPath(arc, stroke((255, 214, 0), 12))
                text(cv, str(left) if left else "0", cx, cy + 22, 64, (255, 255, 255))
            cv.restore()


def draw_measure_world(cv, fx, t):
    for t0, kind, args, dur in fx:
        if kind != "measure": continue
        a = t - t0
        if not (0 <= a < dur): continue
        x0, x1, y, label, vert = args
        g = eout(a / 0.6); al = int(255 * (1 - smooth((a - dur + 0.3) / 0.3)))
        if vert:
            ya, yb = x0, lerp(x0, x1, g)
            cv.drawLine(y, ya, y, yb, stroke((255, 255, 255), 14, al)); cv.drawLine(y, ya, y, yb, stroke((230, 40, 40), 7, al))
            for yy in (ya, yb): cv.drawLine(y - 22, yy, y + 22, yy, stroke((230, 40, 40), 7, al))
            text(cv, label, y + 30, (x0 + x1) / 2, 56, (255, 255, 255), outline=10, oc=(200, 30, 30), align="l", a=al)
        else:
            xa, xb = x0, lerp(x0, x1, g)
            cv.drawLine(xa, y, xb, y, stroke((255, 255, 255), 14, al)); cv.drawLine(xa, y, xb, y, stroke((230, 40, 40), 7, al))
            for xx in (xa, xb): cv.drawLine(xx, y - 22, xx, y + 22, stroke((230, 40, 40), 7, al))
            text(cv, label, (x0 + x1) / 2, y - 30, 56, (255, 255, 255), outline=10, oc=(200, 30, 30), a=al)


# ====================================================================== tập phim
class Episode:
    def __init__(self, code, spec_name):
        self.code = code
        A = os.path.join(ROOT, code, "audio")
        self.tl = json.load(open(os.path.join(A, "timeline.json"), encoding="utf-8"))
        self.wav = os.path.join(A, f"{code}-dai.wav")
        self.total = self.tl["dur"]
        self.lines = self.tl["lines"]
        self.voice = self.load_voice()
        self.lvl = self.levels()
        spec = importlib.import_module(spec_name)
        ids = list(self.tl["titles"].keys())
        self.secs = []
        for i, sid in enumerate(ids):
            ls = [l for l in self.lines if l["sec"] == sid]
            start = 0.0 if i == 0 else ls[0]["t0"] - 1.0
            nxt = [l for l in self.lines if ids.index(l["sec"]) == i + 1] if i + 1 < len(ids) else None
            end = (nxt[0]["t0"] - 1.0) if nxt else self.total + 1
            S = Sec(sid, self.tl["titles"][sid], ls, start, end, self.level)
            self.secs.append(S)
        vocab = {k: v for k, v in self.tl.get("vocab", {}).items() if len(k) > 1}
        self.director = dien_xuat.Director(self.lines, self.level, names=vocab.keys())
        spec.build(self)
        for i, S in enumerate(self.secs):
            if i > 0 and S.year: S.sfx.append((S.start + 0.25, "ting", 0.5))      # tiếng "ting" khi hiện năm
            if S.id == "OUTRO": continue
            seen = set()
            for ln in S.lines:                                                    # thẻ tên khoa học, lần đầu nhắc
                for tn, nm in ln.get("names", []):
                    if nm in vocab and nm not in seen and not getattr(S, "no_tags", False):
                        seen.add(nm); S.fx.append((tn, "name", (nm, vocab[nm]), 4.5))
            # thở dài nhẹ trước câu chốt tỉnh bơ của Xu (cách một câu)
            pun = [l for l in S.lines if l["tone"] == "~" and l["who"] == "B"]
            for j, l in enumerate(pun):
                if j % 2 == 0: S.sfx.append((l["t0"] - 0.42, "sigh", 0.5))
        self.warn = [w for S in self.secs for w in S.warn]

    def load_voice(self):
        raw = subprocess.run([FF, "-loglevel", "error", "-i", self.wav, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                             capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

    def levels(self):
        hop = SR // 60   # 60 giá trị / giây cho miệng mượt
        n = len(self.voice) // hop
        r = np.sqrt(np.mean(self.voice[: n * hop].reshape(n, hop) ** 2, axis=1))
        ref = np.percentile(r[r > 0.01], 90) if np.any(r > 0.01) else 1
        v = np.clip((r - 0.012) / (ref - 0.012), 0, 1) ** 0.75
        return v

    def level(self, t):
        i = int(t * 60)
        return float(self.lvl[i]) if 0 <= i < len(self.lvl) else 0.0

    def sec_at(self, t):
        cur = self.secs[0]
        for S in self.secs:
            if t >= S.start: cur = S
        return cur

    def prev_end(self, S):
        i = self.secs.index(S)
        return self.secs[i - 1].t1 + 0.35 if i else -1

    # ---------------------------------------------------------- một khung hình
    def frame(self, cv, t):
        S = self.sec_at(t)
        i = self.secs.index(S)
        tun0 = self.prev_end(S)
        if i > 0 and t < S.start + 0.0 and t >= tun0:
            pass
        # đường hầm thời gian giữa hai đoạn
        nxt = self.secs[i + 1] if i + 1 < len(self.secs) else None
        if nxt and t >= S.t1 + 0.35:
            self.draw_tunnel(cv, t, S, nxt); return
        z, cx, cy = S.cam_at(t)
        # camera "thở" nhẹ + nhấn vào câu hào hứng / rung khi hét
        z *= 1 + 0.014 * (0.5 + 0.5 * math.sin(t * 0.23))
        cx += 9 * math.sin(t * 0.17); cy += 5 * math.sin(t * 0.21 + 1)
        ln = self.director.speaking(t)
        if ln is not None and ln["tone"] in "!^" and ln["tone"]:
            u = t - ln["t0"]; amp_ = 0.04 if ln["tone"] == "^" else 0.016
            bump = amp_ * eout(u / 0.25) * (1 - smooth((u - 0.7) / 1.2))
            z *= 1 + bump
            if ln["tone"] == "^" and u < 0.6:
                sh = 7 * (1 - u / 0.6); cx += sh * math.sin(t * 70); cy += sh * math.cos(t * 57)
        if not getattr(S, "free_cam", False):
            z = max(1.0, z); hw, hh = W / 2 / z, H / 2 / z
            cx = min(max(cx, hw), W - hw); cy = min(max(cy, hh), H - hh)
        for t0s, dur, amp in S.shakes:                      # rung máy (bước chân khổng lồ, tiếng gầm)
            u = (t - t0s) / dur
            if 0 <= u <= 1:
                k = amp * (1 - u); cx += k * math.sin(t * 61); cy += k * math.cos(t * 47)
        scene, prev_scene, shot = S.scene_at(t)
        whip = 0.0
        if shot and shot[2] == "whip" and t - shot[0] < 0.32:
            whip = (1 - eout((t - shot[0]) / 0.32)) * shot[3]
        cv.save()
        if whip:
            cv.translate(W * whip, 0)
            if prev_scene:                                   # cảnh cũ trượt ra
                cv.save(); cv.translate(-W * (1 if whip > 0 else -1), 0)
                cv.translate(W / 2, H / 2); cv.scale(z, z); cv.translate(-cx, -cy); prev_scene(cv, t); cv.restore()
        cv.translate(W / 2, H / 2); cv.scale(z, z); cv.translate(-cx, -cy)
        if scene: scene(cv, t)
        for f in S.mid: f(cv, t)
        # nhân vật
        actors = [S.xu, S.do]
        poses = {}
        for a in actors:
            other = S.do if a is S.xu else S.xu
            poses[a.who] = self.director.pose(a, t, other_x=other.x_at(t), focus=S.focus)
        for a in actors:
            if getattr(a, "hidden", None) and a.hidden(t): continue
            p = poses[a.who]; p["helmet"] = getattr(a, "helmet", False)
            jh, _ = a.jump_at(t)
            nhan_vat.draw_shadow(cv, p["x"], a.gy_at(t), a.s_at(t), p["hop"] + jh)
            nhan_vat.draw(cv, a.who, p)
        for f in S.front: f(cv, t)
        draw_measure_world(cv, S.fx, t)
        cv.restore()
        vig = 150 if S.mood in ("sau", "toi") else 80
        cv.drawRect(skia.Rect(0, 0, W, H), radgrad((W / 2, H / 2), W * 0.62, (0, 0, 0), (0, 0, 0), 0, vig))
        for f in S.over: f(cv, t)
        if whip:
            import ve_tap05
            ve_tap05.speed_lines(cv, t, abs(whip) * 1.5, dirx=1 if whip > 0 else -1)
        if shot and shot[2] == "flash" and t - shot[0] < 0.22:
            cv.drawRect(skia.Rect(0, 0, W, H), fill((255, 255, 255), int(255 * (1 - (t - shot[0]) / 0.22))))
        # chuyển cảnh: chớp trắng khi vừa ra khỏi đường hầm
        if i > 0 and t - S.start < 0.25:
            cv.drawRect(skia.Rect(0, 0, W, H), fill((255, 255, 255), int(255 * (1 - (t - S.start) / 0.25))))
        # HUD
        if HUD:
            logo(cv, 34, 30)
            year_badge(cv, S.year, S.start, t)
            if S.id != "INTRO": title_banner(cv, S.title.upper(), t, S.start + 0.15, S.year)
        draw_fx(cv, S.fx, t)
        draw_fx2(cv, S.fx, t)
        if HUD: caption(cv, self.lines, t)

    def draw_tunnel(self, cv, t, S, nxt):
        a = t - (S.t1 + 0.35); dur = nxt.start - (S.t1 + 0.35)
        canh.tunnel(cv, t)
        def kids(c):
            for who, x in (("xu", -55), ("do", 55)):
                p = dien_xuat.gesture_pose(who, "cheer" if who == "do" else "excited", t, 0.8)
                p.update(x=x, y=40, s=0.4, face=1, _t=t)
                nhan_vat.draw(c, who, p)
        canh.time_machine(cv, W / 2 + 40 * math.sin(t * 3), H / 2 + 30 * math.sin(t * 4.3), 1.25, t, kids=kids, fly=1, shake=0.6)
        if a < 0.2:
            cv.drawRect(skia.Rect(0, 0, W, H), fill((255, 255, 255), int(255 * (1 - a / 0.2))))
        k = eback((a - 0.2) / 0.4)
        if k > 0:
            cv.save(); cv.translate(W / 2, 930); cv.scale(k, k)
            text(cv, nxt.year or " ", 0, 0, 96, (255, 214, 0), outline=16, oc=(30, 10, 60))
            cv.restore()
        logo(cv, 34, 30)

    # ---------------------------------------------------------- âm thanh
    def mix_audio(self, path):
        n = int(self.total * SR) + SR
        out = np.zeros(n, np.float32)
        v = self.voice[:n]; out[:len(v)] += v
        sys.path.insert(0, os.path.join(HERE, ".."))
        try:
            import render_episode as re_
            mus = re_.music(n, self.total, [S.start for S in self.secs]) * 0.16
        except Exception as e:
            print("không có nhạc:", e); mus = np.zeros(n, np.float32)
        # nhỏ nhạc khi đang nói
        env = np.repeat(self.lvl, SR // 60)[:n]; env = np.pad(env, (0, max(0, n - len(env))))
        K = SR // 3; cs = np.cumsum(np.pad(env, (K // 2, K - K // 2)).astype(np.float64)); env = ((cs[K:] - cs[:-K]) / K)[:n]
        mus = mus * (1 - 0.55 * np.clip(env * 2, 0, 1))
        # tắt nhạc trong đường hầm? giữ, thêm tiếng vút
        out += mus
        # âm nền theo cảnh (nhỏ, nhường giọng nói)
        rng = np.random.default_rng(5)
        bank = sfx_bank()
        for S in self.secs:
            if not S.amb: continue
            a0, a1 = int(max(0, S.start) * SR), int(min(self.total, S.end) * SR)
            if a1 <= a0: continue
            L = a1 - a0; tt = np.arange(L) / SR
            fade = np.minimum(1, np.minimum(tt / 1.0, (L / SR - tt) / 1.0)).clip(0, 1)
            if S.amb == "lava":
                bed = np.convolve(rng.standard_normal(L), np.ones(400) / 400, "same") * 1.4
                ev, name = 0.0, "bloop"
            elif S.amb == "beach":
                bed = np.convolve(rng.standard_normal(L), np.ones(120) / 120, "same") * 1.5 * (0.35 + 0.65 * np.sin(np.pi * tt / 5) ** 2)
                ev, name = 0.0, None
            elif S.amb == "sea":
                bed = np.convolve(rng.standard_normal(L), np.ones(300) / 300, "same") * 1.2 * (0.6 + 0.4 * np.sin(2 * np.pi * tt / 6))
                ev, name = 0.0, "bubble"
            else:
                bed = np.convolve(rng.standard_normal(L), np.ones(40) / 40, "same") * 0.25
                ev, name = 0.0, None
            seg = bed * fade
            if name:
                ev = rng.uniform(0.3, 1.2)
                while ev < L / SR - 1:
                    s_ = bank[name]; j = int(ev * SR); e = min(L, j + len(s_))
                    seg[j:e] += rng.uniform(0.25, 0.5) * s_[: e - j] * fade[j:e]
                    ev += rng.uniform(0.5, 1.6)
            duck = 1 - 0.6 * np.clip(env[a0:a1] * 2, 0, 1)
            out[a0:a1] += 0.22 * seg * duck
        evs = []
        for i, S in enumerate(self.secs):
            evs += S.sfx
            if i + 1 < len(self.secs) and getattr(self, "warp_sfx", True): evs.append((S.t1 + 0.35, "warp", 0.7))
        for t0, name, g in evs:
            s = bank[name]; j = int(t0 * SR)
            if 0 <= j < n:
                e = min(n, j + len(s)); out[j:e] += g * s[: e - j]
        out = np.clip(out, -1, 1)
        pcm = (out * 32767).astype(np.int16).tobytes()
        subprocess.run([FF, "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), path], input=pcm, check=True)


def sfx_bank():
    rng = np.random.default_rng(7)
    def x(d): return np.arange(int(d * SR)) / SR
    t = x(0.09); pop = np.sin(2 * np.pi * np.cumsum(np.linspace(500, 1400, len(t))) / SR) * np.exp(-t * 30)
    t = x(1.0); ding = (np.sin(2 * np.pi * 1568 * t) + 0.5 * np.sin(2 * np.pi * 2349 * t)) * np.exp(-t * 4)
    t = x(0.35); thud = (np.sin(2 * np.pi * np.cumsum(90 * np.exp(-t * 10) + 45) / SR) + 0.4 * rng.standard_normal(len(t)) * np.exp(-t * 40)) * np.exp(-t * 9)
    t = x(0.6); boing = np.sin(2 * np.pi * np.cumsum(260 * (1 + 0.3 * np.sin(2 * np.pi * 16 * t)) * np.exp(-t * 0.8)) / SR) * np.exp(-t * 4)
    t = x(1.6); z = rng.standard_normal(len(t)); z = np.convolve(z, np.ones(30) / 30, "same")
    warp = z * np.sin(np.pi * t / 1.6) * 3 + 0.3 * np.sin(2 * np.pi * np.cumsum(200 + 900 * t / 1.6) / SR) * np.sin(np.pi * t / 1.6)
    t = x(1.3); n_ = rng.standard_normal(len(t))
    growl = np.convolve(n_, np.ones(60) / 60, "same") * 6 * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t))
    roar = (growl + 0.5 * np.sign(np.sin(2 * np.pi * (70 + 20 * np.sin(2 * np.pi * 3 * t)) * t))) * np.sin(np.pi * t / 1.3) ** 0.5 * np.exp(-t * 0.8) * 0.6
    t = x(0.7); n_ = rng.standard_normal(len(t))
    splash = np.convolve(n_, np.ones(6) / 6, "same") * np.exp(-t * 6) * 1.2
    t = x(0.5); squeak = np.sin(2 * np.pi * np.cumsum(2400 + 800 * np.sin(2 * np.pi * 9 * t)) / SR) * np.exp(-t * 8) * 0.4
    t = x(0.35); whoosh = np.convolve(rng.standard_normal(len(t)), np.ones(20) / 20, "same") * np.sin(np.pi * t / 0.35) * 2.5
    t = x(0.06); tick = np.sin(2 * np.pi * 2000 * t) * np.exp(-t * 80) * 0.8
    t = x(0.7); ting = (np.sin(2 * np.pi * 2637 * t) + 0.6 * np.sin(2 * np.pi * 3951 * t)) * np.exp(-t * 6) * 0.6
    t = x(0.9); br = np.convolve(rng.standard_normal(len(t)), np.ones(25) / 25, "same")
    sigh = br * np.sin(np.pi * t / 0.9) ** 1.5 * (1 - 0.5 * t / 0.9) * 2.2
    t = x(0.25); bloop = np.sin(2 * np.pi * np.cumsum(70 + 160 * np.exp(-t * 14)) / SR) * np.sin(np.pi * t / 0.25) * 0.9
    t = x(0.12); bubble = np.sin(2 * np.pi * np.cumsum(500 + 1400 * t / 0.12) / SR) * np.sin(np.pi * t / 0.12) * 0.5
    return dict(tick=tick, ting=ting, sigh=sigh, bloop=bloop, bubble=bubble, pop=pop, ding=ding, thud=thud, boing=boing, warp=warp, roar=roar, splash=splash, squeak=squeak, whoosh=whoosh)


# ====================================================================== render
def make_ep(code, spec):
    """Dàn cảnh có KIEU = "ve": dựng bằng hình vẽ tay (phim_ve.py); còn lại: nhân vật vẽ bằng code."""
    if getattr(importlib.import_module(spec), "KIEU", "") == "ve":
        import phim_ve
        return phim_ve.EpisodeVe(code, spec)
    return Episode(code, spec)


def render_range(args):
    code, spec, f0, f1, out = args
    ep = make_ep(code, spec)
    surf = skia.Surface(W, H)
    cv = surf.getCanvas()
    cmd = [FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(f0, f1):
        cv.clear(skia.Color(0, 0, 0))
        ep.frame(cv, f / FPS)
        p.stdin.write(surf.makeImageSnapshot().tobytes() if False else to_array(surf).tobytes())
        if (f - f0) % 600 == 0: print(f"  [{f0}] {f / FPS:6.1f}s", flush=True)
    p.stdin.close(); p.wait()
    return out


def main():
    code, spec = sys.argv[1], sys.argv[2]
    mode = sys.argv[3] if len(sys.argv) > 3 else "full"
    ep = make_ep(code, spec)
    for w in ep.warn: print("CẢNH BÁO", w)
    outdir = os.path.join(ROOT, code); pv = os.path.join(outdir, "_preview"); os.makedirs(pv, exist_ok=True)
    if mode == "preview":
        ts = [float(x) for x in sys.argv[4:]] or [S.t0 + 2 for S in ep.secs]
        surf = skia.Surface(W, H); cv = surf.getCanvas()
        for t in ts:
            cv.clear(skia.Color(0, 0, 0)); ep.frame(cv, t)
            Image.fromarray(to_array(surf)).convert("RGB").save(os.path.join(pv, f"f_{t:07.2f}.jpg"), quality=88)
        print("xem trước:", pv); return
    from multiprocessing import Pool
    if mode == "remotion":
        ab = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (0.0, ep.total)
        return render_remotion(ep, code, spec, outdir, *ab)
    if mode == "thu":
        a, b = float(sys.argv[4]), float(sys.argv[5])
    else:
        a, b = 0.0, ep.total
    F0, F1 = int(a * FPS), int(b * FPS)
    nproc = max(1, (os.cpu_count() or 4) - 1)
    step = math.ceil((F1 - F0) / nproc)
    tmp = os.path.join(pv, "parts"); os.makedirs(tmp, exist_ok=True)
    jobs = [(code, spec, F0 + k * step, min(F1, F0 + (k + 1) * step), os.path.join(tmp, f"p{k:02d}.mp4")) for k in range(nproc) if F0 + k * step < F1]
    with Pool(len(jobs)) as pool:
        parts = pool.map(render_range, jobs)
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    wav = os.path.join(tmp, "mix.wav"); ep.mix_audio(wav)
    name = f"{code}-dai-16x9.mp4" if mode == "full" else f"thu_{int(a)}_{int(b)}.mp4"
    out = os.path.join(outdir if mode == "full" else pv, name)
    subprocess.run([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-ss", f"{a}", "-i", wav,
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", out], check=True)
    if mode == "full":
        surf = skia.Surface(W, H); cv = surf.getCanvas(); ep.frame(cv, ep.secs[2].t0 + 3)
        Image.fromarray(to_array(surf)).convert("RGB").save(os.path.join(outdir, f"{code}-dai-anh-bia.jpg"), quality=92)
    print("XONG", out, round(ep.total, 1))


def remotion_json(ep, a=0.0, b=None):
    """Dữ liệu cho lớp chữ/huy hiệu bên Remotion (thời gian tính từ a)."""
    b = ep.total if b is None else b
    secs = []
    for i, S in enumerate(ep.secs):
        nxt = ep.secs[i + 1] if i + 1 < len(ep.secs) else None
        end = S.t1 + 0.35 if nxt else ep.total
        if end < a or S.start > b: continue
        secs.append(dict(id=S.id, title=S.title.upper() if S.id != "INTRO" else "", year=S.year or "", start=S.start - a, end=end - a))
    lines = [dict(who=l["who"], t0=l["t0"] - a, t1=l["t1"] - a, words=[[w[0] - a, w[1] - a, w[2]] for w in l["words"]])
             for l in ep.lines if l["t1"] >= a and l["t0"] <= b]
    if not getattr(ep, "caption", True): lines = []          # dàn cảnh đặt CAPTION = False: không hiện chữ thoại
    return dict(fps=FPS, total=b - a, secs=secs, lines=lines)


def render_remotion(ep, code, spec, outdir, a=0.0, b=None):
    """Python vẽ nền + nhân vật (không HUD) -> Remotion chồng chữ, huy hiệu, ghép tiếng."""
    import json, shutil
    from multiprocessing import Pool
    assert not HUD, "đặt DOXU_HUD=0 khi chạy chế độ remotion"
    RM = os.environ.get("DOXU_REMOTION", os.path.join(os.path.dirname(ROOT), "remotion-dox"))
    pub = os.path.join(RM, "public", code); os.makedirs(pub, exist_ok=True)
    tmp = os.path.join(outdir, "_preview", "parts60"); os.makedirs(tmp, exist_ok=True)
    b = ep.total if b is None else b
    F0, F1 = int(a * FPS), int(b * FPS); nproc = max(1, (os.cpu_count() or 4) - 1); step = math.ceil((F1 - F0) / nproc)
    jobs = [(code, spec, F0 + k * step, min(F1, F0 + (k + 1) * step), os.path.join(tmp, f"p{k:02d}.mp4")) for k in range(nproc) if F0 + k * step < F1]
    with Pool(len(jobs)) as pool:
        parts = pool.map(render_range, jobs)
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    subprocess.run([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(pub, "nen.mp4")], check=True)
    wav = os.path.join(tmp, "mix.wav"); ep.mix_audio(wav)
    subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{a}", "-t", f"{b - a}", "-i", wav, "-c:a", "aac", "-b:a", "192k", os.path.join(pub, "tieng.m4a")], check=True)
    json.dump(remotion_json(ep, a, b), open(os.path.join(pub, "hud.json"), "w", encoding="utf-8"), ensure_ascii=False)
    full = a == 0 and b >= ep.total - 0.01
    out = os.path.join(outdir, f"{code}-dai-16x9-60fps.mp4") if full else os.path.join(outdir, "_preview", f"thu60_{int(a)}_{int(b)}.mp4")
    props = os.path.join(pub, "props.json"); json.dump({"code": code}, open(props, "w"))
    subprocess.run(["npx", "remotion", "render", "src/index.ts", "TapDoXu", out.replace("\\", "/"), f"--props=public/{code}/props.json",
                    f"--concurrency={nproc}", "--crf=18"], cwd=RM, check=True, shell=(os.name == "nt"))
    print("XONG", out, round(ep.total, 1))


if __name__ == "__main__":
    main()
