"""Dàn cảnh TẬP 05 (khủng long 05): Đuổi theo kẻ trộm! Ngày cuối cùng của khủng long (Hell Creek, 66 triệu năm trước).
Nhiều cảnh quay trong một đoạn (S.shot), nhân vật chạy/núp/nhảy, rung máy, rượt đuổi."""
import math
import skia
from ve import *
import canh, con_vat
import ve_tap05 as v5
from canh import W, H, GY
from tap02 import track, ramp
from tap03 import intro_short, outro_quiz

A5 = v5.draw5
GREEN, RED, ORANGE = (30, 150, 70), (210, 40, 40), (210, 120, 30)
YEAR = "66 TRIỆU NĂM TRƯỚC"


def build(ep):
    S = {s.id: s for s in ep.secs}
    for f in (intro, s01, s02, s03, s04, s05, s06, s07, s08, outro):
        sid = f.__name__.upper()
        if sid in S: f(S[sid])


def t0(S, i): return S.L(i)["t0"]
def t1(S, i): return S.L(i)["t1"]


def steps(S, a, b, every=0.9, amp=9, gain=0.35):
    """Bước chân khổng lồ: rung máy + tiếng thịch đều đặn."""
    t = a
    while t < b:
        S.shake(t, 0.35, amp); S.sfx.append((t, "thud", gain)); t += every


def burst(S, t, txt, x, y, col=(255, 214, 0), dur=0.8, size=120):
    """Chữ tượng thanh bật ra (CỐC!, ÙM!, RẦM!)."""
    def f(cv, tt):
        a = tt - t
        if not (0 <= a < dur): return
        k = eback(a / 0.18) * (1 - smooth((a - dur + 0.2) / 0.2))
        cv.save(); cv.translate(x, y); cv.rotate(-8 + 4 * math.sin(a * 30)); cv.scale(k, k)
        for j in range(10):
            ang = j / 10 * 2 * math.pi
            cv.drawLine(math.cos(ang) * size * 0.9, math.sin(ang) * size * 0.6, math.cos(ang) * size * 1.4, math.sin(ang) * size * 0.95,
                        stroke(col, 8))
        text(cv, txt, 0, size * 0.35, size, col, outline=14, oc=(40, 20, 10))
        cv.restore()
    S.over.append(f)


# ====================================================================== INTRO
def intro(S):
    intro_short(S, "NGÀY CUỐI CÙNG CỦA KHỦNG LONG", "ĐÔ VÀ XU · TẬP 5")


