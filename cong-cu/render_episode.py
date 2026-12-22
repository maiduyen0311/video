"""Khám Phá Vui: dựng video từ giọng đọc + timeline + dàn cảnh.

python render_episode.py tap01 dai                 -> tap01/tap01-dai-16x9.mp4
python render_episode.py tap01 short01             -> tap01/shorts/tap01-short01-9x16.mp4
python render_episode.py tap01 all                 -> tất cả
python render_episode.py tap01 dai preview         -> ảnh xem trước (tap01/_preview)
"""
import os, sys, json, math, random, subprocess, importlib, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import imageio_ffmpeg

HERE = os.path.dirname(os.path.abspath(__file__))
CH = os.path.dirname(HERE)
IMGD = os.path.join(HERE, "img")
FF = imageio_ffmpeg.get_ffmpeg_exe()
FPS, SR = 30, 44100
FONTS = "C:/Windows/Fonts/"
CREDITS = json.load(open(os.path.join(IMGD, "credits.json"), encoding="utf-8"))
YELLOW, WHITE, PINK = (255, 214, 0), (255, 255, 255), (255, 120, 200)
GREEN_D, GREEN_L = (14, 59, 46), (58, 157, 79)


# ============================================================== fonts & text
@functools.lru_cache(None)
def font(size, name="seguibl.ttf"):
    return ImageFont.truetype(FONTS + name, int(size))


def is_emoji(ch):
    cp = ord(ch)
    return cp >= 0x2300 and not (0x2190 <= cp <= 0x21FF) or cp in (0xFE0F, 0x200D)


def runs(text):
    out = []
    for ch in text:
        e = is_emoji(ch)
        if out and out[-1][0] == e:
            out[-1][1] += ch
        else:
            out.append([e, ch])
    return out


