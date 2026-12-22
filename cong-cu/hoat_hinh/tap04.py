"""Dàn cảnh TẬP 04 (khủng long 04): Bầu trời và đại dương thời khủng long. Con nào là khủng long thật?"""
import math
import skia
from ve import *
import canh, con_vat
import ve_tap03 as v3
import ve_tap04 as v4
from canh import W, H, GY
from tap02 import track, ramp, bank
from tap03 import intro_short, outro_quiz

A4 = v4.draw4
GREEN = (30, 150, 70)


def build(ep):
    S = {s.id: s for s in ep.secs}
    for f in (intro, s01, s02, s03, s04, s05, s06, s07, s08, outro):
        sid = f.__name__.upper()
        if sid in S: f(S[sid])


def not_dino(S, t):
    S.stamp(t, "KHÔNG PHẢI KHỦNG LONG!")


def real_dino(S, t):
    S.stamp(t, "KHỦNG LONG THẬT!", GREEN)
    S.sfx.append((t + 0.2, "ding", 0.4))


# ====================================================================== INTRO
def intro(S):
    intro_short(S, "CON NÀO LÀ KHỦNG LONG THẬT?", "ĐÔ VÀ XU · TẬP 4")


# ====================================================================== S01 Pteranodon
def s01(S):
    S.year = "86 TRIỆU NĂM TRƯỚC"
    S.amb = "beach"
    S.do.gy = S.xu.gy = 905
    t_dive = S.cue("lao xuống")
    def scene(cv, t):
        canh.sky(cv, (120, 190, 240), (245, 225, 190)); canh.sun(cv, 1650, 170, 70)
        canh.cloud(cv, 300 + t * 6, 170, 1.0); canh.cloud(cv, 1100 + t * 4, 110, 0.7)
        v4.sea_far(cv, 640, t)
        v4.cliff(cv, 960, 860, t)
        for x in (90, 760): canh.fern(cv, x, 900, 1.0, t, seed=x)
    S.scene = scene
    def birds_far(cv, t):
        for k, (cx, cy, r, sp, s_) in enumerate(((600, 260, 260, 0.25, 0.35), (1500, 200, 200, -0.3, 0.3), (1150, 380, 300, 0.2, 0.45))):
            a = t * sp + k
            x = cx + r * math.cos(a); y = cy + 0.3 * r * math.sin(a * 2)
            A4(cv, "pteranodon", x, y, s_, t + k, face=-1 if -math.sin(a) * sp < 0 else 1, flap=0.7 + 0.15 * math.sin(t * 2 + k))
    S.mid.append(birds_far)
    def hero(cv, t):
        # bay vòng gần, rồi lao xuống biển bắt cá và bay lên
        if t < t_dive:
            a = (t - S.start) * 0.35
            x = 1300 + 380 * math.cos(a); y = 330 + 90 * math.sin(a * 2)
            face = -1 if math.sin(a) > 0 else 1
            A4(cv, "pteranodon", x, y, 0.95, t, face=face, flap=0.75 + 0.1 * math.sin(t * 3))
            return
        u = t - t_dive
        if u < 1.2:
            q = smooth(u / 1.2); x = lerp(1250, 1500, q); y = lerp(300, 690, q * q)
            A4(cv, "pteranodon", x, y, 0.95, t, face=1, rot=lerp(0, 45, q), flap=-0.6)
        else:
            q = smooth((u - 1.2) / 2.8); x = lerp(1500, 1250, q); y = lerp(690, 300, q)
            A4(cv, "pteranodon", x, y, 0.95, t, face=-1, rot=lerp(-35, 0, q), fish=True)
        v4.splash(cv, 1500, 700, (u - 1.15) / 0.9)
    S.front.append(hero)
    S.sfx += [(S.L(0)["t0"] - 0.3, "whoosh", 0.7), (t_dive + 1.15, "splash", 0.8)]
    S.xu.act(S.L(0)["t0"], 2.0, "lookup")
    S.do.act(S.cue("pteranodon"), 2.2, "point", target=(1300, 330))
    S.focus = (1300, 360)
    S.bars(S.cue("ô tô"), [("SẢI CÁNH PTERANODON ~7 M", 7.0, (200, 170, 140), "pteranodon"), ("Ô TÔ ~4,5 M", 4.5, (60, 160, 230), "o_to")],
           "DÀI CỠ NÀO?", dur=4.4)
    not_dino(S, S.cue("không phải", after=S.L(3)["t0"] - 0.4))
    S.card(S.cue("đầu tiên biết bay"), "BAY TRƯỚC CẢ CHIM VÀ DƠI", dur=3.6)
    S.card(S.cue("ngón tay rất dài"), "CÁNH = TẤM DA CĂNG TỪ NGÓN TAY", dur=3.8)
    S.do.act(t_dive, 2.2, "point", target=(1500, 650))
    S.xu.act(t_dive + 1.2, 1.6, "excited")
    S.big(S.cue("cánh không răng"), "TÊN = \u201CCÁNH KHÔNG RĂNG\u201D")