# ====================================================================== S01 Kẻ trộm có lông
def s01(S):
    S.year = YEAR; S.amb = "forest"
    t_land = S.start + 1.0
    MX, MY = 860, 800
    t_grab = t0(S, 2) + 0.9
    t_flee = t0(S, 3) + 0.2
    t_info = t0(S, 5)            # cảnh 2: con Anzu đứng trên đồi xa, ngoái lại trêu
    t_xu = t0(S, 8) - 0.1        # cảnh 3: cận Xu nói câu chốt
    t_go = S.cue("đi!", after=t0(S, 10))
    # --- cảnh 1: bãi dương xỉ, máy rơi xuống
    def scene1(cv, t):
        v5.hell_creek(cv, t, seed=0)
        u = (t - S.start) / (t_land - S.start)
        if u < 1: y = lerp(-400, MY, u * u)
        else: y = MY - 60 * abs(math.sin((t - t_land) * 9)) * math.exp(-(t - t_land) * 5)
        canh.time_machine(cv, MX, y, 1.15, t, shake=0.5 if t_land < t < t_land + 1.2 else 0)
        if 0 <= t - t_land < 0.9: v5.dust(cv, MX, MY + 110, t, t_land, 2.5)
    S.scene = scene1
    S.sfx += [(S.start + 0.2, "warp", 0.6), (t_land, "thud", 0.9), (t_land + 0.25, "boing", 0.5)]
    S.shake(t_land, 0.8, 22)
    for a, x in ((S.do, MX - 170), (S.xu, MX - 330)):
        a.home = MX; a.hide(S.start, t_land + 0.35); a.place(t_land + 0.35, x=MX - 40); a.jump(t_land + 0.35, 90, 0.5)
        a.walk(t_land + 0.4, x, 600)
    S.do.act(t0(S, 0), 1.6, "cheeks"); S.xu.act(t0(S, 0), 1.6, "scared")
    # viên pin văng ra, lăn, bị cướp
    def gem(cv, t):
        if t < t_land + 0.1 or t > t_info: return
        u = (t - t_land - 0.1) / 0.9
        if u < 1: x, y = lerp(MX + 60, 1330, u), lerp(MY - 40, 905, u) - 260 * math.sin(u * math.pi)
        else: x, y = 1330 + 30 * min(1, (u - 1) * 0.5), 905
        if t < t_grab: v5.crystal(cv, x, y, 1.0, t)
    S.mid.append(gem)
    ax, amov = track([(S.start, 2300), (t0(S, 2) - 0.1, 2300), (t_grab - 0.1, 1420), (t_flee, 1420), (t_flee + 1.0, 2400)])
    def thief(cv, t):
        if t > t_info: return
        mv = amov(t); run = t > t_flee
        face = 1 if run else -1
        pk = math.sin(clamp((t - t_grab + 0.3) / 0.6) * math.pi) if t_grab - 0.3 < t < t_grab + 0.3 else 0
        A5(cv, "anzu", ax(t), 935, 0.78, t, face=face, walk=(t - S.start) * (3.0 if run else 2.2), stride=1.2 if mv else 0,
           crystal=t >= t_grab, peck=pk, tilt=-18 if (t_grab + 0.3 < t < t_flee) else 0, fluff=1 if t_grab < t < t_flee else 0)
        if mv: v5.dust(cv, ax(t) + 60 * face * -1, 935, t, t - (t % 0.3), 1.0)
    S.mid.append(thief)
    S.sfx += [(t0(S, 2) - 0.1, "whoosh", 0.6), (t_grab, "squeak", 0.6), (t_flee, "whoosh", 0.7)]
    S.xu.act(t0(S, 1), 2.4, "point", target=(1330, 880))
    S.focus = (1330, 800)
    S.do.act(t0(S, 3), 1.2, "point", target=(2000, 700)); S.do.run(t0(S, 3) + 0.1, S.do.x_at(t0(S, 3)) + 260, 800)
    S.xu.act(t0(S, 4), 2.0, "think")
    # --- cảnh 2: đồi xa, Anzu dừng lại ngoái nhìn, ngậm viên pin (máy qua vai hai anh em)
    def scene2(cv, t):
        v5.hell_creek(cv, t, seed=3, ground_y=780)
        A5(cv, "anzu", 1250, 800, 0.95, t, face=-1, crystal=True, tilt=-16 * math.sin(t * 1.5), fluff=0.5 + 0.5 * math.sin(t * 2))
        v5.ferns_front(cv, t, 1040, seed=4, n=5)
    S.shot(t_info, scene2, "whip", 1, cam=(1.0, W / 2, H / 2))
    S.do.place(t_info, x=330, gy=1060, s=1.15, face=1); S.xu.place(t_info, x=120, gy=1060, s=1.15, face=1)
    S.do.act(t_info + 0.3, 2.2, "point", target=(1250, 500))
    S.bars(S.cue("xe hơi"), [("ANZU ~3,5 M", 3.5, (206, 128, 72), "anzu"), ("XE HƠI ~4,5 M", 4.5, (60, 160, 230), "o_to")], "DÀI CỠ NÀO?", dur=4.2)
    S.card(S.cue("con vẹt"), "MỎ NHƯ MỎ VẸT, KHÔNG CÓ RĂNG", dur=3.4)
    S.big(S.cue("biệt danh"), "BIỆT DANH: \u201CGÀ TỪ ĐỊA NGỤC\u201D", dur=3.4, col=(255, 120, 60))
    S.cam(t0(S, 6), 1.25, 1150, 560, 1.6)
    # --- cảnh 3: quay lại hai anh em, cận Xu
    S.shot(t_xu, None, "cut", cam=(1.5, 520, 640))
    S.shot(t_xu, scene1, "cut")
    S.do.place(t_xu, x=640, gy=GY, s=0.85, face=-1); S.xu.place(t_xu, x=420, gy=GY, s=0.85, face=1)
    S.xu.act(t_xu, 3.0, "hips")
    S.cam(t0(S, 9), 1.2, 560, 620, 0.8)
    S.do.act(t0(S, 9), 2.6, "whisper")
    S.cam(t0(S, 10), 1.0, W / 2, H / 2, 0.6)
    S.xu.act(t0(S, 10), 1.0, "point", target=(1900, 700))
    S.xu.run(t_go + 0.1, 2300, 760); S.do.run(t_go + 0.2, 2300, 760)
    S.over.append(lambda cv, t: v5.speed_lines(cv, t, ramp(t, t_go + 0.3, 0.3), dirx=1))


