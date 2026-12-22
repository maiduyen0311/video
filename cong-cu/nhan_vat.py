"""Hai nhân vật dẫn chuyện 2D của kênh Khám Phá Vui (vẽ hoàn toàn bằng mã, viền đen dày, màu phẳng).
  ANH  (người dẫn A): nón đỏ đội ngược, áo thun xám
  EM   (người hỏi B): nón cói, áo hoa xanh

char(who, mouth, eyes) -> ảnh RGBA 800x1000
  who  : "anh" | "em"
  mouth: "closed" | "open" | "wide" | "o"
  eyes : "open" | "blink" | "happy" | "wow"
python nhan_vat.py   -> bảng xem thử nhan_vat_sheet.png
"""
import os, random
from PIL import Image, ImageDraw

K = 2
W, H = 800, 1000
OL = (25, 22, 30, 255)
LW = 13 * K
SKIN = (250, 214, 186, 255)
HAIR = (30, 26, 30, 255)
CHEEK = (255, 130, 130, 150)
WHITE = (255, 255, 255, 255)
MOUTH = (150, 40, 50, 255)
TONGUE = (255, 120, 120, 255)
# anh
CAP = (225, 35, 40, 255); CAP_D = (60, 60, 70, 255); TEE = (125, 138, 160, 255); TEE_D = (95, 106, 128, 255)
# em
STRAW = (228, 186, 148, 255); STRAW_D = (196, 150, 112, 255); DRESS = (32, 52, 120, 255)
FLOWERS = [(240, 60, 150, 255), (255, 255, 255, 255), (80, 210, 220, 255), (255, 170, 210, 255)]


def S(*v): return [x * K for x in v]


def ell(d, box, fill, w=LW):
    d.ellipse(S(*box), fill=fill, outline=OL, width=w)


def eyes_draw(d, kind, xs, y, style):
    for cx in xs:
        if kind == "blink":
            d.arc(S(cx - 30, y - 25, cx + 30, y + 15), 20, 160, fill=OL, width=LW)
        elif kind == "happy":
            d.arc(S(cx - 34, y - 10, cx + 34, y + 45), 200, 340, fill=OL, width=LW)
        else:
            rx, ry = (34, 42) if kind == "wow" else (28, 35)
            d.ellipse(S(cx - rx, y - ry, cx + rx, y + ry), fill=OL)
            d.ellipse(S(cx - rx * 0.55, y - ry * 0.62, cx - rx * 0.55 + rx * 0.75, y - ry * 0.62 + ry * 0.6), fill=WHITE)
            d.ellipse(S(cx + rx * 0.25, y + ry * 0.25, cx + rx * 0.25 + rx * 0.32, y + ry * 0.25 + rx * 0.32), fill=WHITE)


def mouth_draw(d, kind, cx, y, grin=False):
    if kind == "closed":
        if grin:
            d.chord(S(cx - 60, y - 15, cx + 60, y + 55), 0, 180, fill=MOUTH, outline=OL, width=LW)
            d.chord(S(cx - 48, y - 5, cx + 48, y + 30), 0, 180, fill=WHITE)
        else:
            d.arc(S(cx - 32, y - 20, cx + 32, y + 18), 30, 150, fill=OL, width=LW)
    elif kind == "open":
        d.chord(S(cx - 42, y - 10, cx + 42, y + 65), 0, 180, fill=MOUTH, outline=OL, width=LW)
        d.chord(S(cx - 24, y + 28, cx + 24, y + 64), 180, 360, fill=TONGUE)
    elif kind == "wide":
        d.chord(S(cx - 64, y - 18, cx + 64, y + 90), 0, 180, fill=MOUTH, outline=OL, width=LW)
        d.chord(S(cx - 34, y + 45, cx + 34, y + 88), 180, 360, fill=TONGUE)
        d.rectangle(S(cx - 46, y + 33, cx + 46, y + 47), fill=WHITE)
    else:
        ell(d, (cx - 24, y, cx + 24, y + 60), MOUTH)


TEE2 = (150, 198, 238, 255); NAVY = (30, 40, 70, 255)