# ====================================================================== S02 Quetzalcoatlus
def s02(S):
    S.year = "68 TRIỆU NĂM TRƯỚC"
    S.amb = "forest"
    t_up = S.cue("cất cánh") - 0.2
    qx, qmov = track([(S.start, 2400), (S.t0 + 0.2, 2300), (S.t0 + 5.0, 1380), (t_up, 1380)])
    t_peck = S.cue("mổ")
    def scene(cv, t):
        canh.sky(cv, (130, 195, 240), (245, 235, 200)); canh.sun(cv, 300, 150, 60)
        canh.cloud(cv, 900 + t * 5, 150, 1.1)
        canh.hills(cv, 640, 80, (150, 170, 120), 2, 0, 0.2)
        for x, s_ in ((1650, 0.9), (1850, 1.1), (520, 0.8)): canh.conifer(cv, x, 770, s_, t, (60, 110, 70))
        canh.ground(cv, 790, (170, 170, 100), (140, 140, 80))
        for k in range(9): canh.fern(cv, 80 + k * 230, 880 + (k * 53) % 120, 0.7, t, seed=k)
    S.scene = scene
    def q(cv, t):
        if t < t_up + 0.25:
            pk = 0.0
            if t > t_peck:
                ph = (t - t_peck) % 1.6; pk = math.sin(min(1, ph / 0.8) * math.pi) if t < t_up - 0.5 else 0
            cr = ramp(t, t_up - 0.5, 0.4) * 0.6
            x = qx(t)
            A4(cv, "quetzal", x, GY, 1.0, t, face=-1, walk=x / 160, stride=1.0 if qmov(t) else 0.0, peck=pk, crouch=cr)
        else:
            u = t - t_up - 0.25; k = smooth(u / 4.0)
            x = lerp(1380, -400, k); y = lerp(560, -80, k) - 80 * math.sin(k * math.pi)
            A4(cv, "quetzal_fly", x, y, 1.25 + 0.4 * k, t, face=-1, rot=-12 * (1 - k))
    S.mid.append(q)
    S.sfx += [(S.t0 + 1.0, "thud", 0.25), (S.t0 + 2.2, "thud", 0.25), (t_up + 0.2, "whoosh", 0.9)]
    S.xu.act(S.L(0)["t0"], S.L(1)["t0"] - S.L(0)["t0"] + 1, "scared")
    S.do.act(S.cue("quetzalcoatlus"), 2.2, "point", target=(1300, 300))
    S.focus = (1300, 380)
    S.stamp(S.cue("thằn lằn bay"), "THẰN LẰN BAY", (230, 40, 40))
    S.vs(S.cue("cỡ một con hươu"), ["quetzal", "huou"], "CAO NGANG HƯƠU CAO CỔ", sizes=[1.0, 1.0], dur=4.0)
    S.bars(S.cue("máy bay nhỏ"), [("QUETZALCOATLUS ~10 M", 10.0, (220, 200, 170), "quetzal_fly"), ("MÁY BAY NHỎ ~11 M", 11.0, (200, 60, 60), "may_bay"),
                                   ("XU ~1 M", 1.0, (240, 90, 150), "xu")], "SẢI CÁNH", dur=4.6)
    S.card(S.cue("bốn chân"), "CHỐNG 4 CHÂN, BẬT LÊN TRỜI", dur=3.6)
    S.card(S.cue("con cò", after=S.L(6)["t0"]), "ĐI BỘ MỔ MỒI NHƯ CON CÒ", dur=3.4)
    S.xu.act(t_up + 0.3, 2.0, "lookup"); S.do.act(t_up + 0.3, 2.0, "cheer")