# ====================================================================== S02 Trốn giữa bầy mỏ vịt
def s02(S):
    S.year = YEAR; S.amb = "forest"
    WY = 860
    t_herd = t0(S, 1) + 0.6
    t_close = t0(S, 2)
    t_cross = t0(S, 7) + 0.3
    def scene1(cv, t):
        v5.hell_creek(cv, t, seed=1, ground_y=760)
        canh.water(cv, 800, t, (70, 140, 170), 220)
        canh.ground(cv, 900, (120, 150, 96), (100, 130, 80))
    S.scene = scene1
    for a, x in ((S.do, 560), (S.xu, 380)):
        a.place(S.start, x=-200, face=1); a.run(S.start + 0.1, x, 650)
    steps(S, t0(S, 0) - 0.3, t_herd + 4, 1.1, 6, 0.3)
    herd = [(0.0, 2500, 1500, 0.72), (0.8, 2700, 1880, 0.6), (1.6, 2900, 2250, 0.55)]
    def herd_draw(cv, t):
        if t > t_cross: return
        for d_, xa, xb, s_ in reversed(herd):
            ta = t_herd + d_
            x = lerp(xa, xb, smooth((t - ta) / 5.0)) if t > ta else xa
            mv = ta < t < ta + 5
            A5(cv, "edmonto", x, 905 - (0.72 - s_) * 200, s_, t, face=-1, walk=(t - ta) * 0.9, stride=0.9 if mv else 0,
               graze=0.8 if t > ta + 5.5 and int(t / 3) % 2 else 0, chew=1 if t > ta + 5.5 else 0)
    S.mid.append(herd_draw)
    S.xu.act(t0(S, 0), 2.4, "scared"); S.do.act(t0(S, 1), 2.6, "whisper")
    S.focus = (1500, 500)
    # --- cận đầu mỏ vịt
    S.shot(t_close, None, "cut", cam=(1.6, 1250, 640))
    S.xu.act(t0(S, 2), 2.6, "point", target=(1200, 640))
    S.cam(t0(S, 3) + 1.2, 1.0, W / 2, H / 2, 1.2)
    S.do.act(S.cue("edmontosaurus"), 2.2, "point", target=(1500, 560))
    S.bars(S.cue("xe buýt"), [("EDMONTOSAURUS ~12 M", 12.0, (128, 146, 116), "edmonto"), ("XE BUÝT ~12 M", 12.0, (250, 200, 40), "bus")],
           "DÀI CỠ NÀO?", dur=4.2)
    S.xu.act(t0(S, 4), 1.6, "cheeks")
    S.card(S.cue("cả trăm"), "HÀNG TRĂM CÁI RĂNG XẾP CHỒNG: MÒN TỚI ĐÂU THAY TỚI ĐÓ", dur=4.4)
    S.xu.act(t0(S, 6), 3.0, "hips")
    # --- cảnh qua sông: đi lom khom giữa bầy, nước bắn
    def scene2(cv, t):
        v5.hell_creek(cv, t, seed=5, ground_y=700, trees=True)
        canh.water(cv, 740, t, (70, 140, 170), 230)
    def cross(cv, t):
        if t < t_cross: return
        for k, (dx, s_) in enumerate(((0, 0.75), (620, 0.7), (-640, 0.68))):
            x = 900 + dx + (t - t_cross) * 120
            A5(cv, "edmonto", x, 960, s_, t, face=1, walk=(t - t_cross) * 0.8 + k * 0.3, stride=0.9)
            v5.dust(cv, x - 100, 960, t, t - (t % 0.5), 1.4)
    def splash_front(cv, t):
        if t < t_cross: return
        canh.water(cv, 990, t, (80, 150, 180), 150)
        for a in (S.do, S.xu):
            x = a.x_at(t)
            for k in range(3):
                u = ((t * 2.2 + k / 3 + (a is S.xu) * 0.4) % 1)
                cv.drawPath(oval(x + (k - 1) * 30, 975 - 50 * u, 10 * (1 - u) + 3, 10 * (1 - u) + 3), fill((220, 240, 255), int(220 * (1 - u))))
    S.mid.append(cross); S.front.append(splash_front)
    S.shot(t_cross, scene2, "whip", 1, cam=(1.05, W / 2, H / 2))
    S.do.place(t_cross, x=500, gy=975, face=1); S.xu.place(t_cross, x=330, gy=975, face=1)
    S.do.sneak(t_cross + 0.1, 1350, 170); S.xu.sneak(t_cross + 0.1, 1180, 170)
    S.cam(t_cross + 0.2, 1.15, 1300, 600, 5.0)
    S.sfx += [(t_cross + k * 0.7, "splash", 0.35) for k in range(6)]
    def far_thief(cv, t):
        if t < t0(S, 8): return
        u = t - t0(S, 8)
        A5(cv, "anzu", 1620 + u * 110, 560, 0.28, t, face=1, crystal=True, walk=u * 2.5, stride=1.2)
    S.mid.insert(0, far_thief)
    S.xu.act(t0(S, 8), 2.6, "point", target=(1700, 500))
    S.focus = (1700, 500)