def anh(d, mouth, eyes, variant="toc"):
    """variant: "toc" = tóc dựng, không nón | "non" = nón đỏ đội ngược"""
    if variant == "non":     # lưỡi trai chìa ra sau, bên trái
        d.polygon(S(255, 330, 110, 400, 132, 455, 275, 410), fill=NAVY, outline=OL, width=LW)
    # áo thun xanh nhạt, cổ viền đậm
    d.rounded_rectangle(S(215, 700, 585, 1100), 140 * K, fill=TEE2, outline=OL, width=LW)
    d.chord(S(335, 668, 465, 762), 0, 180, fill=NAVY, outline=OL, width=LW)
    d.chord(S(352, 672, 448, 742), 0, 180, fill=SKIN)
    # tai nhỏ
    ell(d, (188, 485, 238, 565), SKIN); ell(d, (562, 485, 612, 565), SKIN)
    # đầu tròn bầu bĩnh
    ell(d, (215, 295, 585, 725), SKIN)
    if variant == "non":
        d.chord(S(222, 300, 578, 560), 180, 360, fill=HAIR)
        pts = [(228, 395)]
        for i, x in enumerate(range(240, 575, 34)): pts.append((x, 445 if i % 2 == 0 else 405))
        pts += [(572, 395)]
        d.polygon(S(*[v for p in pts for v in p]), fill=HAIR)
        d.chord(S(205, 165, 595, 565), 180, 360, fill=CAP, outline=OL, width=LW)
        d.line(S(400, 170, 400, 365), fill=(180, 25, 30, 255), width=LW // 2)
        ell(d, (388, 156, 412, 176), CAP, LW // 2)
        d.rounded_rectangle(S(338, 292, 462, 365), 26 * K, fill=NAVY, outline=OL, width=LW)
        d.chord(S(356, 272, 444, 345), 180, 360, fill=HAIR)
        d.line(S(205, 365, 595, 365), fill=OL, width=LW)
    else:                    # tóc đen ngắn dựng
        top = [(212, 470), (205, 380), (225, 330), (215, 295), (260, 300), (265, 255), (310, 280), (330, 232),
               (370, 268), (405, 222), (430, 262), (475, 230), (488, 275), (540, 255), (535, 300), (585, 300),
               (575, 345), (598, 385), (590, 470), (560, 420), (545, 445), (520, 400)]
        fr = []
        for i, x in enumerate(range(515, 270, -35)): fr.append((x, 448 if i % 2 == 0 else 410))
        fr += [(262, 405), (245, 450), (232, 425)]
        d.polygon(S(*[v for p in top + fr for v in p]), fill=HAIR, outline=OL, width=LW)
    # chân mày mềm
    by = 452 if eyes == "wow" else 465
    d.arc(S(292, by, 352, by + 24), 200, 340, fill=OL, width=LW); d.arc(S(448, by, 508, by + 24), 200, 340, fill=OL, width=LW)
    eyes_draw(d, eyes, (330, 470), 535, "anh")
    d.ellipse(S(252, 590, 307, 622), fill=CHEEK); d.ellipse(S(493, 590, 548, 622), fill=CHEEK)
    d.arc(S(390, 570, 410, 590), 0, 180, fill=OL, width=LW // 2)                  # mũi
    mouth_draw(d, mouth, 400, 625, grin=True)


RED = (215, 35, 55, 255); RED_D = (165, 20, 40, 255); AODAI = (252, 250, 246, 255)
PRINT = [(120, 150, 215, 255), (150, 180, 230, 255), (235, 150, 165, 255)]


def em(d, mouth, eyes):
    """Em gái: băng đô đỏ, tóc mái bằng, áo dài trắng hoa nhí, cầm bông hoa vàng."""
    im = d._image
    # tóc sau (bob ngang cằm)
    d.rounded_rectangle(S(205, 340, 595, 690), 150 * K, fill=HAIR, outline=OL, width=LW)
    # tay áo rộng + thân áo dài
    ell(d, (150, 730, 300, 980), AODAI); ell(d, (500, 730, 650, 980), AODAI)
    d.rounded_rectangle(S(220, 705, 580, 1100), 130 * K, fill=AODAI, outline=OL, width=LW)
    rnd = random.Random(3)
    for _ in range(60):
        x, y = rnd.randint(165, 635), rnd.randint(750, 1000)
        if not ((240 < x < 560) or (x - 225) ** 2 / 70 ** 2 + (y - 855) ** 2 / 120 ** 2 < 1 or (x - 575) ** 2 / 70 ** 2 + (y - 855) ** 2 / 120 ** 2 < 1): continue
        c = rnd.choice(PRINT); r = rnd.randint(5, 9)
        for dx, dy in ((-r * .7, 0), (r * .7, 0), (0, -r * .7), (0, r * .7)):
            d.ellipse(S(x + dx - r * .5, y + dy - r * .5, x + dx + r * .5, y + dy + r * .5), fill=c)
    # vạt áo chéo + nút đỏ
    d.line(S(372, 740, 330, 760), fill=OL, width=LW // 2)
    d.arc(S(250, 735, 470, 1000), 270, 340, fill=OL, width=LW // 2)
    for bx, by in ((340, 760), (452, 820), (465, 880), (468, 940)):
        ell(d, (bx - 11, by - 11, bx + 11, by + 11), RED, LW // 2)
    # tay cầm bông hoa vàng
    d.line(S(520, 900, 540, 790), fill=(70, 150, 60, 255), width=8 * K)
    for ang in range(0, 360, 45):
        import math
        fx, fy = 540 + 22 * math.cos(math.radians(ang)), 778 + 22 * math.sin(math.radians(ang))
        ell(d, (fx - 14, fy - 14, fx + 14, fy + 14), (255, 210, 40, 255), LW // 3)
    ell(d, (528, 766, 552, 790), (240, 150, 20, 255), LW // 3)
    d.rounded_rectangle(S(492, 848, 572, 928), 34 * K, fill=SKIN, outline=OL, width=LW)
    for fy in (872, 896):
        d.line(S(510, fy, 560, fy), fill=OL, width=K * 4)
    # đầu tròn
    ell(d, (215, 330, 585, 730), SKIN)
    # tóc mái bằng: phần trên của đầu, cắt ngang thẳng
    hl = Image.new("RGBA", im.size, (0, 0, 0, 0)); hd = ImageDraw.Draw(hl)
    hd.ellipse(S(212, 327, 588, 733), fill=HAIR, outline=OL, width=LW)
    win = Image.new("L", im.size, 0); wd = ImageDraw.Draw(win)
    wd.ellipse(S(238, 380, 562, 760), fill=255); wd.rectangle(S(0, 0, 800, 468), fill=0)
    wd.rectangle(S(0, 650, 800, 1000), fill=255)
    from PIL import ImageChops
    hl.putalpha(ImageChops.subtract(hl.getchannel("A"), win))
    im.alpha_composite(hl)
    # cổ đứng đỏ (dưới cằm)
    d.rounded_rectangle(S(338, 712, 462, 762), 20 * K, fill=RED, outline=OL, width=LW)

    for x in range(262, 545, 28):                                    # vài sợi mái
        d.line(S(x, 430, x + 4, 466), fill=(70, 62, 70, 255), width=K * 3)
    # băng đô vải nhún đỏ
    d.arc(S(222, 318, 578, 640), 192, 348, fill=OL, width=56 * K)
    d.arc(S(226, 322, 574, 636), 194, 346, fill=RED, width=44 * K)
    import math
    for ang in range(198, 345, 12):
        cx = 400 + 174 * math.cos(math.radians(ang)); cy = 479 + 159 * math.sin(math.radians(ang))
        d.arc(S(cx - 16, cy - 16, cx + 16, cy + 16), ang + 60, ang + 180, fill=RED_D, width=K * 4)
    # khuyên tai nhỏ
    d.ellipse(S(212, 600, 226, 614), fill=(255, 200, 60, 255), outline=OL, width=K * 2)
    d.ellipse(S(574, 600, 588, 614), fill=(255, 200, 60, 255), outline=OL, width=K * 2)
    by = 455 if eyes == "wow" else 478
    eyes_draw(d, eyes, (330, 470), 535, "em")
    d.ellipse(S(250, 592, 307, 624), fill=CHEEK); d.ellipse(S(493, 592, 550, 624), fill=CHEEK)
    d.arc(S(390, 572, 410, 590), 0, 180, fill=OL, width=LW // 2)
    mouth_draw(d, mouth, 400, 628)


def char(who="anh", mouth="closed", eyes="open"):
    im = Image.new("RGBA", (W * K, H * K), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if who.startswith("anh"): anh(d, mouth, eyes, "non" if who == "anh_non" else "toc")
    else: em(d, mouth, eyes)
    return im.resize((W, H), Image.LANCZOS)


if __name__ == "__main__":
    states = [("closed", "open"), ("open", "open"), ("wide", "happy"), ("o", "wow"), ("closed", "blink")]
    sheet = Image.new("RGBA", (W * len(states) // 2, 3 * (H // 2 + 10)), (40, 60, 50, 255))
    for r, who in enumerate(("anh", "anh_non", "em")):
        for i, (m, e) in enumerate(states):
            sheet.alpha_composite(char(who, m, e).resize((W // 2, H // 2)), (i * W // 2, 5 + r * (H // 2 + 10)))
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nhan_vat_sheet.png")
    sheet.save(out); print(out)
