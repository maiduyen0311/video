"""Dàn cảnh TẬP 03 (khủng long 03): Trước khủng long là ai?"""
import math
import skia
from ve import *
import canh, con_vat
import ve_tap03 as v3
from canh import W, H, GY
from tap02 import track, ramp, bank, intro as intro2, outro as outro2

A3 = v3.draw3


def build(ep):
    S = {s.id: s for s in ep.secs}
    for f in (intro, s01, s02, s03, s04, s05, s06, s07, s08, s09, outro):
        sid = f.__name__.upper()
        if sid in S: f(S[sid])


# ====================================================================== INTRO (ngắn ~8 giây)
def intro_short(S, title1, title2):
    S.year = "HÔM NAY"
    t_go = S.cue("xuất phát", d=-0.1)
    def scene(cv, t):
        canh.scene_intro(cv, t, 0)
        canh.time_machine(cv, 1320, 760, 1.45, t, fly=ramp(t, t_go, 0.3), shake=ramp(t, S.L(-1)["t0"], 0.4) * 0.8)
    S.scene = scene
    S.do.home, S.xu.home = 760, 470
    S.do.act(S.L(0)["t0"], 1.6, "wave"); S.xu.act(S.L(0)["t0"], 1.6, "wave")
    S.xu.act(S.L(1)["t0"], S.L(1)["t1"] - S.L(1)["t0"], "excited")
    for w in ("ba,", "hai,", "một..."):
        S.sfx.append((S.cue(w), "tick", 0.7))
    S.sfx.append((t_go, "whoosh", 0.9)); S.sfx.append((t_go + 0.15, "boing", 0.5))
    S.do.act(S.L(-1)["t0"], 3.0, "cheer"); S.xu.act(S.L(-1)["t0"], 3.0, "excited")
    S.focus = (1320, 640)
    S.cam(S.L(-1)["t0"], 1.1, 1000, 560)
    def title(cv, t):
        if t > S.L(0)["t1"] + 0.3: return
        k = eback(t / 0.5) * (1 - smooth((t - S.L(0)["t1"] + 0.2) / 0.5))
        cv.save(); cv.translate(W / 2, 330); cv.scale(k, k)
        cv.drawPath(rrect(-780, -150, 780, 150, 50), fill((20, 140, 70), 235))
        cv.drawPath(rrect(-780, -150, 780, 150, 50), stroke((255, 255, 255), 10))
        text(cv, title1, 0, -10, 112 if len(title1) < 26 else 92, (255, 214, 0), outline=14, oc=(10, 60, 30))
        text(cv, title2, 0, 90, 60, (255, 255, 255), outline=8, oc=(10, 60, 30))
        cv.restore()
    S.over.append(title)
    # đếm ngược to giữa màn hình
    def countdown(cv, t):
        for w, txt in (("ba,", "3"), ("hai,", "2"), ("một...", "1")):
            tw = S.cue(w); a = t - tw
            if 0 <= a < 0.55:
                k = eback(a / 0.25); al = int(255 * (1 - smooth((a - 0.35) / 0.2)))
                cv.save(); cv.translate(W / 2, 420); cv.scale(k * 1.6, k * 1.6)
                text(cv, txt, 0, 60, 200, (255, 214, 0), outline=20, oc=(30, 10, 60), a=al)
                cv.restore()
    S.over.append(countdown)


def intro(S):
    intro_short(S, "TRƯỚC KHỦNG LONG LÀ AI?", "ĐÔ VÀ XU · TẬP 3")