# ====================================================================== S03 Archaeopteryx
def s03(S):
    S.year = "150 TRIỆU NĂM TRƯỚC"
    S.amb = "beach"
    t_fly = S.cue("bay được", after=S.L(5)["t0"]) + 0.3
    p1, p2 = (1215, 448), (1685, 330)
    def scene(cv, t):
        canh.sky(cv, (140, 200, 240), (250, 226, 180)); canh.sun(cv, 1700, 160, 60)
        v4.sea_far(cv, 660, t, (60, 160, 190))
        canh.ground(cv, 790, (214, 190, 130), (180, 156, 100))
        for x, s_ in ((200, 0.9), (700, 0.7)): canh.fern(cv, x, 880, s_, t, seed=x)
        v4.branchy_tree(cv, 1465, 868, 1.0, t)
    S.scene = scene
    def bird(cv, t):
        u = t - t_fly
        if u < 0:
            hop = 0.0; fl = 0.0
            x, y = p1
        elif u < 1.4:
            q = smooth(u / 1.4); x = lerp(p1[0], p2[0], q); y = lerp(p1[1], p2[1], q) - 120 * math.sin(q * math.pi); fl = 1.0; hop = 0
        else:
            x, y = p2; fl = 0.0; hop = 0
        face = 1 if 0 <= u < 1.4 else (-1 if u < 0 else -1)
        A4(cv, "archaeopteryx", x, y, 1.0, t, face=face, flap=fl if fl else (0.3 if (t % 4.0) < 0.4 else 0.0))
    S.mid.append(bird)
    S.sfx.append((t_fly, "whoosh", 0.5))
    S.xu.act(S.L(0)["t0"], 2.0, "point", target=p1)
    S.focus = (1250, 440)
    real_dino(S, S.cue("đúng là khủng long"))
    S.do.act(S.cue("archaeopteryx"), 2.2, "point", target=p1)
    S.cam(S.cue("archaeopteryx"), 1.15, 950, 520)
    S.card(S.cue("con quạ"), "TO CỠ CON QUẠ (~50 CM)", dur=3.2)
    S.card(S.cue("lông vũ", after=S.L(4)["t0"]), "LÔNG VŨ + RĂNG + MÓNG VUỐT + ĐUÔI XƯƠNG", dur=5.0)
    S.cam(S.L(5)["t0"], 1.0, W / 2, H / 2)
    S.big(S.cue("tiến hóa"), "CHIM TIẾN HÓA TỪ KHỦNG LONG!")
    S.vs(S.cue("con gà"), ["archaeopteryx", "con_ga"], "GÀ CŨNG LÀ KHỦNG LONG!", sep="→", dur=3.6, col=GREEN)
    S.do.act(S.L(-1)["t1"], 1.3, "laugh")


