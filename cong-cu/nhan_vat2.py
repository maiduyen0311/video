"""Nhân vật 2D kiểu bán thực (toàn thân, đổ bóng mềm) cho Đô và Xu. Vẽ hoàn toàn bằng mã.

char2(who, mouth, eyes) -> RGBA 600x1300
  who  : "do" | "xu"
  mouth: "closed" | "open" | "wide" | "o"
  eyes : "open" | "blink" | "happy" | "wow"
python nhan_vat2.py -> nhan_vat2_sheet.png
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

K = 2
W, H = 600, 1300
LINE = (58, 38, 32)
SKIN = (236, 190, 152)
HAIR = (28, 24, 26)


def S(*v): return [x * K for x in v]


def blank(): return Image.new("L", (W * K, H * K), 0)


def mk(fn):
    m = blank(); fn(ImageDraw.Draw(m)); return m


class Canvas:
    def __init__(self):
        self.im = Image.new("RGBA", (W * K, H * K), (0, 0, 0, 0))
        yy, xx = np.mgrid[0:H * K, 0:W * K].astype(np.float32)
        self.grad = 1.10 - 0.10 * (xx / (W * K)) - 0.06 * (yy / (H * K))

    def part(self, m, color, shade=0.32, rim=10, outline=3, light=(0.0, -0.3)):
        """Tô một mảng: màu nền + chuyển sắc + bóng mép trong + viền."""
        a = np.asarray(m, np.float32) / 255
        inv = Image.fromarray(((1 - a) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(rim * K))
        sh = np.asarray(inv, np.float32) / 255
        # bóng lệch theo hướng sáng: dịch lớp bóng
        dx, dy = int(light[0] * rim * K * 2), int(light[1] * rim * K * 2)
        sh = np.roll(np.roll(sh, dy, 0), dx, 1)
        col = np.array(color, np.float32)[None, None, :] * self.grad[..., None] * (1 - shade * sh[..., None])
        rgba = np.dstack([np.clip(col, 0, 255), a * 255]).astype(np.uint8)
        self.im.alpha_composite(Image.fromarray(rgba, "RGBA"))
        if outline:
            dil = m.filter(ImageFilter.MaxFilter(outline * 2 * K + 1))
            e = np.clip(np.asarray(dil, np.float32) - np.asarray(m, np.float32), 0, 255)
            rgba = np.zeros((H * K, W * K, 4), np.uint8); rgba[..., :3] = LINE; rgba[..., 3] = e.astype(np.uint8)
            self.im.alpha_composite(Image.fromarray(rgba, "RGBA"))

    def draw(self): return ImageDraw.Draw(self.im)


def face_features(c, d, cx, ey, mouth, eyes, girl=False):
    # lông mày
    by = ey - 34 if eyes == "wow" else ey - 28
    for sx in (-1, 1):
        x0 = cx + sx * 26; x1 = cx + sx * 70
        d.line(S(x0, by + 2, (x0 + x1) / 2, by - 4, x1, by + 3), fill=(40, 30, 28, 255), width=5 * K, joint="curve")
    # mắt
    for sx in (-1, 1):
        x = cx + sx * 48
        if eyes in ("blink", "happy"):
            if eyes == "happy":
                d.arc(S(x - 20, ey - 8, x + 20, ey + 18), 200, 340, fill=LINE + (255,), width=4 * K)
            else:
                d.arc(S(x - 20, ey - 14, x + 20, ey + 6), 20, 160, fill=LINE + (255,), width=4 * K)
            continue
        h = 17 if eyes == "wow" else 14
        d.ellipse(S(x - 23, ey - h, x + 23, ey + h), fill=(252, 250, 246, 255))
        r = 13 if eyes == "wow" else 12
        d.ellipse(S(x - r, ey - r, x + r, ey + r), fill=(70, 42, 28, 255))
        d.ellipse(S(x - 6, ey - 6, x + 6, ey + 6), fill=(15, 10, 10, 255))
        d.ellipse(S(x + 1, ey - 9, x + 8, ey - 2), fill=(255, 255, 255, 255))
        d.arc(S(x - 24, ey - h - 2, x + 24, ey + h + 2), 195, 345, fill=(30, 22, 22, 255), width=4 * K)  # mí trên
        if girl:
            for k in (-1, 0, 1):
                d.line(S(x + sx * 16 + k * 4, ey - h + 1, x + sx * 22 + k * 5, ey - h - 6), fill=(30, 22, 22, 255), width=2 * K)
    # mũi
    d.arc(S(cx - 9, ey + 30, cx + 9, ey + 46), 20, 160, fill=(170, 112, 90, 255), width=3 * K)
    d.line(S(cx + 4, ey + 8, cx + 7, ey + 34), fill=(205, 150, 120, 255), width=2 * K)
    # má
    blush = Image.new("RGBA", c.im.size, (0, 0, 0, 0)); bd = ImageDraw.Draw(blush)
    for sx in (-1, 1):
        bd.ellipse(S(cx + sx * 66 - 26, ey + 36, cx + sx * 66 + 26, ey + 62), fill=(240, 120, 110, 80))
    c.im.alpha_composite(blush.filter(ImageFilter.GaussianBlur(6 * K)))
    # miệng
    my = ey + 72
    LIP = (190, 95, 90, 255); IN = (110, 30, 35, 255); TEETH = (252, 250, 244, 255)
    if mouth == "closed":
        d.chord(S(cx - 30, my - 16, cx + 30, my + 16), 10, 170, fill=IN, outline=LIP, width=3 * K)
        d.chord(S(cx - 24, my - 14, cx + 24, my + 4), 0, 180, fill=TEETH)
    elif mouth == "open":
        d.chord(S(cx - 26, my - 14, cx + 26, my + 26), 0, 180, fill=IN, outline=LIP, width=3 * K)
        d.chord(S(cx - 20, my - 10, cx + 20, my + 4), 0, 180, fill=TEETH)
        d.chord(S(cx - 14, my + 10, cx + 14, my + 26), 180, 360, fill=(230, 110, 110, 255))
    elif mouth == "wide":
        d.chord(S(cx - 36, my - 18, cx + 36, my + 38), 0, 180, fill=IN, outline=LIP, width=3 * K)
        d.chord(S(cx - 30, my - 14, cx + 30, my + 6), 0, 180, fill=TEETH)
        d.chord(S(cx - 18, my + 16, cx + 18, my + 36), 180, 360, fill=(230, 110, 110, 255))
    else:
        d.ellipse(S(cx - 12, my - 6, cx + 12, my + 22), fill=IN, outline=LIP, width=3 * K)


def do(mouth="closed", eyes="open"):
    c = Canvas()
    TEE = (150, 196, 232); NAVY = (25, 32, 55); SHORTS = (30, 30, 34)
    # chân + bàn chân
    c.part(mk(lambda d: (d.rounded_rectangle(S(232, 940, 288, 1235), 24 * K, fill=255),
                         d.rounded_rectangle(S(312, 940, 368, 1235), 24 * K, fill=255))), SKIN, rim=8)
    c.part(mk(lambda d: (d.ellipse(S(214, 1212, 292, 1258), fill=255), d.ellipse(S(308, 1212, 386, 1258), fill=255))), SKIN, rim=6)
    # quần đùi đen
    c.part(mk(lambda d: d.polygon(S(212, 820, 388, 820, 398, 1010, 305, 1010, 300, 900, 295, 1010, 202, 1010), fill=255)), SHORTS, rim=14, shade=0.4)
    # tay
    for x0 in (148, 410):
        c.part(mk(lambda d, x0=x0: d.rounded_rectangle(S(x0, 560, x0 + 44, 880), 22 * K, fill=255)), SKIN, rim=8)
        c.part(mk(lambda d, x0=x0: d.ellipse(S(x0 - 4, 850, x0 + 48, 915), fill=255)), SKIN, rim=6)
    # cổ
    c.part(mk(lambda d: d.rectangle(S(274, 420, 326, 490), fill=255)), [v * 0.92 for v in SKIN], rim=10, shade=0.45, outline=2)
    # áo thun xanh tay lỡ rộng
    c.part(mk(lambda d: d.polygon(S(232, 462, 368, 462, 452, 500, 470, 640, 412, 655, 405, 860, 195, 860, 188, 655, 130, 640, 148, 500), fill=255)),
           TEE, rim=18, shade=0.35)
    d = c.draw()
    d.chord(S(258, 440, 342, 505), 0, 180, fill=NAVY + (255,), outline=LINE + (255,), width=3 * K)
    d.chord(S(268, 438, 332, 488), 0, 180, fill=tuple(int(v * 0.92) for v in SKIN) + (255,))
    d.line(S(300, 560, 300, 840), fill=(130, 176, 214, 255), width=2 * K)          # nếp áo
    d.line(S(200, 640, 190, 650), fill=LINE + (255,), width=2 * K)
    # tai
    c.part(mk(lambda d: (d.ellipse(S(172, 278, 204, 350), fill=255), d.ellipse(S(396, 278, 428, 350), fill=255))), SKIN, rim=6)
    # mặt: trán rộng, cằm thon
    c.part(mk(lambda d: (d.ellipse(S(184, 150, 416, 400), fill=255), d.ellipse(S(214, 280, 386, 448), fill=255),
                         d.ellipse(S(190, 250, 410, 420), fill=255))), SKIN, rim=16, shade=0.26, light=(-0.2, -0.4))
    # tóc đen ngắn dựng
    def hair(d):
        pts = [(200, 290), (196, 220), (206, 185), (222, 150), (240, 158), (248, 128), (272, 142), (285, 112), (305, 136),
               (322, 110), (338, 138), (360, 120), (366, 152), (388, 150), (392, 190), (404, 220), (400, 290),
               (388, 250), (380, 215), (350, 212), (330, 225), (300, 210), (270, 226), (240, 212), (218, 218), (210, 250)]
        pts = [(300 + (x - 300) * 1.17, 255 + (y - 255) * 1.12 - 6) for x, y in pts]
        d.polygon(S(*[v for p in pts for v in p]), fill=255)
    c.part(mk(hair), HAIR, rim=8, shade=-0.6, outline=2)
    d = c.draw()
    for x, y in ((250, 150), (290, 125), (330, 130), (360, 150)):                    # ánh tóc
        d.line(S(x, y + 10, x + 10, y + 50), fill=(90, 85, 95, 160), width=3 * K)
    face_features(c, d, 300, 305, mouth, eyes)
    return c.im.resize((W, H), Image.LANCZOS)


def char2(who="do", mouth="closed", eyes="open"):
    return do(mouth, eyes)


if __name__ == "__main__":
    states = [("closed", "open"), ("open", "open"), ("wide", "happy"), ("o", "wow"), ("closed", "blink")]
    sheet = Image.new("RGBA", (W * len(states) // 2, H // 2), (60, 50, 45, 255))
    for i, (m, e) in enumerate(states):
        sheet.alpha_composite(char2("do", m, e).resize((W // 2, H // 2)), (i * W // 2, 0))
    face = char2("do", "closed", "open").crop((150, 90, 450, 470)).resize((450, 570))
    sheet2 = Image.new("RGBA", (sheet.width + 450, H // 2), (60, 50, 45, 255))
    sheet2.alpha_composite(sheet); sheet2.alpha_composite(face, (sheet.width, 40))
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nhan_vat2_sheet.png")
    sheet2.save(out); print(out)