# ====================================================================== S01 Trái Đất mới ra đời
def s01(S):
    S.year = "4,5 TỶ NĂM TRƯỚC"
    t_far = S.cue("xa dần")
    def scene(cv, t):
        cv.drawRect(skia.Rect(0, 0, W, H), lingrad((0, 0), (0, 700), (40, 14, 30), (190, 70, 40)))
        r = 250 - 60 * ramp(t, t_far, 4.0)
        cv.drawPath(oval(1420, 280, r * 1.5, r * 1.5), radgrad((1420, 280), r * 1.5, (255, 240, 220), (255, 240, 220), 60, 0))
        cv.drawPath(oval(1420, 280, r, r), fill((226, 220, 210)))
        for cx_, cy_, cr in ((-0.3, -0.2, 0.22), (0.25, 0.1, 0.16), (-0.05, 0.35, 0.12), (0.35, -0.35, 0.1)):
            cv.drawPath(oval(1420 + cx_ * r, 280 + cy_ * r, cr * r, cr * r), fill((190, 182, 172)))
        cv.drawPath(oval(1420, 280, r, r), stroke(OUT, 5))
        canh.hills(cv, 640, 90, (70, 30, 30), 2, 0, 0.2)
        v3.volcano(cv, 300, 700, 0.7, t)
        v3.volcano(cv, 1050, 720, 1.0, t + 1)
        v3.volcano(cv, 1720, 740, 0.8, t + 2)
        canh.ground(cv, 790, (70, 40, 36), (40, 22, 22))
        g = 0.6 + 0.4 * math.sin(t * 3)
        for k in range(8):   # khe dung nham phát sáng
            x = 80 + k * 240; y = 860 + (k * 47) % 140
            pth = P([(x, y), (x + 50, y - 10 + (k % 3) * 8), (x + 110, y + 6), (x + 170, y - 4)], closed=False)
            cv.drawPath(pth, stroke((255, 120, 40), 14, int(120 * g))); cv.drawPath(pth, stroke((255, 220, 120), 5))
    S.scene = scene
    S.front.append(lambda cv, t: canh.particles(cv, t, "ember", 70, seed=2))
    S.card(S.cue("bốn tỷ rưỡi"), "TRÁI ĐẤT ~4,5 TỶ NĂM TUỔI")
    S.stamp(S.cue("không có con nào"), "CHƯA CÓ SỰ SỐNG")
    S.xu.act(S.cue("mặt trăng"), 2.0, "point", target=(1420, 280))
    S.do.act(S.cue("gần trái đất"), 2.2, "point", target=(1420, 300))
    S.focus = (1420, 300)
    S.amb = "lava"
    S.vs(S.cue("bốn xăng"), ["ngon_tay"], "XA THÊM ~4 CM MỖI NĂM", dur=4.0)
    S.vs(S.cue("ốc sên"), ["oc_sen"], "ỐC SÊN CÒN NHANH HƠN!", dur=3.0, col=(230, 120, 40))
    S.xu.act(S.cue("xúc xích"), 1.8, "excited")
    S.do.act(S.cue("như nước"), 1.6, "hips")
    S.xu.act(S.L(0)["t1"], 3.0, "cold", soft=True)