# ====================================================================== S04 Spinosaurus
def s04(S):
    S.year = "95 TRIỆU NĂM TRƯỚC"
    S.amb = "forest"
    S.do.gy = S.xu.gy = 835
    S.do.home, S.xu.home = 520, 300
    t_snap = S.cue("ăn cá")
    sx, smov = track([(S.start, 2300), (S.t0 - 0.5, 2000), (S.t0 + 3, 1350), (S.L(4)["t0"], 1250), (S.L(-1)["t1"] + 2, 1150)])
    WL = 720
    def scene(cv, t):
        canh.sky(cv, (130, 190, 230), (240, 236, 200)); canh.sun(cv, 1650, 150, 60)
        canh.hills(cv, 600, 70, (130, 160, 110), 3, 0, 0.2)
        for x, s_ in ((900, 0.7), (1300, 0.8), (1750, 0.75)): canh.conifer(cv, x, 690, s_, t, (60, 110, 70))
        canh.ground(cv, 690, (150, 150, 100), (120, 120, 80))
    S.scene = scene
    def river(cv, t):
        op = 0.0
        if t_snap <= t < t_snap + 1.6: op = math.sin((t - t_snap) / 1.6 * math.pi)
        A4(cv, "spinosaurus", sx(t), WL + 175, 0.72, t, face=-1, open_=op)
        canh.water(cv, WL, t, (70, 140, 170), 215, x0=560)
        if t_snap - 0.4 <= t < t_snap + 0.8:   # cá nhảy
            q = (t - t_snap + 0.4) / 1.2
            con_vat.ca_nho(cv, sx(t) - 470 + 80 * q, WL - 160 * math.sin(q * math.pi), 1.6, t, (200, 220, 240))
        v4.splash(cv, sx(t) - 420, WL, (t - t_snap - 0.6) / 0.9)
        bank(cv, 700, 830)
    S.mid.append(river)
    S.sfx += [(t_snap + 0.6, "splash", 0.6)]
    S.xu.act(S.L(0)["t0"], 2.0, "point", target=(1350, 600))
    S.do.act(S.cue("spinosaurus"), 2.2, "point", target=(1300, 560))
    S.focus = (1300, 600)
    real_dino(S, S.cue("khủng long thật"))
    S.bars(S.cue("bạo chúa"), [("SPINOSAURUS ~14 M", 14.0, (200, 110, 70), "spinosaurus"), ("KHỦNG LONG BẠO CHÚA ~12 M", 12.0, (110, 150, 90), "trex")],
           "DÀI CỠ NÀO?", dur=4.6)
    S.card(S.cue("cá sấu"), "MÕM DÀI, HẸP NHƯ CÁ SẤU", dur=3.2)
    S.card(S.cue("mái chèo"), "ĐUÔI DẸT NHƯ MÁI CHÈO", dur=3.2)
    S.card(S.cue("tranh luận"), "BƠI GIỎI HAY LỘI NƯỚC? VẪN CÒN BÀN CÃI", dur=4.0, col=(200, 120, 30))
    S.card(S.cue("chiến tranh"), "XƯƠNG GỐC BỊ CHÁY NĂM 1944", dur=3.6, col=(200, 40, 40))
    S.do.act(S.L(5)["t1"], 1.3, "laugh")


# ====================================================================== S05 Thằn lằn cá
def s05(S):
    S.year = "160 TRIỆU NĂM TRƯỚC"
    S.amb = "sea"
    for a in (S.do, S.xu): a.helmet = True
    t_baby = S.L(5)["t0"] - 0.6
    mx, _ = track([(S.start, 2400), (S.t0, 2300), (S.t0 + 3.0, 1200), (S.L(5)["t0"], 1150), (S.L(-1)["t1"], 1000), (S.L(-1)["t1"] + 4, -400)])
    S.scene = lambda cv, t: v3.seafloor(cv, t, 0.25)
    def swim(cv, t):
        x = mx(t); y = 430 + 40 * math.sin(t * 1.2)
        A4(cv, "ophthalmo", x, y, 1.15, t, face=-1)
        if t > t_baby:
            bx = lerp(2200, x + 360, smooth((t - t_baby) / 2.5)); by = y + 150 + 20 * math.sin(t * 2.4)
            A4(cv, "ophthalmo", bx, by, 0.42, t * 1.6, face=-1, speed=1.6)
        for k in range(5):
            con_vat.ca_nho(cv, (300 + k * 380 - t * 40) % (W + 200) - 100, 220 + (k * 97) % 200, 1.2, t + k, (240, 200, 90))
    S.mid.append(swim)
    S.front.append(lambda cv, t: canh.particles(cv, t, "bubble", 35, seed=11))
    S.xu.act(S.L(0)["t0"], 2.0, "excited")
    S.stamp(S.cue("không phải cá heo"), "KHÔNG PHẢI CÁ HEO!")
    S.do.act(S.cue("ophthalmosaurus"), 2.2, "point", target=(1150, 430))
    S.focus = (1150, 450)
    S.card(S.cue("trước cá heo"), "CÓ TRƯỚC CÁ HEO HƠN 100 TRIỆU NĂM", dur=3.8)
    S.cam(S.cue("mắt của nó"), 1.2, 900, 500)
    S.vs(S.cue("cái đĩa"), ["ophthalmo", "dia"], "MẮT ~20 CM: GẦN BẰNG CÁI ĐĨA", dur=4.0)
    S.cam(S.L(5)["t0"], 1.0, W / 2, H / 2)
    S.xu.act(S.L(5)["t0"], 2.0, "point", target=(1500, 600))
    S.card(S.cue("đẻ ra con"), "ĐẺ CON, KHÔNG ĐẺ TRỨNG", dur=3.6)
    S.do.act(S.L(-1)["t1"], 1.3, "laugh")