# ====================================================================== S03 Đầu cứng
def s03(S):
    S.year = YEAR; S.amb = "forest"
    t_look = t0(S, 7)
    t_run = S.cue("chạy!", after=t_look) + 0.05
    t_close = t0(S, 3)
    bonks = [t0(S, 0) - 0.25, t0(S, 1) + 1.4, t0(S, 2) + 1.8, t0(S, 5) + 0.6]
    def scene(cv, t):
        v5.hell_creek(cv, t, seed=2, ground_y=760, near=(140, 170, 100))
        for k in range(14): canh.grass(cv, 60 + k * 140, 800 + (k * 41) % 70, 1.3, t * 1.6, seed=k)
    S.scene = scene
    S.do.place(S.start, x=1530, face=-1); S.xu.place(S.start, x=1730, face=-1)
    def pair(cv, t):
        # hai con lùi lại rồi lao vào nhau, cụng đầu ở các mốc bonks
        off = 160; butt = 0.0
        for b in bonks:
            a = t - b
            if -1.0 < a < 0: off = lerp(160, 20, smooth((a + 1.0) / 1.0)); butt = 1
            elif 0 <= a < 0.6: off = lerp(20, 160, smooth(a / 0.6)); butt = 1 - smooth(a / 0.6)
        if t >= t_look:     # con bên phải quay sang nhìn hai anh em, cào chân, rồi đuổi
            k = t - t_look
            A5(cv, "pachy", 760 - off, 930, 0.78, t, face=1, butt=0.2)
            if t < t_run:
                A5(cv, "pachy", 960, 930, 0.78, t, face=1, butt=min(1, k), paw=1, angry=True)
            else:
                x = 960 + (t - t_run) * 640; x = min(x, 1700)
                A5(cv, "pachy", x, 930, 0.78, t, face=1, butt=1, walk=(t - t_run) * 3, stride=1.2 if x < 1700 else 0, angry=True)
            return
        A5(cv, "pachy", 760 - off, 930, 0.78, t, face=1, butt=butt)
        A5(cv, "pachy", 960 + off, 930, 0.78, t, face=-1, butt=butt)
    S.mid.append(pair)
    for b in bonks:
        S.sfx.append((b, "thud", 0.8)); S.shake(b, 0.3, 10); burst(S, b, "CỐC!", 860, 520)
    S.xu.act(t0(S, 0), 1.4, "cheeks"); S.do.act(t0(S, 1), 2.4, "point", target=(860, 600))
    S.focus = (860, 600)
    # cận vòm sọ
    S.shot(t_close, None, "cut", cam=(1.7, 780, 560))
    S.card(S.cue("hai mươi lăm"), "VÒM SỌ DÀY ~25 CM", dur=3.4)
    S.cam(t0(S, 4), 1.0, W / 2, H / 2, 0.9)
    S.card(S.cue("bị lõm"), "NHIỀU SỌ CÓ VẾT LÕM ĐÃ LÀNH", dur=3.4, col=ORANGE)
    S.shot(t0(S, 6), None, "cut", cam=(1.45, 1620, 640))
    S.xu.act(t0(S, 6), 3.0, "hips")
    S.cam(t_look, 1.0, W / 2, H / 2, 0.5)
    S.do.act(t_look, t_run - t_look, "scared"); S.xu.act(t_look, t_run - t_look, "scared")
    S.sfx.append((t_look + 0.3, "roar", 0.25))
    S.do.run(t_run, 2350, 820); S.xu.run(t_run + 0.1, 2350, 820)
    S.over.append(lambda cv, t: v5.speed_lines(cv, t, ramp(t, t_run + 0.2, 0.3), dirx=1))