# ====================================================================== S02 sự sống đầu tiên
def s02(S):
    S.year = "3,5 TỶ NĂM TRƯỚC"
    t_ox = S.cue("nhả ra")
    S.do.gy = S.xu.gy = 835
    S.do.home, S.xu.home = 520, 300
    def scene(cv, t):
        u = ramp(t, t_ox, 4.0)
        cv.drawRect(skia.Rect(0, 0, W, H), lingrad((0, 0), (0, 700), mix((200, 120, 80), (110, 180, 240), u), mix((240, 190, 130), (220, 240, 250), u)))
        canh.sun(cv, 1600, 180, 70, (255, 230, 170))
        canh.hills(cv, 640, 70, mix((150, 100, 80), (120, 140, 120), u), 2, 0, 0.2)
        canh.ground(cv, 800, (120, 100, 80), (90, 70, 56))
    S.scene = scene
    def sea(cv, t):
        for k, (x, s_) in enumerate(((900, 1.1), (1180, 1.5), (1460, 1.0), (1720, 1.3))):
            v3.stromatolite(cv, x, 790, s_)
            if t > t_ox:
                for j in range(3):
                    q = ((t - t_ox) * 0.7 + j * 0.33 + k * 0.17) % 1
                    cv.drawPath(oval(x + 20 * (j - 1) + 8 * math.sin(t * 3 + j), 700 - 300 * q, 8, 8), stroke((240, 255, 255), 3, int(220 * (1 - q))))
        canh.water(cv, 735, t, (70, 140, 150), 120, x0=640)
        bank(cv, 700, 830)
    S.mid.append(sea)
    S.xu.act(S.cue("cục đá"), 2.0, "point", target=(1180, 720))
    S.do.act(S.cue("ngôi nhà"), 2.0, "point", target=(1180, 720))
    S.focus = (1180, 720)
    S.big(S.cue("sự sống đầu tiên", after=S.L(1)["t1"]), "SỰ SỐNG ĐẦU TIÊN: VI KHUẨN!")
    S.card(S.cue("kính hiển vi"), "NHỎ XÍU: PHẢI DÙNG KÍNH HIỂN VI")
    S.card(S.cue("vi khuẩn lam"), "VI KHUẨN LAM NHẢ RA Ô-XI", dur=3.8)
    S.card(S.cue("nước úc"), "ÚC: ĐÁ NÀY VẪN ĐANG LỚN!", dur=3.6)
    S.cam(S.cue("nước úc"), 1.15, 1150, 620)


# ====================================================================== S03 biển kỷ Cambri
def s03(S):
    S.year = "500 TRIỆU NĂM TRƯỚC"
    for a in (S.do, S.xu): a.helmet = True
    t_ano = S.L(4)["t0"] - 1.0
    ax, _ = track([(S.start, 2400), (t_ano, 2300), (t_ano + 2.5, 1250), (S.L(-1)["t1"], 1150), (S.L(-1)["t1"] + 3, -300)])
    def scene(cv, t):
        v3.seafloor(cv, t, 0.0)
    S.scene = scene
    def life(cv, t):
        for k, (x0, sp, s_) in enumerate(((1100, 18, 1.0), (1500, -12, 0.8), (1800, 10, 0.9), (700, 14, 0.7))):
            x = x0 + sp * (t - S.start) * 0.6
            A3(cv, "trilobite", x, 905 + k * 12, s_, t, face=1 if sp > 0 else -1, walk=t)
        y = 420 + 30 * math.sin(t * 1.3)
        A3(cv, "anomalocaris", ax(t), y, 1.3, t, face=-1)
    S.mid.append(life)
    S.front.append(lambda cv, t: canh.particles(cv, t, "bubble", 40, seed=4))
    S.xu.act(S.L(0)["t0"], 2.0, "excited")
    S.big(S.cue("bùng nổ"), "BÙNG NỔ KỶ CAMBRI!")
    S.do.act(S.cue("bọ ba thùy"), 2.2, "point", target=(1150, 880))
    S.focus = (1150, 820)
    S.card(S.cue("tinh thể"), "MẮT LÀM BẰNG TINH THỂ ĐÁ")
    S.do.act(S.cue("anomalocaris"), 2.2, "point", target=(1250, 420))
    S.sfx.append((t_ano + 1.0, "whoosh", 0.6))
    S.card(S.cue("nửa mét"), "DÀI KHOẢNG NỬA MÉT", dur=3.0)
    S.big(S.cue("lớn nhất biển"), "THỢ SĂN CỦA BIỂN CAMBRI")
    S.amb = "sea"