# ====================================================================== S06 Elasmosaurus
def s06(S):
    S.year = "80 TRIỆU NĂM TRƯỚC"
    S.amb = "sea"
    for a in (S.do, S.xu): a.helmet = True
    ex, _ = track([(S.start, 2900), (S.t0 - 0.5, 2700), (S.L(2)["t0"], 1850), (S.L(-1)["t1"], 1650), (S.L(-1)["t1"] + 4, 1500)])
    t_head = S.L(5)["t0"]
    S.scene = lambda cv, t: v3.seafloor(cv, t, 0.4)
    def swim(cv, t):
        A4(cv, "elasmo", ex(t), 470 + 30 * math.sin(t * 0.9), 1.0, t, face=-1)
    S.mid.append(swim)
    S.front.append(lambda cv, t: canh.particles(cv, t, "bubble", 30, seed=12))
    S.xu.act(S.L(0)["t0"], 2.0, "scared")
    S.do.act(S.cue("cái cổ"), 2.0, "point", target=(1150, 420))
    S.focus = (1150, 450)
    S.measure(S.cue("bảy mét"), 1850 - 720, 1850 - 100, 640, "CỔ ~7 MÉT", 3.6)
    S.bars(S.cue("bảy mươi đốt"), [("ELASMOSAURUS: 72 ĐỐT", 72, (90, 140, 130), "elasmo"), ("XU: 7 ĐỐT", 7, (240, 90, 150), "xu"),
                                   ("HƯƠU CAO CỔ: 7 ĐỐT", 7, (240, 190, 90), "huou")], "ĐỐT XƯƠNG CỔ", dur=5.0)
    S.card(S.cue("gắn nhầm"), "GẮN ĐẦU VÀO... ĐUÔI!", dur=3.4, col=(200, 120, 30))
    def oops(cv, t):     # minh họa lắp nhầm: bộ xương với cái đầu ở đuôi
        a = t - S.cue("gắn nhầm")
        if not (0 <= a < 3.4): return
        k = eback(a / 0.4) * (1 - smooth((a - 3.1) / 0.3))
        cv.save(); cv.translate(560, 300); cv.scale(k, k)
        cv.drawPath(rrect(-330, -110, 330, 110, 26), fill((255, 253, 240), 235)); cv.drawPath(rrect(-330, -110, 330, 110, 26), stroke((200, 120, 30), 7))
        for j in range(22): cv.drawPath(oval(-260 + j * 12, -10 - 30 * math.sin(j / 21 * 2.4), 6, 5), fill((120, 110, 90)))
        cv.drawPath(oval(80, 0, 60, 30), stroke((120, 110, 90), 6))
        for j in range(5): cv.drawPath(oval(150 + j * 16, 6, 6, 5), fill((120, 110, 90)))
        cv.drawPath(P([(230, 6), (270, -12), (300, 0), (270, 18)], tension=0.3), fill((120, 110, 90)))
        text(cv, "?", -270, -40, 70, (230, 60, 50)); text(cv, "ĐẦU Ở ĐÂY", 250, 80, 30, (200, 60, 40))
        cv.restore()
    S.over.append(oops)
    not_dino(S, S.cue("không phải", after=S.L(-1)["t0"] - 0.4))


# ====================================================================== S07 Archelon + cúc đá
def s07(S):
    S.year = "75 TRIỆU NĂM TRƯỚC"
    S.amb = "sea"
    for a in (S.do, S.xu): a.helmet = True
    tx, _ = track([(S.start, 2400), (S.t0, 2300), (S.t0 + 5, 1250), (S.L(-1)["t1"], 1050), (S.L(-1)["t1"] + 5, -500)])
    S.scene = lambda cv, t: v3.seafloor(cv, t, 0.3)
    def swim(cv, t):
        for k, (x0, y0, s_) in enumerate(((900, 260, 0.8), (1500, 330, 1.0), (1750, 600, 0.7), (1150, 680, 0.6))):
            x = x0 + 30 * math.sin(t * 0.5 + k); y = y0 + 25 * math.sin(t * 0.8 + k * 2)
            A4(cv, "cuc_da", x, y, s_, t, face=-1, rot=8 * math.sin(t + k), ph=k)
        A4(cv, "archelon", tx(t), 470 + 30 * math.sin(t * 0.7), 1.25, t, face=-1)
    S.mid.append(swim)
    S.front.append(lambda cv, t: canh.particles(cv, t, "bubble", 30, seed=13))
    S.xu.act(S.L(0)["t0"], 2.0, "excited")
    S.do.act(S.cue("archelon"), 2.2, "point", target=(1250, 470))
    S.focus = (1250, 470)
    S.vs(S.cue("chiếc ô tô"), ["archelon", "o_to"], "DÀI ~4,5 M: CỠ CHIẾC Ô TÔ", dur=4.0)
    S.xu.act(S.L(2)["t0"], 2.0, "point", target=(1500, 330))
    S.card(S.cue("bạch tuộc"), "CÚC ĐÁ: HỌ HÀNG MỰC, BẠCH TUỘC", dur=3.8)
    S.vs(S.cue("gần hai mét"), ["cuc_da", "xu"], "VỎ CÚC ĐÁ GẦN 2 MÉT!", sep=">", dur=3.8)
    S.stamp(S.cue("biến mất cùng"), "CÚC ĐÁ: TUYỆT CHỦNG")
    S.card(S.cue("vẫn còn bơi"), "RÙA BIỂN: VẪN CÒN TỚI NAY", dur=3.6, col=GREEN)