# ====================================================================== S04 Tảng đá biết thở
def s04(S):
    S.year = YEAR; S.amb = "forest"
    AX = 1250
    t_up = t0(S, 2) - 0.2
    t_turn = t0(S, 6) + 2.8
    t_swing = t0(S, 7) - 0.15
    def scene(cv, t):
        v5.hell_creek(cv, t, seed=4, ground_y=740)
    S.scene = scene
    import ve_tap04 as v4
    S.mid.append(lambda cv, t: (v4.big_rock(cv, 1780, 900, 1.1), v4.big_rock(cv, 120, 880, 0.8)))
    # lăn vào: chạy + nhảy + núp
    for a, x in ((S.do, 820), (S.xu, 650)):
        a.place(S.start, x=-200, face=1); tt = a.run(S.start + 0.1, x, 900); a.jump(tt - 0.4, 60, 0.45)
    S.do.act(t0(S, 0), 3.2, "hide"); S.xu.act(t0(S, 0), 3.2, "hide")
    def anky(cv, t):
        tuck = 1 - smooth((t - t_up) / 0.8)
        face = -1 if t < t_turn else 1
        sw = 0.0
        if t_swing <= t < t_swing + 1.2: sw = math.sin((t - t_swing) / 1.2 * 2 * math.pi) * 1.0
        A5(cv, "ankylo", AX, 935, 0.85, t, face=face, tuck=tuck, breath=1, swing=sw)
    S.mid.append(anky)
    S.xu.act(t0(S, 1), 2.0, "think"); S.do.act(t0(S, 1), 2.2, "think")
    S.shake(t_up, 0.9, 16); S.sfx += [(t_up, "thud", 0.7), (t_up + 0.4, "roar", 0.2)]
    for a, x in ((S.do, 560), (S.xu, 360)):
        a.jump(t_up + 0.2, 120, 0.55); a.walk(t_up + 0.8, x, 500)
    S.xu.act(t0(S, 2), 1.6, "cheeks")
    S.stamp(S.cue("hông phải đá"), "KHÔNG PHẢI ĐÁ!", RED)
    S.do.act(S.cue("ankylosaurus"), 2.2, "point", target=(AX, 760))
    S.focus = (AX, 760)
    S.card(S.cue("xe tăng"), "LƯNG PHỦ GIÁP XƯƠNG, NHƯ XE TĂNG", dur=3.6)
    # cận chùy đuôi
    S.shot(t0(S, 5), None, "cut", cam=(1.7, 1640, 720))
    S.xu.act(t0(S, 5), 2.4, "point", target=(1650, 760))
    S.card(S.cue("cái chùy"), "CHÙY ĐUÔI: ĐỦ LÀM GÃY XƯƠNG", dur=3.6, col=RED)
    S.shot(t_turn, None, "cut", cam=(1.0, W / 2, H / 2))
    S.sfx.append((t_turn, "thud", 0.4))
    S.sfx.append((t_swing + 0.25, "whoosh", 1.0)); S.shake(t_swing + 0.3, 0.5, 14)
    S.do.act(t_swing - 0.1, 1.6, "duck"); S.xu.act(t_swing - 0.1, 1.6, "duck")
    S.do.sneak(t0(S, 8) + 0.2, -250, 160); S.xu.sneak(t0(S, 8) + 0.1, -250, 160)


# ====================================================================== S05 Khủng long ba sừng
def s05(S):
    S.year = YEAR; S.amb = "forest"
    TX = 1300
    t_hear = t0(S, 5) - 0.6
    def scene(cv, t):
        v5.hell_creek(cv, t, seed=6, ground_y=760, dusk=0.15 * ramp(t, t0(S, 3), 3))
    S.scene = scene
    def trike_draw(cv, t):
        lk = ramp(t, t0(S, 4) + 1.0, 0.8)
        A5(cv, "trike", TX, 935, 0.95, t, face=-1, chew=0 if lk > 0 else 1, look_up=lk)
    S.mid.append(trike_draw)
    def puddle(cv, t):          # vũng nước gợn theo bước chân
        x, y = 560, 1000
        cv.drawPath(oval(x, y, 150, 34), fill((90, 140, 160)))
        cv.drawPath(oval(x, y, 150, 34), stroke(OUT, 4))
        for k in range(4):
            tb = t_hear + k * 1.1
            u = (t - tb) / 0.9
            if 0 <= u <= 1:
                cv.drawPath(oval(x, y, 20 + 120 * u, 5 + 26 * u), stroke((220, 240, 255), 4, int(220 * (1 - u))))
    S.front.append(puddle)
    for a, x in ((S.do, 600), (S.xu, 420)):
        a.place(S.start, x=-150, face=1); a.walk(S.start + 0.2, x, 330)
    S.xu.act(t0(S, 0), 2.6, "excited")
    S.do.act(S.cue("triceratops"), 2.0, "point", target=(TX - 300, 640))
    S.focus = (TX - 300, 640)
    S.shot(S.cue("hai cái sừng"), None, "cut", cam=(1.6, TX - 420, 560))
    S.card(S.cue("một mét"), "SỪNG TRÊN MẮT DÀI ~1 MÉT", dur=3.4)
    S.cam(t0(S, 2), 1.7, TX - 160, 560, 1.6)          # lia dọc diềm cổ tới vết sẹo
    S.card(S.cue("dấu răng"), "XƯƠNG BA SỪNG CÓ DẤU RĂNG BẠO CHÚA", dur=4.0, col=RED)
    S.cam(t0(S, 4), 1.0, W / 2, H / 2, 1.0)
    S.xu.act(t0(S, 4), 3.0, "scared"); S.do.act(t0(S, 5), 3.0, "hug"); S.xu.act(t0(S, 5), 3.0, "hug")
    steps(S, t_hear, S.end + 1.5, 1.1, 6, 0.45)