# ====================================================================== S04 cá giáp
def s04(S):
    S.year = "380 TRIỆU NĂM TRƯỚC"
    for a in (S.do, S.xu): a.helmet = True
    fx_, _ = track([(S.start, 2600), (S.t0 + 1.0, 2400), (S.t0 + 5.0, 1300), (S.L(-1)["t0"], 1220), (S.L(-1)["t1"] + 3, -500)])
    t_blade = S.cue("lưỡi xương")
    S.scene = lambda cv, t: v3.seafloor(cv, t, 0.5)
    def fish(cv, t):
        op = max(0, math.sin((t - t_blade) * 3)) if t > t_blade else 0.25 * max(0, math.sin(t * 1.5))
        A3(cv, "dunkleosteus", fx_(t), 460 + 25 * math.sin(t * 1.1), 1.15, t, face=-1, open_=op)
    S.mid.append(fish)
    S.front.append(lambda cv, t: canh.particles(cv, t, "bubble", 30, seed=6))
    S.xu.act(S.L(0)["t0"], S.L(1)["t0"] - S.L(0)["t0"], "scared")
    S.do.act(S.cue("dunkleosteus"), 2.2, "point", target=(1100, 420))
    S.focus = (1150, 450)
    S.measure(S.cue("ba tới bốn"), 1300 - 300, 1300 + 380, 640, "~3–4 MÉT", 3.4)
    S.bars(S.cue("thợ săn lớn nhất"), [("DUNKLEOSTEUS ~3,5 M", 3.5, (110, 120, 130), None), ("Ô TÔ ~4 M", 4.0, (60, 160, 230), "o_to"),
                                       ("XU ~1 M", 1.0, (240, 90, 150), "xu")], "DÀI CỠ NÀO?", dur=4.6)
    S.amb = "sea"
    S.stamp(S.cue("không có răng"), "KHÔNG CÓ RĂNG!")
    S.card(S.cue("tự mài"), "LƯỠI XƯƠNG TỰ MÀI SẮC", dur=3.4)
    S.sfx.append((t_blade + 0.2, "thud", 0.5))


# ====================================================================== S05 cá biết chống tay
def s05(S):
    S.year = "375 TRIỆU NĂM TRƯỚC"
    t_lift = S.cue("chống vây") - 0.5
    def scene(cv, t):
        canh.sky(cv, (150, 200, 220), (235, 240, 220)); canh.sun(cv, 300, 160, 60)
        canh.hills(cv, 620, 80, (110, 150, 110), 2, 0, 0.2)
        canh.ground(cv, 790, (130, 110, 80), (100, 84, 60))
        for x, s_ in ((160, 1.0), (900, 0.8)): canh.reeds(cv, x, 860, s_, t, seed=x)
    S.scene = scene
    def tik(cv, t):
        canh.water(cv, 800, t, (80, 140, 140), 200, x0=1350)
        lift = ramp(t, t_lift, 0.8) * (0.6 + 0.4 * math.sin(t * 2.2))
        A3(cv, "tiktaalik", 1180, GY - 10, 1.35, t, face=-1, lift=lift)
        canh.reeds(cv, 1500, 960, 1.0, t, seed=3)
    S.mid.append(tik)
    S.xu.act(S.cue("con cá kia"), 2.0, "point", target=(1050, 860))
    S.do.act(t_lift + 0.3, 2.0, "point", target=(1050, 860))
    S.focus = (1050, 840)
    S.card(S.cue("cổ tay", after=S.L(2)["t0"]), "CÁ CÓ CỔ, VÂY CÓ XƯƠNG CỔ TAY", dur=4.0)
    S.big(S.cue("cầu nối"), "CẦU NỐI: CÁ VÀ CON VẬT 4 CHÂN")
    S.xu.act(S.cue("tập đi"), 1.8, "excited")
    S.big(S.cue("lên cạn"), "TỪ DƯỚI NƯỚC LÊN CẠN!")
    S.do.act(S.L(-1)["t1"], 1.3, "laugh")
    S.cam(t_lift, 1.15, 1100, 640)
    S.cam(S.L(-2)["t0"], 1.0, W / 2, H / 2)