# ====================================================================== S08 Mosasaurus
def s08(S):
    S.year = "70 TRIỆU NĂM TRƯỚC"
    S.amb = "sea"
    for a in (S.do, S.xu): a.helmet = True
    t_teeth = S.cue("vòm miệng")
    mx, _ = track([(S.start, 2900), (S.L(1)["t0"], 2700), (S.L(2)["t0"] + 2.5, 1500), (S.L(7)["t0"], 1250), (S.L(-1)["t1"] + 3, -900)])
    S.scene = lambda cv, t: v3.seafloor(cv, t, 0.75)
    def swim(cv, t):
        op = 0.25 * max(0, math.sin(t * 0.9))
        if t_teeth - 0.3 <= t < S.L(6)["t1"] + 0.5: op = 0.9
        A4(cv, "mosasaurus", mx(t), 420 + 30 * math.sin(t * 0.6), 1.05, t, face=-1, open_=op)
    S.mid.append(swim)
    S.front.append(lambda cv, t: v4.big_rock(cv, 450, 990, 0.95))
    S.front.append(lambda cv, t: canh.particles(cv, t, "bubble", 25, seed=14))
    hide_end = S.L(7)["t0"]
    S.xu.act(S.L(0)["t0"], hide_end - S.L(0)["t0"], "hide")
    S.do.act(S.L(0)["t0"], S.L(2)["t0"] - S.L(0)["t0"], "whisper")
    S.do.act(S.cue("mosasaurus"), 2.2, "point", target=(1300, 420))
    S.focus = (1300, 440)
    S.bars(S.cue("xe buýt"), [("MOSASAURUS ~12–15 M", 13.5, (70, 96, 110), "mosasaurus"), ("XE BUÝT ~12 M", 12.0, (250, 200, 40), "bus")],
           "DÀI CỠ NÀO?", dur=4.6)
    not_dino(S, S.cue("cũng không phải"))
    S.card(S.cue("thằn lằn và rắn"), "HỌ HÀNG: THẰN LẰN VÀ RẮN", dur=3.4)
    S.cam(t_teeth - 0.4, 1.3, 760, 470)
    S.card(t_teeth + 0.2, "THÊM 1 HÀNG RĂNG TRÊN VÒM MIỆNG", dur=4.0, col=(200, 40, 40))
    S.cam(S.L(7)["t0"], 1.0, W / 2, H / 2)
    S.card(S.cue("hà lan"), "TÌM THẤY Ở HÀ LAN (~NĂM 1764)", dur=3.6)
    S.vs(S.cue("con chim với"), ["archaeopteryx", "spinosaurus"], "KHỦNG LONG THẬT TRONG TẬP NÀY", sep="+", dur=4.4, col=GREEN)
    S.do.act(S.L(-1)["t0"], 2.0, "cheer"); S.xu.act(S.L(-1)["t0"], 2.0, "excited")
    S.sfx.append((S.L(1)["t1"], "roar", 0.25))


# ====================================================================== OUTRO
def outro(S):
    outro_quiz(S, "TRONG BA CON NÀY, CON NÀO LÀ KHỦNG LONG THẬT?",
               [("PTERANODON", "pteranodon"), ("ARCHAEOPTERYX", "archaeopteryx"), ("MOSASAURUS", "mosasaurus")])