# ====================================================================== S06 Bạo chúa
def s06(S):
    S.year = YEAR; S.amb = "forest"
    t_head = S.start + 0.6
    t_roar = t1(S, 3) + 0.1
    t_run = S.cue("chạy!", after=t0(S, 7)) + 0.05
    t_block = t0(S, 8) - 0.2
    t_bye = t0(S, 9) - 0.1
    def scene1(cv, t):
        v5.hell_creek(cv, t, seed=7, ground_y=760, dusk=0.35)
    S.scene = scene1
    rx, rmov = track([(S.start, 2400), (t_head, 2300), (t_head + 3.0, 1560), (t_run, 1560)])
    def rex(cv, t):
        if t >= t_run: return          # sang cảnh rượt đuổi: con này nhường chỗ cho chase_rex
        op, ro = 0.0, 0.0
        if t0(S, 2) - 0.3 < t < t1(S, 2): op = 0.45
        if t_roar <= t < t_roar + 1.4: op = 1.0; ro = 1.0
        A5(cv, "trex", rx(t), 960, 0.95, t, face=-1, walk=(t - t_head) * 0.9, stride=0.8 if rmov(t) else 0, open_=op, roar=ro,
           sniff=0.5 * max(0, math.sin(t * 2)) if t1(S, 4) < t < t_run else 0)
    S.mid.append(rex)
    def birds(cv, t):         # chim bay tán loạn khỏi bìa rừng
        u = t - t_head
        if not (0 <= u < 3): return
        for k in range(7):
            x = 1500 + k * 60 + u * (180 + k * 30); y = 420 - k * 18 - u * (90 + k * 10)
            f = math.sin(t * 20 + k) * 10
            cv.drawPath(P([(x - 18, y - f), (x, y), (x + 18, y - f)], closed=False, tension=0.3), stroke(OUT, 5))
    S.over.append(birds)
    S.sfx += [(t_head, "whoosh", 0.5)]
    steps(S, t_head + 0.4, t_head + 3.0, 0.75, 14, 0.6)
    S.do.place(S.start, x=520, face=1); S.xu.place(S.start, x=330, face=1)
    S.xu.act(t0(S, 0), 2.2, "lookup"); S.do.act(t0(S, 0), 2.2, "lookup")
    S.focus = (1300, 300)
    S.cam(t0(S, 0), 1.08, 1100, 520, 2.0)
    S.bars(S.cue("xe buýt"), [("BẠO CHÚA ~12 M", 12.0, (120, 108, 84), "trex5"), ("XE BUÝT ~12 M", 12.0, (250, 200, 40), "bus")],
           "DÀI CỠ NÀO?", dur=4.0)
    S.card(S.cue("con voi"), "NẶNG ~8 TẤN: HƠN MỘT CON VOI", dur=3.4)
    S.shot(t0(S, 2), None, "cut", cam=(1.9, 1150, 330))      # cận hàm răng
    S.card(S.cue("trái chuối"), "RĂNG DÀI ~30 CM, CỠ TRÁI CHUỐI", dur=3.2, col=RED)
    S.cam(t0(S, 3), 1.25, 1150, 480, 1.5)
    S.card(S.cue("mạnh nhất"), "CÚ CẮN MẠNH NHẤT TRÊN CẠN", dur=3.6, col=RED)
    # gầm!
    S.shot(t_roar, None, "cut", cam=(1.0, W / 2, H / 2), sfx=False)
    S.sfx.append((t_roar, "roar", 1.0)); S.shake(t_roar, 1.4, 26)
    burst(S, t_roar + 0.1, "GRÀOOO!", 1150, 260, (255, 120, 60), 1.3, 110)
    S.over.append(lambda cv, t: v5.speed_lines(cv, t, 0.9 * (1 - ramp(t, t_roar + 0.6, 0.8)) if t > t_roar else 0, dirx=1, n=30))
    S.do.act(t_roar, 1.4, "duck"); S.xu.act(t_roar, 1.4, "duck")
    S.xu.act(t0(S, 4), t1(S, 4) - t0(S, 4), "scared"); S.do.act(t0(S, 4), t1(S, 4) - t0(S, 4), "scared")
    S.stamp(S.cue("hông đúng"), "ĐỨNG IM KHÔNG CÓ TÁC DỤNG!", RED, dur=2.6)
    S.card(S.cue("mũi còn thính"), "MẮT TINH + MŨI THÍNH", dur=3.0, col=ORANGE)
    S.xu.act(t0(S, 6), 1.3, "cheeks")
    # --- rượt đuổi: nền trôi nhanh, hai anh em chạy tại chỗ, bạo chúa đuổi phía sau
    def chase(cv, t):
        sc = (t - t_run) * 900
        v5.hell_creek(cv, 0, seed=7, ground_y=760, dusk=0.35, trees=False)
        for k in range(9):
            x = (k * 330 - sc * 0.6) % (W + 600) - 300
            if k % 2: canh.conifer(cv, x, 740, 0.8, t, (50, 90, 70))
            else: v5.magnolia(cv, x, 750, 0.6, t, (60, 100, 60), seed=k)
        canh.ground(cv, 760, (110, 130, 86), (90, 110, 70))
    S.shot(t_run, chase, "whip", 1, cam=(1.0, W / 2, H / 2))
    S.do.place(t_run, x=1100, face=1); S.xu.place(t_run, x=900, face=1)
    S.do.run(t_run + 0.02, 1180, 40); S.xu.run(t_run + 0.02, 980, 40)
    def chase_rex(cv, t):
        if not (t_run <= t < t_bye): return
        u = t - t_run
        x = lerp(-300, 260, smooth(u / 1.2))
        if t > t_block: x = lerp(260, 120, smooth((t - t_block) / 1.0))
        A5(cv, "trex", x, 980, 0.8, t, face=1, walk=u * 1.6, stride=1.0 if t < t_block + 0.4 else 0, open_=0.6,
           roar=1 if t_block < t < t_block + 0.8 else 0)
        if t < t_block + 0.4: v5.dust(cv, x - 60, 980, t, t - (t % 0.45), 2.0)
    def chase_trike(cv, t):
        if not (t_block - 0.4 <= t < t_bye): return
        x = lerp(2300, 640, smooth((t - t_block + 0.4) / 0.9))
        A5(cv, "trike", x, 975, 0.85, t, face=-1, head_down=1, walk=(t - t_block) * 1.5, stride=1.0 if t < t_block + 0.5 else 0)
    S.mid += [chase_rex, chase_trike]
    S.over.append(lambda cv, t: v5.speed_lines(cv, t, 0.8 if t_run + 0.3 < t < t_block + 0.4 else 0, dirx=1))
    steps(S, t_run + 0.2, t_block + 0.4, 0.5, 10, 0.5)
    S.sfx += [(t_block + 0.2, "roar", 0.7), (t_block + 0.3, "thud", 0.8)]
    S.do.run(t_block + 0.5, 2300, 900); S.xu.run(t_block + 0.6, 2300, 900)
    # --- hai anh em ngoái lại vẫy, từ sau bụi cây
    def scene_bush(cv, t):
        v5.hell_creek(cv, t, seed=8, ground_y=760, dusk=0.35)
        A5(cv, "trike", 700, 860, 0.45, t, face=-1, head_down=0.6)
        A5(cv, "trex", 330, 850, 0.4, t, face=1, walk=(t - t_bye) * 1.4, stride=0)
    S.shot(t_bye, scene_bush, "cut")
    S.do.place(t_bye, x=1480, face=-1); S.xu.place(t_bye, x=1300, face=-1)
    S.xu.act(t_bye, 2.2, "wave"); S.do.act(t_bye, 2.2, "wave")
    S.front.append(lambda cv, t: v5.ferns_front(cv, t, 1030, seed=9, n=7) if t >= t_bye else None)