# ====================================================================== S06 rừng than đá
def s06(S):
    S.year = "300 TRIỆU NĂM TRƯỚC"
    t_dr = S.cue("chuồn chuồn") - 0.4
    t_mil = S.L(4)["t0"] - 1.5
    mx, mmov = track([(S.start, 2500), (t_mil, 2400), (t_mil + 5, 1350), (S.L(-1)["t1"] + 1, 1200)])
    def scene(cv, t):
        canh.sky(cv, (140, 190, 150), (220, 236, 200))
        for x, s_ in ((1500, 0.9), (1750, 0.7), (1100, 0.8)):
            cv.save(); v3.lepido(cv, x, 760, s_, t, seed=x); cv.restore()
        cv.drawRect(skia.Rect(0, 0, W, H), fill((220, 240, 220), 70))
        for x, s_ in ((150, 1.25), (800, 1.1), (1900, 1.3)): v3.lepido(cv, x, 860, s_, t, seed=x)
        canh.ground(cv, 820, (70, 100, 50), (50, 74, 36))
        for x, s_ in ((60, 1.4), (620, 1.1), (1300, 1.5), (1760, 1.2)): canh.fern(cv, x, 900, s_, t, seed=x)
    S.scene = scene
    def bugs(cv, t):
        A3(cv, "arthropleura", mx(t), GY + 30, 1.25, t, face=-1, walk=mx(t) / 300)
    S.mid.append(bugs)
    def fly(cv, t):
        if t < t_dr - 2: x = 2300
        tt = t - t_dr
        x = 1250 + 520 * math.sin(tt * 0.55) if tt > 0 else lerp(2300, 1250, smooth((t - (t_dr - 2)) / 2))
        y = 330 + 120 * math.sin(tt * 1.3)
        dx = math.cos(tt * 0.55)
        A3(cv, "meganeura", x, y, 1.15, t, face=1 if (dx > 0 and tt > 0) else -1, rot=8 * math.sin(t * 2))
    S.front.append(fly)
    S.front.append(lambda cv, t: canh.particles(cv, t, "firefly", 25, seed=8))
    S.xu.act(S.L(0)["t0"], 2.2, "lookup")
    S.xu.act(t_dr + 0.4, 1.8, "cheeks")
    S.do.act(S.cue("meganeura"), 2.2, "point", target=(1250, 330))
    S.focus = (1250, 400)
    S.vs(S.cue("bảy mươi"), ["meganeura", "xu"], "SẢI CÁNH ~70 CM: GẦN BẰNG XU", sizes=[1.0, 1.0], dur=4.0)
    S.xu.act(t_mil + 1.0, 2.5, "scared")
    S.do.act(S.cue("arthropleura"), 2.2, "point", target=(1350, 880))
    S.vs(S.cue("hai mét rưỡi"), ["arthropleura", "giuong"], "DÀI ~2,5 MÉT: HƠN CẢ CÁI GIƯỜNG", sep=">", dur=4.0)
    S.amb = "forest"
    S.card(S.cue("nhiều ô-xi"), "KHÔNG KHÍ NHIỀU Ô-XI HƠN BÂY GIỜ", dur=3.6)
    S.big(S.cue("than đá", after=S.L(-2)["t0"]), "CÂY CỔ THÀNH THAN ĐÁ!")