@functools.lru_cache(4096)
def rich(text, size, fill=WHITE, stroke=0, name="seguibl.ttf", maxw=None):
    """Chữ + emoji màu; tự xuống dòng nếu có maxw."""
    f, fe = font(size, name), font(size * 0.9, "seguiemj.ttf")

    def width(s):
        return sum((fe if e else f).getlength(t) for e, t in runs(s))
    lines = [text]
    if maxw:
        lines, cur = [], ""
        for w in text.split():
            t = (cur + " " + w).strip()
            if width(t) <= maxw or not cur: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
    lh = int(size * 1.22); pad = stroke + 8
    W_ = int(max(width(l) for l in lines)) + 2 * pad
    img = Image.new("RGBA", (W_, lh * len(lines) + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for i, l in enumerate(lines):
        x = pad + (W_ - 2 * pad - width(l)) / 2; y = pad + i * lh + lh / 2
        for e, t in runs(l):
            if e:
                d.text((x, y), t, font=fe, anchor="lm", embedded_color=True)
                x += fe.getlength(t)
            else:
                d.text((x, y), t, font=f, fill=fill + (255,) if len(fill) == 3 else fill, anchor="lm",
                       stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
                x += f.getlength(t)
    return img


def pc(fr, im, cx, cy, sc=1.0, alpha=1.0, rot=0):
    if sc <= 0.01 or alpha <= 0.01: return
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    if abs(sc - 1) > 0.005:
        im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if alpha < 0.99:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
    fr.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def eob(x):
    x = max(0.0, min(1.0, x)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def ease(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


# ============================================================== meme pieces
@functools.lru_cache(None)
def tag_img(text, col, size):
    t = rich(text, size, WHITE, 0)
    img = Image.new("RGBA", (t.width + 50, t.height + 26), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([5, 9, img.width - 5, img.height - 1], 22, fill=(0, 0, 0, 110))
    d.rounded_rectangle([3, 3, img.width - 7, img.height - 8], 22, fill=col + (255,), outline=WHITE + (255,), width=5)
    img.alpha_composite(t, (22, 6))
    return img


@functools.lru_cache(None)
def stamp_img(text, col, size):
    t = rich(text, size, col, 0)
    img = Image.new("RGBA", (t.width + 70, t.height + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([10, 10, img.width - 10, img.height - 10], 18, fill=(255, 255, 255, 215), outline=col + (255,), width=12)
    img.alpha_composite(t, (35, 25))
    return img.rotate(-7, expand=True, resample=Image.BICUBIC)


@functools.lru_cache(None)
def sticker(kind, R=110):
    s = 2
    img = Image.new("RGBA", (2 * R * s + 40, 2 * R * s + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    c = R * s + 20; k = R * s / 220
    d.ellipse([c - R * s + 10, c - R * s + 18, c + R * s + 10, c + R * s + 18], fill=(0, 0, 0, 90))
    d.ellipse([c - R * s, c - R * s, c + R * s, c + R * s], fill=(255, 205, 50, 255), outline=(255, 255, 255, 255), width=int(16 * k))
    def L(v): return v * k
    if kind == "shock":
        for sx in (-1, 1):
            d.ellipse([c + sx * L(70) - L(34), c - L(114), c + sx * L(70) + L(34), c - L(26)], fill=WHITE, outline=(60, 40, 20), width=int(L(6)))
            d.ellipse([c + sx * L(70) - L(16), c - L(76), c + sx * L(70) + L(16), c - L(44)], fill=(30, 20, 10))
            d.line([(c + sx * L(40), c - L(150)), (c + sx * L(110), c - L(170))], fill=(60, 40, 20), width=int(L(12)))
        d.ellipse([c - L(40), c + L(30), c + L(40), c + L(140)], fill=(110, 40, 30))
    elif kind == "sus":
        for sx in (-1, 1):
            d.chord([c + sx * L(70) - L(44), c - L(100), c + sx * L(70) + L(44), c - L(40)], 0, 180, fill=WHITE, outline=(60, 40, 20), width=int(L(6)))
            d.ellipse([c + sx * L(70) + L(6), c - L(64), c + sx * L(70) + L(36), c - L(34)], fill=(30, 20, 10))
            d.line([(c + sx * L(26), c - L(120)), (c + sx * L(112), c - L(112))], fill=(60, 40, 20), width=int(L(12)))
        d.line([(c - L(60), c + L(80)), (c + L(60), c + L(70))], fill=(110, 40, 30), width=int(L(16)))
    else:
        for sx in (-1, 1):
            d.arc([c + sx * L(70) - L(40), c - L(100), c + sx * L(70) + L(40), c - L(40)], 200, 340, fill=(60, 40, 20), width=int(L(14)))
        d.chord([c - L(100), c - L(10), c + L(100), c + L(150)], 0, 180, fill=(110, 40, 30))
        d.chord([c - L(70), c - L(10), c + L(70), c + L(40)], 0, 180, fill=WHITE)
        for sx in (-1, 1):
            d.ellipse([c + sx * L(140) - L(18), c - L(40), c + sx * L(140) + L(18), c + L(20)], fill=(120, 200, 255))
    return img.resize((img.width // s, img.height // s), Image.LANCZOS)


def googly(d, x, y, r, t, seed):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=max(2, int(r * 0.12)))
    a = t * 5.3 + seed
    px = x + r * 0.42 * math.sin(a); py = y + r * 0.18 + r * 0.25 * abs(math.sin(t * 3.7 + seed)); pr = r * 0.48
    d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(10, 10, 10, 255))
    d.ellipse([px - pr * 0.45, py - pr * 0.6, px - pr * 0.05, py - pr * 0.2], fill=(255, 255, 255, 230))


@functools.lru_cache(None)
def logo(size):
    """Logo kênh (vẽ lại từ logo.svg: chiếc lá có con mắt, nghiêng -35°)."""
    s = 4; S = 200 * s
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    pts = []
    for i in range(41):  # Q(100,14) và Q(100,186) từ (20,100) tới (180,100)
        t = i / 40; pts.append(((1 - t) ** 2 * 20 + 2 * (1 - t) * t * 100 + t * t * 180, (1 - t) ** 2 * 100 + 2 * (1 - t) * t * 14 + t * t * 100))
    for i in range(41):
        t = i / 40; pts.append(((1 - t) ** 2 * 180 + 2 * (1 - t) * t * 100 + t * t * 20, (1 - t) ** 2 * 100 + 2 * (1 - t) * t * 186 + t * t * 100))
    d.line([(20 * s, 100 * s), (-6 * s + 30, 100 * s)], fill=GREEN_D, width=9 * s)
    d.polygon([(x * s, y * s) for x, y in pts], fill=GREEN_L)
    d.line([(20 * s, 100 * s), (74 * s, 100 * s)], fill=GREEN_D, width=4 * s)
    for r, col in ((36, (246, 251, 239)), (24, (15, 76, 92)), (11, GREEN_D)):
        d.ellipse([(112 - r) * s, (100 - r) * s, (112 + r) * s, (100 + r) * s], fill=col)
    d.ellipse([(120 - 5) * s, (91 - 5) * s, (120 + 5) * s, (91 + 5) * s], fill=(246, 251, 239))
    img = img.rotate(35, resample=Image.BICUBIC)
    return img.resize((size, size), Image.LANCZOS)


@functools.lru_cache(None)
def badge(h):
    f = font(h * 0.5, "seguibl.ttf"); txt = "KHÁM PHÁ VUI"; tw = int(f.getlength(txt))
    img = Image.new("RGBA", (tw + int(h * 1.6), h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, img.width - 1, h - 1], h // 2, fill=(255, 255, 255, 240))
    lg = logo(int(h * 1.25)); img.alpha_composite(lg, (int(-h * 0.08), int(-h * 0.12)))
    d.text((h * 1.15, h / 2), txt, font=f, fill=GREEN_D, anchor="lm")
    return img


@functools.lru_cache(None)
def seg_pill(num, name, h):
    f1, f2 = font(h * 0.55), font(h * 0.48, "segoeuib.ttf")
    w1, w2 = f1.getlength(num), f2.getlength(name)
    img = Image.new("RGBA", (int(w1 + w2 + h * 1.3), h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, img.width - 1, h - 1], h // 3, fill=(10, 40, 30, 225))
    d.rounded_rectangle([0, 0, w1 + h * 0.45, h - 1], h // 3, fill=YELLOW + (255,))
    d.text((w1 / 2 + h * 0.225, h / 2), num, font=f1, fill=(20, 20, 20), anchor="mm")
    d.text((w1 + h * 0.7, h / 2), name, font=f2, fill=WHITE, anchor="lm")
    return img


@functools.lru_cache(None)
def b_avatar(r):
    """'Bé Hỏi': nhân vật 2D của giọng B (con mắt xanh dễ thương)."""
    s = 3; R = r * s
    img = Image.new("RGBA", (2 * R + 20, 2 * R + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(img); c = R + 10
    d.ellipse([c - R, c - R + 8, c + R, c + R + 8], fill=(0, 0, 0, 80))
    d.ellipse([c - R, c - R, c + R, c + R], fill=(255, 150, 200), outline=WHITE, width=int(R * 0.08))
    for sx in (-1, 1):
        d.ellipse([c + sx * R * 0.36 - R * 0.24, c - R * 0.42, c + sx * R * 0.36 + R * 0.24, c + R * 0.08], fill=WHITE, outline=(60, 30, 50), width=int(R * 0.04))
        d.ellipse([c + sx * R * 0.36 - R * 0.11, c - R * 0.22, c + sx * R * 0.36 + R * 0.11, c + R * 0.0], fill=(30, 20, 30))
    d.chord([c - R * 0.3, c + R * 0.12, c + R * 0.3, c + R * 0.55], 0, 180, fill=(140, 30, 70))
    d.ellipse([c - R * 0.75, c + R * 0.08, c - R * 0.5, c + R * 0.25], fill=(255, 110, 160))
    d.ellipse([c + R * 0.5, c + R * 0.08, c + R * 0.75, c + R * 0.25], fill=(255, 110, 160))
    img = img.resize((img.width // s, img.height // s), Image.LANCZOS)
    q = rich("?", int(r * 0.9), YELLOW, int(r * 0.08))
    out = Image.new("RGBA", (img.width + q.width // 2, img.height + q.height // 3), (0, 0, 0, 0))
    out.alpha_composite(img, (0, q.height // 3)); out.alpha_composite(q, (out.width - q.width, 0))
    return out


# ============================================================== photos
@functools.lru_cache(None)
def src(key):
    return Image.open(os.path.join(IMGD, key + ".jpg")).convert("RGB")


class Photo:
    """Ảnh + vùng hiển thị trên màn hình + phép chiếu tọa độ ảnh -> màn hình."""
    def __init__(self, key, W, H, focus=(0.5, 0.5)):
        im = src(key); self.key = key; self.focus = focus
        if W > H and im.width / im.height >= 1.3:      # 16:9 phủ kín
            self.rect = (0, 0, W, H)
        elif W > H:    # ảnh dọc/vuông trong khung 16:9: thẻ ảnh giữa + nền mờ
            fh = int(H * 0.80); fw = min(int(im.width * fh / im.height), int(W * 0.62))
            fh = int(im.height * fw / im.width) if fw == int(W * 0.62) else fh
            self.rect = ((W - fw) // 2, int(H * 0.47 - fh / 2), fw, fh)
        else:          # 9:16: thẻ ảnh lớn ở giữa + nền mờ
            sc = min(1.3 * W / im.width, 1250 / im.height)
            fw, fh = int(im.width * sc), int(im.height * sc)
            fw = min(fw, W); self.rect = (0, int(860 - fh / 2), fw, fh) if fw < W else (0, int(860 - fh / 2), W, fh)
            self.rect = ((W - fw) // 2, self.rect[1], fw, fh)
        rx, ry, rw, rh = self.rect
        Z = 1.12
        sc = max(rw * Z / im.width, rh * Z / im.height)
        bw, bh = int(im.width * sc + 1), int(im.height * sc + 1)
        big = im.resize((bw, bh), Image.LANCZOS)
        cw, chh = int(rw * Z), int(rh * Z)
        cx, cy = focus[0] * bw, focus[1] * bh
        ox = int(min(max(cx - cw / 2, 0), bw - cw)); oy = int(min(max(cy - chh / 2, 0), bh - chh))
        self.base = big.crop((ox, oy, ox + cw, oy + chh)); self.sc, self.ox, self.oy = sc, ox, oy
        self.iw = im.width
        if W < H or self.rect[2] < W:
            bg = im.resize((max(1, int(im.width * max(W / im.width, H / im.height))), max(1, int(im.height * max(W / im.width, H / im.height)))), Image.BILINEAR)
            bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
            bg = bg.resize((W // 8, H // 8)).filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR)
            self.bg = Image.blend(bg, Image.new("RGB", (W, H), (8, 20, 16)), 0.45).convert("RGBA")
        else:
            self.bg = None

    def render(self, fr, z, drift):
        """z: 1.0..1.12 độ phóng; drift: -1..1 trôi ngang. Trả về hàm chiếu P(nx,ny)->(x,y), và tỉ lệ px/ảnh."""
        rx, ry, rw, rh = self.rect
        BW, BH = self.base.size
        cw, chh = BW / z, BH / z
        dx = (BW - cw) * (0.5 + 0.5 * drift); dy = (BH - chh) * 0.5
        im = self.base.resize((rw, rh), Image.BILINEAR, box=(dx, dy, dx + cw, dy + chh))
        if self.bg is not None:
            fr.paste(self.bg, (0, 0))
            d = ImageDraw.Draw(fr); d.rounded_rectangle([rx - 6, ry - 6, rx + rw + 5, ry + rh + 5], 18, fill=(255, 255, 255, 255))
        fr.paste(im, (rx, ry))
        k = rw / cw

        def P(nx, ny):
            bx = nx * self.iw * self.sc - self.ox; by = ny * (self.iw * self.sc) * (src(self.key).height / self.iw) - self.oy
            return rx + (bx - dx) * k, ry + (by - dy) * k
        return P, k * self.sc * self.iw


VIDD = os.path.join(HERE, "vid")
VCREDITS = json.load(open(os.path.join(VIDD, "credits.json"), encoding="utf-8")) if os.path.exists(os.path.join(VIDD, "credits.json")) else {}
CARD_Y, CARD_H = 360, 1000      # thẻ video trong khung dọc


@functools.lru_cache(None)
def vid_size(key):
    """Kích thước hiển thị (đã tính SAR) của clip."""
    import re
    out = subprocess.run([FF, "-i", os.path.join(VIDD, key + ".webm")], capture_output=True, text=True, errors="ignore").stderr
    m = re.search(r"Video:.*?(\d{2,5})x(\d{2,5})(?: \[SAR (\d+):(\d+))?", out)
    w, h = int(m.group(1)), int(m.group(2))
    if m.group(3) and int(m.group(4)): w = w * int(m.group(3)) // int(m.group(4))
    return w, h


class Clip:
    """Một cảnh quay: video thật bắt đầu từ giây `t_in`, tốc độ `speed`; đọc tuần tự qua ống ffmpeg."""
    def __init__(self, key, t_in, speed, W, H, fx=0.5, zoom=1.0, fy=0.5):
        self.key, self.t_in, self.speed, self.W, self.H, self.fx, self.zoom, self.fy = key, t_in, speed, W, H, fx, zoom, fy
        self.proc, self.next_i, self.last = None, 0, None

    def _filter(self):
        W, H, fx, z = self.W, self.H, self.fx, self.zoom
        sp = (f"setpts=(PTS-STARTPTS)/{self.speed},scale=-2:'min(ih,1080)',"
              f"minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1")
        if W > H:
            # khớp chiều cao; clip hẹp hơn 16:9 đặt giữa trên nền mờ thay vì phóng to cắt mất con vật
            sw, sh = vid_size(self.key)
            fh = int(H * z) // 2 * 2; fw = int(sw * fh / sh) // 2 * 2
            if fw >= W:
                return f"[0:v]{sp},scale={fw}:{fh},crop={W}:{H}:{int((fw - W) * fx)}:{int((fh - H) * self.fy)}[v]"
            return (f"[0:v]{sp},split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                    f"boxblur=24:2,eq=brightness=-0.18[bg];[b]scale={fw}:{fh},crop={fw}:{H}:0:{(fh - H) // 2}[fg];"
                    f"[bg][fg]overlay={(W - fw) // 2}:0[v]")
        return (f"[0:v]{sp},split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                f"boxblur=24:2,eq=brightness=-0.18[bg];[b]scale={int(W * z)}:{int(CARD_H * z)}:force_original_aspect_ratio=increase,"
                f"crop={W}:{CARD_H}:(iw-{W})*{fx}:(ih-{CARD_H})/2[fg];[bg][fg]overlay=0:{CARD_Y}[v]")

    def _open(self, start_i):
        if self.proc: self.proc.kill()
        ss = self.t_in + start_i / FPS * self.speed
        self.proc = subprocess.Popen([FF, "-loglevel", "error", "-stream_loop", "-1", "-ss", f"{ss:.3f}",
                                      "-i", os.path.join(VIDD, self.key + ".webm"), "-filter_complex", self._filter(),
                                      "-map", "[v]", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                     stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=10 ** 8)
        self.next_i = start_i

    def frame(self, i):
        n = self.W * self.H * 3
        if self.proc is None or i < self.next_i or i > self.next_i + 90:
            self._open(i)
        while self.next_i <= i:
            raw = self.proc.stdout.read(n)
            if len(raw) < n: raw = self.last.tobytes() if self.last else bytes(n)
            self.last = Image.frombytes("RGB", (self.W, self.H), raw); self.next_i += 1
        return self.last

    def close(self):
        if self.proc: self.proc.kill(); self.proc = None


# ============================================================== audio
def sfx_bank():
    rng = np.random.default_rng(9)
    def x(d): return np.arange(int(d * SR)) / SR
    t = x(0.9); boom = np.tanh(3 * np.sin(2 * np.pi * np.cumsum(70 * np.exp(-t * 3) + 38) / SR)) * np.exp(-t * 3.2)
    t = x(0.09); pop = np.sin(2 * np.pi * np.cumsum(np.linspace(500, 1400, len(t))) / SR) * np.exp(-t * 30)
    t = x(1.0); ding = (np.sin(2 * np.pi * 1568 * t) + 0.5 * np.sin(2 * np.pi * 2349 * t)) * np.exp(-t * 4)
    t = x(0.3); z = rng.standard_normal(len(t)); whoosh = np.convolve(z, np.ones(20) / 20, "same") * np.sin(np.pi * t / 0.3) * 2.5
    t = x(0.35); thud = (np.sin(2 * np.pi * np.cumsum(90 * np.exp(-t * 10) + 45) / SR) + 0.4 * rng.standard_normal(len(t)) * np.exp(-t * 40)) * np.exp(-t * 9)
    t = x(0.6); boing = np.sin(2 * np.pi * np.cumsum(260 * (1 + 0.3 * np.sin(2 * np.pi * 16 * t)) * np.exp(-t * 0.8)) / SR) * np.exp(-t * 4)
    t = x(0.12); bloop = np.sin(2 * np.pi * np.cumsum(np.linspace(900, 300, len(t))) / SR) * np.exp(-t * 18)
    return dict(boom=boom, pop=pop, ding=ding, whoosh=whoosh, thud=thud, boing=boing, bloop=bloop)


def music(n, total, seg_starts):
    """Nhạc nền vui tự tạo (pluck + bass + trống nhẹ), đổi tông theo từng đoạn."""
    out = np.zeros(n, np.float32); beat = 60 / 126
    prog = [(60, 64, 67), (65, 69, 72), (67, 71, 74), (60, 64, 67), (57, 60, 64), (65, 69, 72), (67, 71, 74), (67, 71, 74)]
    shifts = [0, 2, -3, 5, -1, 3, -2, 4, 1, -4, 2, 0, 3, -2]

    def pluck(m, d=0.26):
        x = np.arange(int(d * SR)) / SR; f = 440 * 2 ** ((m - 69) / 12)
        return (np.sin(2 * np.pi * f * x) + 0.35 * np.sin(4 * np.pi * f * x)) * np.exp(-x * 13)
    xk = np.arange(int(0.18 * SR)) / SR
    kick = np.sin(2 * np.pi * np.cumsum(110 * np.exp(-xk * 25) + 45) / SR) * np.exp(-xk * 14)
    rng = np.random.default_rng(3); xh = np.arange(int(0.04 * SR)) / SR
    hat = np.diff(rng.standard_normal(len(xh) + 1)) * np.exp(-xh * 120) * 0.3
    b = 0
    while b * beat < total:
        tb = b * beat; i = int(tb * SR)
        sh = shifts[sum(1 for s in seg_starts if s <= tb) % len(shifts)]
        ch = prog[(b // 4) % len(prog)]
        for k, m in enumerate((ch[0] - 12, ch[2], ch[1] + 12, ch[2])):
            s = pluck(m + sh); j = i + int(k * beat / 4 * SR)
            if j >= n: continue
            e = min(n, j + len(s)); out[j:e] += (0.5 if k == 0 else 0.22) * s[: e - j]
        for s, g, off in ((kick, 0.55 if b % 2 == 0 else 0, 0), (hat, 1.0, 0.5)):
            j = i + int(off * beat * SR)
            if g and j < n: e = min(n, j + len(s)); out[j:e] += g * s[: e - j]
        b += 1
    return out


def load_voice(path):
    raw = subprocess.run([FF, "-loglevel", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


# ============================================================== episode logic
def build_events(lines, spec):
    """Tìm thời điểm các hiệu ứng theo từ kích hoạt (lần lượt trong lời thoại chung)."""
    events, warn = [], []
    for sid, sp in spec.items():
        words = []
        for ln in lines:
            if ln["sec"] == sid and ln.get("mode", "*") == "*":
                for a, b, w in ln["words"]:
                    words.append((a, w.lower().strip(".,!?…:;\"'()")))
        pos = 0
        for fx in sp["fx"]:
            trig = fx[0].lower()
            j = next((k for k in range(pos, len(words)) if words[k][1] == trig), None)
            if j is None:
                j = next((k for k in range(pos, len(words)) if trig in words[k][1]), None)
            if j is None:
                warn.append(f"{sid}: không thấy '{trig}'"); continue
            pos = j
            events.append({"t": words[j][0], "sec": sid, "kind": fx[1], "arg": fx[2:]})
    return sorted(events, key=lambda e: e["t"]), warn


def caption_chunks(lines, n_words):
    chunks = []
    for ln in lines:
        ws = [list(w) for w in ln["words"]]
        toks = ln["text"].split()
        if len(toks) == len(ws):
            for w_, tk in zip(ws, toks): w_[2] = tk
        i = 0
        while i < len(ws):
            g = []
            while i < len(ws) and len(g) < n_words:
                g.append(ws[i]); i += 1
                if g[-1][2][-1:] in ".?!,:…": break
            chunks.append({"w": g, "who": ln["who"]})
    for ci, c in enumerate(chunks):
        nxt = chunks[ci + 1]["w"][0][0] if ci + 1 < len(chunks) else 1e9
        c["end"] = min(nxt, c["w"][-1][1] + 0.4)
    return chunks


@functools.lru_cache(2048)
def caption_img(words, hi, who, size, maxw):
    f = font(size); sp = f.getlength(" ")
    widths = [f.getlength(w) for w in words]
    lines, cur, cw = [], [], 0
    for i, w in enumerate(widths):
        if cur and cw + sp + w > maxw: lines.append(cur); cur, cw = [], 0
        cur.append(i); cw += (sp if cw else 0) + w
    lines.append(cur)
    lh = int(size * 1.25); st = max(6, size // 8)
    img = Image.new("RGBA", (int(maxw + 80), lh * len(lines) + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    hc = YELLOW if who == "A" else PINK
    for li, idxs in enumerate(lines):
        tot = sum(widths[i] for i in idxs) + sp * (len(idxs) - 1); x = img.width / 2 - tot / 2
        for i in idxs:
            d.text((x, 12 + li * lh), words[i], font=f, fill=hc if i == hi else WHITE, stroke_width=st, stroke_fill=(0, 0, 0))
            x += widths[i] + sp
    return img


def render(code, name, preview=False):
    spec_mod = importlib.import_module(f"{code}_hinh"); SEG = spec_mod.SEG
    tlall = json.load(open(os.path.join(CH, code, "audio", "timeline.json"), encoding="utf-8"))
    long = name == "dai"
    T = tlall["dai"] if long else tlall[f"{code}-{name}"]
    lines = T["lines"]; total = T["dur"]
    # đánh dấu dòng chỉ-có-ở-short (SA) để không lấy từ kích hoạt từ đó
    common = {(ln["text"]) for ln in tlall["dai"]["lines"]}
    for ln in lines:
        ln["mode"] = "*" if (long or ln["text"] in common) else "S"
    W, H = (1920, 1080) if long else (1080, 1920)
    L = dict(cap_y=H - 150, cap_size=70, cap_w=1080, cap_n=4, tag=(W * 0.70, 215), stamp=(W / 2, H * 0.44),
             big=(W / 2, H * 0.36), stk=(W - 170, 430), bav=(140, H - 300), badge=(40, 28), pill=(40, 112),
             host_h=360, host_y=H - 8, host_x=(165, W - 165)) if long else \
        dict(cap_y=1600, cap_size=82, cap_w=980, cap_n=3, tag=(W / 2, 330), stamp=(W / 2, 830),
             big=(W / 2, 700), stk=(900, 500), bav=(150, 1330), badge=(None, 60), pill=(None, 150),
             host_h=330, host_y=1505, host_x=(170, W - 170))
    sids = [s for s in SEG if any(ln["sec"] == s for ln in lines)]
    events, warn = build_events(lines, {s: SEG[s] for s in sids})
    for w_ in warn: print("  ! " + w_)
    seg_t0 = {s: min(ln["t0"] for ln in lines if ln["sec"] == s) for s in set(ln["sec"] for ln in lines)}
    seg_t1 = {s: max(ln["t1"] for ln in lines if ln["sec"] == s) for s in seg_t0}
    order = sorted(seg_t0, key=lambda s: seg_t0[s])
    # ranh giới đoạn (đoạn bắt đầu sớm 2.2s trong bản dài để hiện thẻ tiêu đề)
    starts = {s: (max(0, seg_t0[s] - 2.2) if long and s in SEG else (0 if s == order[0] else seg_t0[s] - 0.3)) for s in order}
    if long: starts["INTRO"] = 0
    photos_cache = {}

    def photo(key, sid):
        if key not in photos_cache:
            photos_cache[key] = Photo(key, W, H, SEG.get(sid, {}).get("focus", {}).get(key, (0.5, 0.5)))
        return photos_cache[key]

    # dòng thời gian ảnh trong mỗi đoạn
    photo_at = {}
    for s in sids:
        sw = [(starts[s], SEG[s]["photos"][0])]
        for e in events:
            if e["sec"] == s and e["kind"] == "photo": sw.append((e["t"] - 0.12, e["arg"][0]))
        photo_at[s] = sorted(sw)
    clip_at = {}
    for s in sids:
        if "clip0" not in SEG[s]: continue
        cl = [(starts[s], SEG[s]["clip0"])]
        first_common = min(ln["t0"] for ln in lines if ln["sec"] == s and ln["mode"] == "*")
        if not long and "hook_clip" in SEG[s] and lines[0]["sec"] == s and lines[0]["mode"] == "S":
            cl = [(0, SEG[s]["hook_clip"]), (first_common - 0.15, SEG[s]["clip0"])]
        for e in events:
            if e["sec"] == s and e["kind"] == "clip": cl.append((e["t"] - 0.12, tuple(e["arg"])))
        if not long and "cta_clip" in SEG[s] and lines[-1]["mode"] == "S":
            cl.append((lines[-1]["t0"] - 0.2, SEG[s]["cta_clip"]))
        clip_at[s] = sorted(cl, key=lambda x: x[0])
    clip_objs = {}

    def clip_frame(s, t):
        cl = clip_at[s]; ci = max(i for i, (ts, _) in enumerate(cl) if ts <= t or i == 0)
        ts0, (key, t_in, speed) = cl[ci]
        if long and key not in VCREDITS and os.path.exists(os.path.join(IMGD, key + ".jpg")):
            # ảnh động: trong 16:9 dùng ảnh gốc phủ kín khung, zoom chậm
            im = Image.new("RGB", (W, H)); u = min(1.0, max(0.0, t - max(0, ts0)) / 8)
            photo(key, s).render(im, 1.0 + 0.1 * u if ci % 2 == 0 else 1.1 - 0.08 * u, 0)
            return im, key
        k = (s, ci)
        if k not in clip_objs:
            for o in list(clip_objs):
                if o != k: clip_objs.pop(o).close()
            sfx_, szm_ = ("clip_fx16", "clip_zoom16") if long else ("clip_fx", "clip_zoom")
            fx_ = SEG[s].get(sfx_, {}).get(key, SEG[s].get("clip_fx", {}).get(key, 0.5))
            zm_ = SEG[s].get(szm_, {}).get(key, SEG[s].get("clip_zoom", {}).get(key, 1.0))
            fy_ = SEG[s].get("clip_fy16", {}).get(key, 0.5) if long else 0.5
            clip_objs[k] = Clip(key, t_in, speed, W, H, fx_, zm_, fy_)
        return clip_objs[k].frame(int(round((t - max(0, ts0)) * FPS))), key
    chunks = caption_chunks(lines, L["cap_n"])
    b_lines = [(ln["t0"], ln["t1"]) for ln in lines if ln["who"] == "B"]
    num = {s: (f"#{i + 1}" if not SEG[s]["name"].startswith("BONUS") else "🎁") for i, s in enumerate(SEG)}
    hook_line = lines[0] if not long else None
    cta_line = lines[-1] if not long and lines[-1]["mode"] == "S" else None
    punches = [e["t"] for e in events if e["kind"] == "stamp"]

    # ------------------------------------------------ audio mix
    voice = load_voice(os.path.join(CH, code, "audio", f"{code}-{name}.mp3"))
    n = int(total * SR); voice = np.pad(voice, (0, max(0, n - len(voice))))[:n]
    bank = sfx_bank(); fx = np.zeros(n, np.float32)

    def add(nm, at, g=1.0):
        s = bank[nm]; i = int(at * SR)
        if 0 <= i < n: e = min(n, i + len(s)); fx[i:e] += g * s[: e - i]
    for e in events:
        k = e["kind"]
        if k in ("photo", "clip"): add("whoosh", e["t"] - 0.15, 0.25)
        elif k == "tag": add("pop", e["t"], 0.5)
        elif k == "stamp": add("thud", e["t"], 0.9); add("boom", e["t"], 0.35)
        elif k == "big": add("ding", e["t"], 0.3)
        elif k == "stk": add("boing", e["t"], 0.35)
    for t0, _ in b_lines: add("bloop", t0 - 0.05, 0.35)
    for s in sids:
        if long: add("whoosh", starts[s] + 0.05, 0.5); add("boom", starts[s] + 0.35, 0.6)
    if long: add("boom", 0.4, 0.8); add("ding", 0.9, 0.4)
    else: add("boom", 0.05, 0.7)
    mus = music(n, total, [starts[s] for s in sids])
    env = np.convolve(np.abs(voice), np.ones(4410) / 4410, mode="same")
    mus *= (1 - 0.55 * np.clip(env / 0.03, 0, 1)) * np.clip((total - np.arange(n) / SR) / 1.5, 0, 1)
    mix = voice * 1.0 + 0.5 * fx + 0.17 * mus
    nf = int(total * FPS) + 2; spf = SR // FPS
    lvl = np.array([np.abs(voice[i * spf:(i + 1) * spf]).mean() if i * spf < n else 0 for i in range(nf)])
    lvl = np.convolve(lvl, [0.25, 0.5, 0.25], mode='same') / max(1e-6, np.percentile(lvl[lvl > 0.005], 90) if (lvl > 0.005).any() else 1)
    who_lines = [(ln['t0'], ln['t1'], ln['who']) for ln in lines]
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    outdir = os.path.join(CH, code) if long else os.path.join(CH, code, "shorts")
    os.makedirs(outdir, exist_ok=True)
    wav = os.path.join(outdir, f"_{os.environ.get('OUT_TAG', '')}{name}_mix.raw")
    (np.clip(mix, -1, 1) * 32767).astype(np.int16).tofile(wav)

    # ------------------------------------------------ frames
    rng_cache = {}

    def current_sec(t):
        cur = order[0]
        for s in order:
            if t >= starts.get(s, seg_t0[s]): cur = s
        return cur

    import nhan_vat_tranh
    host_cache = {}
    HH = 470 if long else 500                      # chiều cao nhân vật trên khung hình
    BOTTOM = H if long else 1500
    POS = {"xu": 10 if long else 0, "do": None}

    def host_img(who, mouth, eyes):
        k = (who, mouth, eyes)
        if k not in host_cache:
            im = nhan_vat_tranh.person(who, mouth, eyes)
            im = im.resize((int(im.width * HH / im.height), HH), Image.LANCZOS)
            ramp = np.clip((HH - np.arange(HH)) / 45.0, 0, 1)[:, None]
            im.putalpha(Image.fromarray((np.asarray(im.getchannel("A"), np.float32) * ramp).astype(np.uint8)))
            sh = Image.new("RGBA", (im.width + 40, im.height + 40), (0, 0, 0, 0))
            blk = Image.new("RGBA", im.size, (0, 0, 0, 150)); blk.putalpha(im.getchannel("A").point(lambda v: v * 150 // 255))
            sh.alpha_composite(blk, (20, 20)); sh = sh.filter(ImageFilter.GaussianBlur(10))
            sh.alpha_composite(im, (14, 14))
            nm, col = ("Xu", (240, 90, 150)) if who == "xu" else ("Đô", (30, 130, 220))
            lb = tag_img(nm, col, 34)
            sh.alpha_composite(lb, (sh.width // 2 - lb.width // 2, sh.height - lb.height - 30))
            host_cache[k] = sh
        return host_cache[k]

    def draw_hosts(fr, f, t, act):
        speaker = None
        for t0, t1, w_ in who_lines:
            if t0 - 0.05 <= t <= t1 + 0.05: speaker = w_; break
        lv = float(lvl[min(f, len(lvl) - 1)])
        lol = act["stk"] is not None and t - act["stk"]["t"] < 1.6 and act["stk"]["arg"][0] == "lol"
        mo = "wide" if lv > 0.95 else ("open" if lv > 0.3 else "closed")
        dm = mo if speaker == "A" else "closed"
        xm = ("wide" if mo != "closed" and lv > 0.6 else mo) if speaker == "B" else ("wide" if lol else "closed")
        de = "blink" if t % 3.7 < 0.13 else "open"
        for who, m_, e_, tag in (("xu", xm, "open", "B"), ("do", dm, de, "A")):
            im = host_img(who, m_, e_)
            bob = 6 * abs(math.sin(t * 7.5)) * min(1, lv) if speaker == tag else 1.5 * math.sin(t * 2 + (who == "do"))
            x = (POS["xu"] - 14) if who == "xu" else W - im.width + 14 - (10 if long else 0)
            fr.alpha_composite(im, (int(x), int(BOTTOM - im.height + 30 - bob)))

    def frame_at(f):
        t = f / FPS
        fr = Image.new("RGBA", (W, H), (12, 30, 24, 255))
        sid = current_sec(t)
        d = ImageDraw.Draw(fr, "RGBA")
        if sid in clip_at:
            im, pk = clip_frame(sid, t); fr.paste(im, (0, 0))
            if W < H:
                d.rounded_rectangle([-10, CARD_Y - 6, W + 10, CARD_Y + CARD_H + 5], 0, outline=(255, 255, 255, 255), width=6)
        elif sid in SEG:
            sw = photo_at[sid]; ci = max(i for i, (ts, _) in enumerate(sw) if ts <= t or i == 0)
            pk = sw[ci][1]; ts0 = sw[ci][0]; ts1 = sw[ci + 1][0] if ci + 1 < len(sw) else seg_t1[sid] + 2
            ph = photo(pk, sid)
            u = (t - ts0) / max(0.5, ts1 - ts0)
            z = 1.0 + 0.1 * u if ci % 2 == 0 else 1.1 - 0.08 * u
            P, scale = ph.render(fr, z, math.sin(ci * 1.9 + hash(pk) % 7) * 0.6)
            if pk == SEG[sid]["photos"][0]:
                for k, (ex, ey, er) in enumerate(SEG[sid]["eyes"]):
                    x, y = P(ex, ey); googly(d, x, y, max(10, er * scale), t, k * 2.1)
        else:   # INTRO / OUTRO: chuyển nhanh ảnh chính các con vật
            heroes = spec_mod.HEROES
            idx = int(t / 0.55) % len(heroes) if sid == "INTRO" else int((t - starts.get(sid, 0)) / 1.1) % len(heroes)
            key = heroes[idx]; s_of = next(s for s in SEG if SEG[s]["photos"][0] == key)
            ph = photo(key, s_of); P, scale = ph.render(fr, 1.04, 0)
            for k, (ex, ey, er) in enumerate(SEG[s_of]["eyes"]):
                x, y = P(ex, ey); googly(d, x, y, max(10, er * scale), t, k * 2.1)
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 110)); fr.alpha_composite(sh)
        # dải tối trên/dưới cho chữ dễ đọc (16:9)
        if long: fr.alpha_composite(SHADE)
        # ---- meme overlays (hiển thị trong khoảng thời gian sau khi kích hoạt)
        act = {"tag": None, "stamp": None, "big": None, "stk": None}
        for e in events:
            if e["sec"] != sid or e["t"] > t: continue
            dur = {"tag": 3.2, "stamp": 1.9, "big": 2.4, "stk": 2.2, "photo": 0, "clip": 0}[e["kind"]]
            if t - e["t"] < dur and e["kind"] in act: act[e["kind"]] = e
        if act["big"]:
            e = act["big"]; a = t - e["t"]
            pc(fr, rich(e["arg"][0], 108 if long else 96, YELLOW, 12, maxw=W * 0.85), *L["big"], eob(a / 0.3) * (1 + 0.03 * math.sin(a * 9)),
               min(1, (2.4 - a) / 0.25))
        if act["tag"]:
            e = act["tag"]; a = t - e["t"]
            pc(fr, tag_img(e["arg"][0], e["arg"][1], 56 if long else 52), *L["tag"], eob(a / 0.3), min(1, (3.2 - a) / 0.25))
        if act["stamp"]:
            e = act["stamp"]; a = t - e["t"]
            pc(fr, stamp_img(e["arg"][0], e["arg"][1], 92 if long else 78), *L["stamp"], 2.2 - 1.2 * eob(a / 0.2), min(1, (1.9 - a) / 0.2))
        if act["stk"]:
            e = act["stk"]; a = t - e["t"]
            pc(fr, sticker(e["arg"][0], 100), *L["stk"], eob(a / 0.3) * (1 + 0.05 * math.sin(a * 12)), min(1, (2.2 - a) / 0.2),
               rot=8 * math.sin(a * 6))
        # ---- Bé Hỏi khi giọng B nói
        draw_hosts(fr, f, t, act)
        # ---- huy hiệu kênh + nhãn đoạn
        bd = badge(64 if long else 70)
        bx = L["badge"][0] if L["badge"][0] is not None else (W - bd.width) // 2
        fr.alpha_composite(bd, (int(bx), L["badge"][1]))
        if sid in SEG:
            pl = seg_pill(num[sid] if num[sid] != "🎁" else "+", SEG[sid]["name"], 64 if long else 70)
            px = L["pill"][0] if L["pill"][0] is not None else (W - pl.width) // 2
            fr.alpha_composite(pl, (int(px), L["pill"][1]))
        # ---- thẻ tiêu đề đầu mỗi đoạn (bản dài)
        if long and sid in SEG and t < seg_t0[sid] + 0.3:
            a = t - starts[sid]
            pc(fr, Image.new("RGBA", (W, H), (0, 0, 0, 120)), W / 2, H / 2, 1, min(1, a / 0.2) * min(1, (seg_t0[sid] + 0.3 - t) / 0.3))
            al = min(1, (seg_t0[sid] + 0.3 - t) / 0.3)
            nm = SEG[sid]["name"]
            pc(fr, rich(num[sid] if not nm.startswith("BONUS") else "BONUS 🎁", 200, YELLOW, 16), W / 2, H * 0.36, eob(a / 0.35), al)
            pc(fr, rich(nm.replace("BONUS: ", ""), 120, WHITE, 14), W / 2, H * 0.58, eob((a - 0.2) / 0.35), al)
        # ---- mở đầu bản dài: logo + tiêu đề
        if long and sid == "INTRO":
            if t < 3.2:
                pc(fr, Image.new("RGBA", (W, H), (10, 40, 30, 200)), W / 2, H / 2, 1, min(1, (3.2 - t) / 0.4))
                pc(fr, logo(360), W / 2, H * 0.38, eob(t / 0.5), min(1, (3.2 - t) / 0.4), rot=8 * math.sin(t * 3))
                pc(fr, rich("KHÁM PHÁ VUI", 120, WHITE, 12), W / 2, H * 0.72, eob((t - 0.3) / 0.4), min(1, (3.2 - t) / 0.4))
                pc(fr, rich("Kiến thức thật, cười thật 😂", 54, YELLOW, 7), W / 2, H * 0.84, eob((t - 0.6) / 0.4), min(1, (3.2 - t) / 0.4))
            else:
                a = t - 3.2
                pc(fr, rich(spec_mod.TITLE[0], 150, YELLOW, 16), W / 2, H * 0.34, eob(a / 0.35))
                pc(fr, rich(spec_mod.TITLE[1], 104, WHITE, 13), W / 2, H * 0.52, eob((a - 0.15) / 0.35))
        if long and sid == "OUTRO":
            end0 = seg_t1["OUTRO"] + 0.2
            if t < end0:
                pc(fr, rich(getattr(spec_mod, "OUTRO_Q", "BẠN THÍCH CON NÀO NHẤT? 👇"), 84, YELLOW, 10), W / 2, H * 0.3, eob((t - starts["OUTRO"]) / 0.4))
            else:
                a = t - end0
                pc(fr, Image.new("RGBA", (W, H), (10, 40, 30, 235)), W / 2, H / 2, 1, min(1, a / 0.3))
                pc(fr, logo(220), 380, 300, eob(a / 0.4))
                pc(fr, rich("KHÁM PHÁ VUI", 84, WHITE, 10), 380, 500, eob((a - 0.1) / 0.4))
                pc(fr, rich("@khamphavui88", 52, YELLOW, 6), 380, 590, eob((a - 0.2) / 0.4))
                pc(fr, tag_img("ĐĂNG KÝ 🔔", (230, 30, 30), 70), 380, 740, eob((a - 0.3) / 0.4) * (1 + 0.05 * math.sin(a * 6)))
                for k, (x0, y0) in enumerate(((800, 200), (1340, 200))):   # chỗ cho thẻ video đề xuất của YouTube
                    d.rounded_rectangle([x0, y0, x0 + 520, y0 + 292], 20, outline=(255, 255, 255, 120), width=4)
                    pc(fr, rich("Video tiếp theo ▶", 40, (220, 220, 220), 4), x0 + 260, y0 + 146)
        # ---- short: câu mở và câu kêu gọi
        if hook_line and hook_line["t0"] - 0.2 <= t <= hook_line["t1"] + 0.3 and hook_line["mode"] == "S":
            a = t - hook_line["t0"]
            pc(fr, rich(SEG[sid]["name"].replace("BONUS: ", ""), 112, YELLOW, 13, maxw=1000), W / 2, 700, eob(a / 0.3))
        if cta_line and t >= cta_line["t0"] - 0.2:
            a = t - cta_line["t0"] + 0.2
            pc(fr, Image.new("RGBA", (W, H), (10, 40, 30, 170)), W / 2, H / 2, 1, min(1, a / 0.3))
            pc(fr, logo(300), W / 2, 640, eob(a / 0.4), rot=8 * math.sin(t * 3))
            pc(fr, rich("FOLLOW ➕", 120, YELLOW, 13), W / 2, 900, eob((a - 0.15) / 0.4) * (1 + 0.04 * math.sin(a * 7)))
            pc(fr, rich("@khamphavui88", 70, WHITE, 8), W / 2, 1030, eob((a - 0.3) / 0.4))
        # ---- phụ đề karaoke
        for c in chunks:
            if c["w"][0][0] - 0.05 <= t <= c["end"]:
                hi = 0
                for j, w_ in enumerate(c["w"]):
                    if t >= w_[0]: hi = j
                im = caption_img(tuple(w_[2] for w_ in c["w"]), hi, c["who"], L["cap_size"], L["cap_w"])
                fr.alpha_composite(im, (int(W / 2 - im.width / 2), int(L["cap_y"] - im.height / 2)))
                break
        # ---- ghi công ảnh + thanh tiến trình
        if sid in SEG and getattr(spec_mod, "SHOW_CREDITS", True):
            cr = VCREDITS[pk] if pk in VCREDITS else CREDITS[pk]; art = cr["artist"][:48]
            ci_ = rich(f"{'Video' if pk in VCREDITS else 'Ảnh'}: {art} · {cr['license']} · Wikimedia Commons", 22, (235, 235, 235), 3, "segoeuib.ttf")
            fr.alpha_composite(ci_, (16, H - ci_.height - (6 if long else 40)))
        d.rectangle([0, H - 8, W * t / total, H], fill=YELLOW + (255,))
        # ---- rung/phóng khi đóng dấu
        punch = 0
        for bt in punches:
            if 0 <= t - bt < 0.18: punch = max(punch, 1 - (t - bt) / 0.18)
        if punch > 0:
            s = 1 + 0.06 * punch
            big = fr.resize((int(W * s), int(H * s)), Image.BILINEAR)
            ox = int((big.width - W) / 2 + random.Random(f).uniform(-4, 4) * punch)
            oy = int((big.height - H) / 2 + random.Random(f + 7).uniform(-4, 4) * punch)
            fr = big.crop((ox, oy, ox + W, oy + H))
        return fr.convert("RGB")

    SHADE = None
    if long:
        a = np.zeros((H, W), np.float32); y = np.arange(H)[:, None]
        a += np.clip((200 - y) / 200, 0, 1) ** 1.3 * 150 + np.clip((y - 760) / 320, 0, 1) ** 1.3 * 200
        SHADE = Image.new("RGBA", (W, H), (0, 0, 0, 0)); SHADE.putalpha(Image.fromarray(np.broadcast_to(a, (H, W)).astype(np.uint8)))

    if preview:
        pdir = os.path.join(CH, code, "_preview"); os.makedirs(pdir, exist_ok=True)
        ts = [1.5, 5.0] if long else [0.8]
        ts += [e["t"] + 0.5 for e in events if e["kind"] in ("stamp", "tag", "big")][: (14 if long else 7)]
        if long: ts += [starts[s] + 1.2 for s in sids[:3]] + [total - 4]
        else: ts += [total - 1.5]
        pseg = os.environ.get("PV_SEG")     # xem kỹ từng cảnh của các đoạn chỉ định, vd PV_SEG=S04,S05
        if pseg:
            ss = pseg.split(","); name = name + "_" + "_".join(ss)
            ts = sorted({round(e["t"] + 0.7, 2) for e in events if e["sec"] in ss and e["kind"] in ("clip", "photo", "stamp", "tag", "big")}
                        | {round(starts[s] + 2.5, 2) for s in ss})
        cols = 4; tw = 480 if long else 270; th = int(tw * H / W)
        sheet = Image.new("RGB", (cols * tw, ((len(ts) + cols - 1) // cols) * th))
        for k, tt in enumerate(ts):
            im = frame_at(int(tt * FPS)); sheet.paste(im.resize((tw, th)), ((k % cols) * tw, (k // cols) * th))
            if k < 3: im.save(os.path.join(pdir, f"{name}_{k}.png"))
        sheet.save(os.path.join(pdir, f"{name}_sheet.png")); print("preview", name, round(total, 1)); return

    TAG = os.environ.get("OUT_TAG", "")      # vd OUT_TAG=THU- để xuất bản thử, không đè bản đã duyệt
    out = os.path.join(outdir, f"{TAG}{code}-{name}-16x9.mp4" if long else f"{TAG}{code}-{name}-9x16.mp4")
    cmd = [FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", wav,
           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "8M", "-bufsize", "16M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
           "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-movflags", "+faststart", "-shortest", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    nf = int(total * FPS)
    for f in range(nf):
        p.stdin.write(frame_at(f).tobytes())
        if f % 1800 == 0: print(f"  {name} {f / FPS:5.0f}/{total:.0f}s", flush=True)
    p.stdin.close(); p.wait(); os.remove(wav)
    cover = frame_at(int((5.0 if long else 0.9) * FPS))
    cover.save(os.path.join(outdir, f"{TAG}{code}-{name}-anh-bia.jpg"), quality=92)
    print("XONG", out, round(total, 1), flush=True)


if __name__ == "__main__":
    code, which = sys.argv[1], sys.argv[2]
    pv = len(sys.argv) > 3 and sys.argv[3] == "preview"
    sys.path.insert(0, HERE)
    if which == "all":
        tl = json.load(open(os.path.join(CH, code, "audio", "timeline.json"), encoding="utf-8"))
        names = ["dai"] + [k.split("-", 1)[1] for k in tl if k != "dai"]
    else:
        names = which.split(",")
    for nm in names:
        d_ = os.path.join(CH, code) if nm == "dai" else os.path.join(CH, code, "shorts")
        if not pv and os.path.exists(os.path.join(d_, f"{os.environ.get('OUT_TAG', '')}{code}-{nm}-anh-bia.jpg")):
            print("bỏ qua (đã có)", nm); continue
        render(code, nm, pv)