# ====================================================================== S07 Tổ trứng
def s07(S):
    S.year = YEAR; S.amb = "forest"
    NX, NY = 1350, 960
    t_crawl = S.cue("để em") - 0.2
    t_give = t1(S, 5) - 0.6
    t_take = t0(S, 6) - 0.1
    def scene(cv, t):
        v5.hell_creek(cv, t, seed=10, ground_y=760, dusk=0.25)
        for k in range(6): canh.fern(cv, 1000 + k * 140, 820 + (k % 2) * 30, 1.5, t, seed=k)
    S.scene = scene
    def nest_draw(cv, t):
        v5.nest(cv, NX, NY, 0.95, t)
        if t < t_take: v5.crystal(cv, NX + 140, NY - 40, 0.9, t)
        clip = t >= t_give
        tilt = -20 if t_give - 0.8 < t < t_take + 1.5 else 0
        A5(cv, "anzu", NX + 20, NY + 10, 0.85, t, face=-1, brood=1.0, tilt=tilt + 4 * math.sin(t * 1.3),
           clip=t >= t_take + 0.5, peck=0.6 if t_take < t < t_take + 0.5 else 0)
        v5.nest(cv, NX, NY, 0.95, t, front=True)
        if clip and t < t_take + 0.5: v5._clip(cv, NX - 160, NY + 10, 1.0)
    S.mid.append(nest_draw)
    def held(cv, t):           # viên pin trong tay Xu
        if t < t_take: return
        x = S.xu.x_at(t); v5.crystal(cv, x + 60, S.xu.gy_at(t) - 220, 0.8, t)
    S.front.append(held)
    for a, x in ((S.do, 560), (S.xu, 760)):
        a.place(S.start, x=-150, face=1); a.sneak(S.start + 0.1, x, 260)
    S.xu.act(t0(S, 0), 2.2, "point", target=(NX + 140, NY - 60))
    S.focus = (NX, 800)
    S.do.act(t0(S, 1), 2.6, "whisper")
    S.shot(t0(S, 3), None, "cut", cam=(1.5, NX - 80, 760))
    S.card(S.cue("hóa thạch"), "HỌ HÀNG ANZU: HÓA THẠCH NẰM ẤP TRÊN Ổ TRỨNG", dur=4.6)
    S.shot(t0(S, 4), None, "cut", cam=(1.4, 760, 700))
    S.xu.act(t0(S, 4), 3.6, "hips")
    S.cam(t_crawl, 1.15, 1100, 640, 1.2)
    S.xu.act(t_crawl, t_give - t_crawl, "crawl"); S.xu.sneak(t_crawl + 0.3, NX - 260, 90)
    S.xu.act(t_give, 1.4, "give")
    S.sfx += [(t_give, "ting", 0.5), (t_take + 0.5, "squeak", 0.4)]
    S.xu.walk(t_take + 0.4, 820, 300)
    S.xu.act(t_take + 0.5, 2.4, "cheer"); S.do.act(t0(S, 6), 2.4, "cheer")
    S.cam(t0(S, 6), 1.0, W / 2, H / 2, 1.0)
    S.xu.act(t0(S, 7), 2.2, "wave")