# ====================================================================== S07 Dimetrodon
def s07(S):
    S.year = "280 TRIỆU NĂM TRƯỚC"
    dx_, dmov = track([(S.start, 1300), (S.L(4)["t0"], 1300), (S.L(4)["t0"] + 3, 1150), (S.L(-1)["t1"] + 2, 1150)])
    def scene(cv, t):
        canh.sky(cv, (230, 160, 100), (250, 220, 170)); canh.sun(cv, 1650, 170, 70, (255, 240, 180))
        canh.hills(cv, 640, 80, (190, 110, 80), 2, 0, 0.2)
        canh.hills(cv, 730, 40, (170, 90, 64), 5, 0, 0.4)
        canh.ground(cv, 790, (176, 100, 70), (140, 76, 54))
        for k in range(6): canh.rock(cv, 120 + k * 340, 900 + (k * 41) % 90, 0.3 + 0.1 * (k % 2), (150, 100, 80))
    S.scene = scene
    S.mid.append(lambda cv, t: A3(cv, "dimetrodon", dx_(t), GY - 10, 1.55, t, face=-1, walk=dx_(t) / 120, stride=1.0 if dmov(t) else 0.0))
    S.xu.act(S.L(0)["t0"], 2.0, "point", target=(1250, 620))
    S.focus = (1250, 640)
    S.stamp(S.cue("không phải khủng long"), "KHÔNG PHẢI KHỦNG LONG!")
    S.card(S.cue("bốn mươi"), "SỐNG TRƯỚC KHỦNG LONG HƠN 40 TRIỆU NĂM", dur=3.8)
    S.big(S.cue("họ hàng xa"), "HỌ HÀNG XA CỦA THÚ CÓ VÚ!")
    S.do.act(S.cue("gai xương"), 2.2, "point", target=(1250, 620))
    S.card(S.cue("bàn cãi"), "CÁNH BUỒM: VẪN CÒN BÀN CÃI", dur=3.0)
    S.do.act(S.L(-1)["t1"], 1.3, "laugh")


# ====================================================================== S08 đại tuyệt chủng
def s08(S):
    S.year = "252 TRIỆU NĂM TRƯỚC"
    t_ly = S.cue("mập mập") - 1.0
    lx, lmov = track([(S.start, 2300), (t_ly, 2300), (t_ly + 4.5, 1250), (S.L(-1)["t1"] + 2, 1200)])
    def scene(cv, t):
        u = ramp(t, t_ly, 3.0) * 0.6
        canh.sky(cv, mix((30, 20, 24), (120, 140, 160), u), mix((120, 60, 40), (220, 200, 170), u))
        v3.volcano(cv, 400, 720, 0.9, t, erupt=1 - u)
        v3.volcano(cv, 1000, 700, 0.6, t + 1, erupt=1 - u)
        v3.volcano(cv, 1600, 730, 1.0, t + 2, erupt=1 - u)
        canh.ground(cv, 800, mix((80, 64, 60), (150, 130, 100), u), mix((50, 40, 38), (120, 100, 76), u))
        for x, s_ in ((300, 1.0), (1700, 1.3)): canh.stump(cv, x, 840, s_)
    S.scene = scene
    S.mid.append(lambda cv, t: A3(cv, "lystrosaurus", lx(t), GY - 10, 1.6, t, face=-1, walk=lx(t) / 110, stride=1.0 if lmov(t) else 0.0))
    S.front.append(lambda cv, t: canh.particles(cv, t, "ash", int(80 * (1 - ramp(t, t_ly, 3.0) * 0.7)), seed=9))
    S.card(S.cue("nước nga"), "NÚI LỬA PHUN HÀNG TRĂM NGHÌN NĂM", dur=3.6)
    S.big(S.cue("lớn nhất từ trước"), "ĐẠI TUYỆT CHỦNG LỚN NHẤT!")
    S.extinct(S.cue("tám, chín") - 0.3, dur=6.5)
    S.amb = "lava"
    S.xu.act(S.cue("mập mập"), 2.0, "point", target=(1300, 820))
    S.do.act(S.cue("lystrosaurus"), 2.0, "point", target=(1250, 820))
    S.focus = (1250, 820)
    S.vs(S.cue("con heo"), ["lystrosaurus", "heo"], "TO CỠ CON HEO", dur=3.8)
    S.stamp(S.cue("sống sót"), "SỐNG SÓT!", (30, 150, 70))
    S.do.act(S.L(-1)["t1"], 1.3, "laugh")
    S.sfx.append((S.start + 0.4, "thud", 0.6))


# ====================================================================== S09 con khủng long đầu tiên
def s09(S):
    S.year = "230 TRIỆU NĂM TRƯỚC"
    t_end = S.L(-1)["t1"]
    ex, emov = track([(S.start, 2300), (S.t0 + 0.3, 1900), (S.t0 + 2.2, 1250), (t_end - 2.0, 1250), (t_end + 1.5, 2400)])
    def scene(cv, t):
        canh.sky(cv, (130, 190, 230), (245, 230, 190)); canh.sun(cv, 1650, 160, 60)
        canh.hills(cv, 640, 70, (200, 170, 120), 2, 0, 0.2)
        for x, s_ in ((1500, 0.9), (1800, 1.1), (200, 1.0)): canh.conifer(cv, x, 760, s_, t, (60, 110, 70))
        canh.ground(cv, 790, (214, 180, 120), (180, 146, 92))
        for k in range(12): canh.grass(cv, 60 + k * 160, 880 + (k * 47) % 140, 1.0, t, (150, 150, 70), seed=k)
    S.scene = scene
    def dino(cv, t):
        x = ex(t); face = 1 if ex(t + 0.05) > ex(t - 0.05) + 0.5 else -1
        A3(cv, "eoraptor", x, GY - 10, 1.6, t, face=face, walk=x / 160, stride=1.0 if emov(t) else 0.0)
    S.mid.append(dino)
    S.do.act(S.L(0)["t0"], 2.2, "point", target=(1300, 700))
    S.focus = (1250, 700)
    S.big(S.cue("khủng long đầu tiên"), "MỘT TRONG NHỮNG KHỦNG LONG ĐẦU TIÊN!")
    S.card(S.cue("một mét"), "CHỈ DÀI ~1 MÉT", dur=3.0)
    S.card(S.cue("argentina"), "EORAPTOR · ARGENTINA · ~230 TRIỆU NĂM", dur=3.6)
    S.bars(S.cue("bạo chúa"), [("EORAPTOR ~1 M", 1.0, (120, 160, 90), "eoraptor"), ("KHỦNG LONG BẠO CHÚA ~12 M", 12.0, (110, 150, 90), "trex")],
           "NHỎ XÍU LÚC ĐẦU", dur=4.4)
    S.big(S.cue("một trăm sáu mươi"), "THỐNG TRỊ HƠN 160 TRIỆU NĂM")
    S.do.act(S.L(-1)["t1"], 1.4, "laugh"); S.xu.act(S.L(-1)["t1"], 1.4, "cheer")
    S.sfx.append((S.t0 + 0.3, "roar", 0.35))


# ====================================================================== OUTRO
def outro_quiz(S, question, options):
    outro2(S)
    S.warn = [w for w in S.warn if "con ngựa" not in w]
    S.fx = [f for f in S.fx if f[1] != "card"]
    S.sfx = [s_ for s_ in S.sfx if s_[1] != "pop"]
    S.xu.acts = [a for a in S.xu.acts if a[2] != "excited"]
    tq = S.cue("câu đố"); t_ch = S.cue("các bạn chọn")
    qdur = t_ch - tq + 5.4
    S.quiz(tq, question, options, dur=qdur, secs=5)
    S.xu.act(tq, 1.8, "excited")
    S.do.act(S.cue("a là"), 3.0, "explain")
    S.card(max(S.cue("đăng ký"), tq + qdur), "ĐĂNG KÝ KHÁM PHÁ VUI", dur=3.6, col=(220, 40, 40))


def outro(S):
    outro_quiz(S, "CON NÀO CÓ XƯƠNG GIỐNG CỔ TAY SỚM NHẤT?",
               [("BỌ BA THÙY", "trilobite"), ("TIKTAALIK", "tiktaalik"), ("KHỦNG LONG", "eoraptor")])