# ====================================================================== S08 Ngôi sao có đuôi
def s08(S):
    S.year = YEAR; S.amb = "forest"
    t_m0 = S.start + 0.5
    t_m1 = t1(S, 4)
    t_bird = t0(S, 6)
    t_fly = t1(S, 6) - 0.2
    t_home = t0(S, 7) - 0.3
    def meteor_k(t): return 0.15 + 0.5 * smooth((t - t_m0) / (t_m1 - t_m0))
    def scene1(cv, t):
        v5.hell_creek(cv, t, seed=11, ground_y=780, dusk=0.95)
        v5.meteor(cv, t, meteor_k(t), 1850, 30, 300, 380)
        for k, (x, s_) in enumerate(((300, 0.3), (520, 0.26), (700, 0.28))):
            A5(cv, "edmonto", x, 790, s_, t, face=1)
        A5(cv, "trike", 1050, 795, 0.3, t, face=-1, look_up=1)
        canh.time_machine(cv, 1520, 820, 1.05, t, fly=ramp(t, t_fly, 1.2) * 2.5)
    S.scene = scene1
    S.do.place(S.start, x=860, face=1); S.xu.place(S.start, x=680, face=1)
    S.xu.act(t0(S, 0), 3.2, "lookup"); S.do.act(t0(S, 0), 3.2, "lookup")
    S.focus = (1200, 200)
    S.cam(S.start, 1.1, 1000, 480); S.cam(t0(S, 1), 1.0, W / 2, H / 2, 3.0)
    S.card(S.cue("mười cây số"), "RỘNG ~10 KM, LỚN HƠN NÚI EVEREST (~8,8 KM)", dur=4.2, col=ORANGE)
    S.xu.act(t0(S, 3), 2.6, "hug")
    S.extinct(S.cue("gần hết"), dur=4.6, n=4, gone=3, label="KHOẢNG 3/4 SỐ LOÀI BIẾN MẤT", kinds=["trex5", "trike", "ankylo", "con_ga"])
    S.big(S.cue("chim!", after=t_bird - 0.2), "CHIM = KHỦNG LONG CÒN SỐNG!", dur=3.0, col=(120, 220, 255))
    S.do.act(t_bird, 1.8, "cheer"); S.xu.act(t_bird + 0.2, 1.6, "excited")
    S.do.hide(t_fly, t_home); S.xu.hide(t_fly, t_home)
    S.sfx += [(t_fly, "warp", 0.8)]
    # --- về nhà: sân nhà, con gà
    def scene_home(cv, t):
        canh.scene_intro(cv, t, 0)
        canh.time_machine(cv, 1500, 760, 1.25, t)
        x = 1080 + 90 * math.sin(t * 0.5); pk = (t * 0.7) % 1
        con_vat.draw_animal(cv, "con_ga", x, 900, 1.0, t, face=-1 if math.cos(t * 0.5) > 0 else 1, walk=x / 60, stride=0.6,
                            peck=pk if pk < 0.3 else 0)
    S.shot(t_home, scene_home, "flash", sfx=False)
    S.sfx.append((t_home, "boing", 0.6))
    S.do.place(t_home, x=640, face=1); S.xu.place(t_home, x=420, face=1)
    S.xu.act(t0(S, 7), 2.2, "wave"); S.do.act(t0(S, 8), 3.0, "hips")
    S.focus = (1080, 860)


# ====================================================================== OUTRO
def outro(S):
    outro_quiz(S, "CON KHỦNG LONG NÀO CÓ CÁI CHÙY Ở ĐUÔI?",
               [("TRICERATOPS", "trike"), ("ANKYLOSAURUS", "ankylo"), ("ANZU", "anzu")])
