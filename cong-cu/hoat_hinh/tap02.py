"""Dàn cảnh TẬP 02 (khủng long 02): Sau khủng long là ai?
Mỗi đoạn: bối cảnh, con vật và chuyển động, chỉ đạo diễn xuất cho Đô & Xu, camera, thẻ số liệu, âm thanh.
Thời điểm lấy theo từ kích hoạt trong lời thoại (S.cue), nên đổi giọng đọc vẫn khớp.
"""
import math
import skia
from ve import *
import canh, con_vat
from canh import W, H, GY

A = con_vat.draw_animal


def track(keys):
    """keys [(t, x)] -> hàm x(t) và pha bước chân (theo quãng đường)."""
    keys = sorted(keys)
    def x_at(t):
        if t <= keys[0][0]: return keys[0][1]
        for (t0, a), (t1, b) in zip(keys, keys[1:]):
            if t < t1: return lerp(a, b, smooth((t - t0) / max(1e-3, t1 - t0)))
        return keys[-1][1]
    def moving(t):
        return abs(x_at(t + 0.05) - x_at(t - 0.05)) > 1.0
    return x_at, moving


def ramp(t, t0, dur=0.6):
    return smooth((t - t0) / dur) if t0 is not None else 0.0


def bank(cv, x0, y, c0=(120, 100, 70), c1=(90, 70, 50)):
    """Bờ đất dốc che mép nước."""
    p = skia.Path(); p.moveTo(-50, y - 20)
    p.lineTo(x0 - 60, y - 20); p.cubicTo(x0 + 40, y - 10, x0 + 40, y + 120, x0 - 20, H + 50); p.lineTo(-50, H + 50); p.close()
    cv.drawPath(p, lingrad((0, y), (0, H), c0, c1)); cv.drawPath(p, stroke(OUT, 5))


def build(ep):
    S = {s.id: s for s in ep.secs}
    for f in (intro, s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, outro):
        sid = f.__name__.upper()
        if sid in S: f(S[sid])


# ====================================================================== INTRO
def intro(S):
    S.year = "HÔM NAY"
    t_go = S.cue("xuất phát", d=-0.1)
    def scene(cv, t):
        canh.scene_intro(cv, t, 0)
        sh = ramp(t, S.L(6)["t0"], 0.4)
        canh.time_machine(cv, 1320, 760, 1.45, t, fly=ramp(t, t_go, 0.3), shake=sh * 0.8)
    S.scene = scene
    S.do.home, S.xu.home = 760, 470
    S.do.act(S.cue("xin chào"), 1.8, "wave")
    S.xu.act(S.cue("còn em"), 1.6, "wave")
    S.xu.act(S.cue("cỗ máy"), 1.8, "point", target=(1320, 650))
    S.do.act(S.cue("ba,"), 3.0, "cheer"); S.xu.act(S.cue("ba,"), 3.0, "excited")
    S.sfx.append((t_go, "boing", 0.6))
    S.focus = (1320, 640)
    S.cam(S.L(6)["t0"], 1.08, 1000, 560)
    # màn tựa đề đầu video
    def title(cv, t):
        if t > 3.6: return
        k = eback(t / 0.6) * (1 - smooth((t - 3.1) / 0.5))
        cv.save(); cv.translate(W / 2, 330); cv.scale(k, k)
        cv.drawPath(rrect(-760, -150, 760, 150, 50), fill((20, 140, 70), 235))
        cv.drawPath(rrect(-760, -150, 760, 150, 50), stroke((255, 255, 255), 10))
        text(cv, "SAU KHỦNG LONG LÀ AI?", 0, -10, 118, (255, 214, 0), outline=14, oc=(10, 60, 30))
        text(cv, "ĐÔ VÀ XU · TẬP 2", 0, 90, 60, (255, 255, 255), outline=8, oc=(10, 60, 30))
        cv.restore()
    S.over.append(title)


# ====================================================================== S01 thú nhỏ sống sót
def s01(S):
    S.year = "66 TRIỆU NĂM TRƯỚC"
    t_peek = S.cue("kìa", d=0.1)
    t_hide = S.cue("trốn")
    t_back = S.cue("tranh giành")
    S.ptr = 0; t_ch = S.cue("con chuột", after=t_peek)
    def scene(cv, t):
        canh.scene_tro_bui(cv, t, 0)
        con_vat.hang(cv)
    S.scene = scene
    def mouse(cv, t):
        pk = ramp(t, t_peek, 0.35) * (1 - ramp(t, t_hide + 0.3, 0.3)) + ramp(t, t_back, 0.4)
        hop = abs(math.sin(t * 5)) * 18 * ramp(t, t_ch, 0.3) * (1 - ramp(t, t_hide, 0.2)) if t > t_peek + 1 else 0
        cv.save(); cv.translate(1300, 905); cv.scale(-1.5 * -1, 1.5)
        con_vat.chuot(cv, t, peek=min(1, pk), hop=hop)
        cv.restore()
        cv.save(); cv.translate(1300, 905); cv.scale(1.5, 1.5); con_vat.hang(cv, front=True); cv.restore()
    S.mid.append(mouse)
    S.front.append(lambda cv, t: canh.particles(cv, t, "ash", 80))
    S.sfx.append((t_peek, "squeak", 0.7))
    S.do.act(t_peek - 0.6, 2.2, "point", target=(1300, 840))
    S.xu.act(S.cue("con chuột", after=t_peek) - 0.1, 1.6, "cheeks")
    S.focus = (1300, 840)
    S.cam(t_peek, 1.12, 1050, 640)
    S.cam(S.L(5)["t0"], 1.0, W / 2, H / 2)
    S.card(S.cue("năm mươi ký"), "NẶNG ~50 KG")
    S.big(S.cue("thời đại của"), "THỜI ĐẠI CỦA THÚ CÓ VÚ!")
    def dark(cv, t):   # trời tối thui lúc đầu, sáng dần
        a = 1 - ramp(t, S.L(3)["t0"], 2.0)
        cv.drawRect(skia.Rect(0, 0, W, H), fill((10, 8, 12), int(110 * a)))
    S.over.append(dark)


# ====================================================================== S02 Titanoboa
def s02(S):
    S.year = "60 TRIỆU NĂM TRƯỚC"
    t_rise = S.L(2)["t1"] - 0.3
    def scene(cv, t):
        canh.scene_dam_lay(cv, t, 0)
    S.scene = scene
    def snake(cv, t):
        r = ramp(t, t_rise, 0.9)
        A(cv, "titanoboa", 1180, 760, 1.3, t, face=-1, rise=r)
        canh.water(cv, 700, t, (70, 120, 100), 200, x0=640)
        # cá nhảy khi nói "ăn cá"
        tf = S._tfish
        if tf and 0 < t - tf < 1.2:
            u = (t - tf) / 1.2
            con_vat.ca_nho(cv, 1500 - 200 * u, 780 - 260 * math.sin(math.pi * u), 1.3, t)
        bank(cv, 700, 830)
    S._tfish = None
    S.mid.append(snake)
    S.front.append(lambda cv, t: [canh.reeds(cv, x, 940, 1.1, t, seed=x) for x in (1300, 1860)])
    S.do.home, S.xu.home = 520, 300
    S.do.gy = S.xu.gy = 835
    S.xu.act(S.cue("khúc gỗ"), 2.0, "point", target=(900, 740))
    S.sfx.append((t_rise + 0.2, "splash", 0.8)); S.sfx.append((t_rise + 0.5, "roar", 0.5))
    S.xu.walk(t_rise + 0.4, 230, 500)
    S.do.act(S.cue("titanoboa"), 2.2, "point", target=(900, 500))
    S.focus = (900, 500)
    t13 = S.cue("mười ba mét")
    S.measure(t13, 700, 1900, 650, "~13 MÉT", 3.4)
    S.big(S.cue("một tấn"), "NẶNG HƠN 1 TẤN!")
    S.card(S.cue("xe buýt"), "DÀI HƠN 1 XE BUÝT", "bus")
    S.card(S.cue("hông"), "THÂN TO NGANG HÔNG NGƯỜI LỚN")
    S._tfish = S.cue("ăn cá", d=-0.2)
    S.sfx.append((S._tfish + 0.9, "splash", 0.5))
    S.xu.act(S.cue("phù"), 1.2, "laugh")
    S.cam(t_rise, 1.06, 1000, 520)


# ====================================================================== S03 ngựa bình minh
def s03(S):
    S.year = "55 TRIỆU NĂM TRƯỚC"
    t_leave = S.L(-1)["t1"] - 2.5
    hx, hmov = track([(S.start, 2150), (S.t0 + 0.4, 1250), (S.cue("tổ tiên"), 1250), (S.cue("bình minh") + 1.5, 1180), (t_leave, 1180), (t_leave + 3, 2300)])
    S.ptr = 0
    S.scene = lambda cv, t: canh.scene_rung(cv, t, 0)
    def horse(cv, t):
        x = hx(t); mv = hmov(t)
        face = -1 if hx(t + 0.05) <= hx(t - 0.05) else 1
        A(cv, "eohippus", x, GY - 10, 1.7, t, face=face, walk=x / 140, stride=1.0 if mv else 0.0)
    S.mid.append(horse)
    S.xu.act(S.cue("dễ thương"), 1.8, "point", target=(1250, 760))
    S.stamp(S.cue("sai rồi"), "SAI RỒI!")
    S.do.act(S.cue("tổ tiên"), 2.2, "point", target=(1250, 760))
    S.focus = (1250, 740)
    S.big(S.cue("bình minh"), "EOHIPPUS = NGỰA BÌNH MINH")
    S.card(S.cue("con cáo"), "CHỈ CAO CỠ CON CÁO")
    S.card(S.cue("bốn ngón"), "CHÂN TRƯỚC 4 NGÓN · CHÂN SAU 3 NGÓN", dur=4.0)
    S.xu.act(S.cue("đóng móng"), 1.4, "laugh")
    S.card(S.cue("một cái móng"), "NGÓN CHÂN GOM THÀNH 1 MÓNG", dur=3.0)
    S.cam(S.cue("chân trước", after=S.t0), 1.25, 1250, 700)
    S.cam(S.cue("đóng móng"), 1.0, W / 2, H / 2)


# ====================================================================== S04 cá voi có chân
def s04(S):
    S.year = "50 TRIỆU NĂM TRƯỚC"
    t_wade = S.cue("lội xuống")
    px, pmov = track([(S.start, 2100), (S.t0 + 1.0, 1150), (t_wade, 1150), (t_wade + 2.5, 1480), (S.L(-1)["t0"], 1480)])
    S.ptr = 0
    def scene(cv, t):
        canh.scene_bo_song(cv, t, 0)
    S.scene = scene
    def paki(cv, t):
        x = px(t)
        wet = ramp(t, t_wade + 1.5, 1.0)
        A(cv, "pakicetus", x, GY - 20 + wet * 50, 1.7, t, walk=x / 130, stride=1.0 if pmov(t) else 0.0)
        canh.water(cv, 820, t, (60, 150, 190), 200, x0=1080)
        bank(cv, 1150, 790, (200, 180, 130), (170, 150, 100))
    S.mid.append(paki)
    t_whale = S.cue("là cá voi")
    t_xray = S.cue("xương hông")
    t_lung = S.cue("thở bằng phổi")
    def bubble(cv, t):
        if t < t_whale: return
        k = eback((t - t_whale) / 0.5) * (1 - smooth((t - S.L(-1)["t1"]) / 0.4))
        if k <= 0.01: return
        cv.save(); cv.translate(1380, 330); cv.scale(k, k)
        for j, (bx, by, r) in enumerate(((-330, 200, 16), (-280, 160, 24))):
            cv.drawPath(oval(bx, by, r, r), fill((255, 255, 255))); cv.drawPath(oval(bx, by, r, r), stroke(OUT, 4))
        b = skia.Path(); b.addOval(skia.Rect(-330, -190, 330, 150))
        cv.drawPath(b, fill((230, 248, 255))); cv.drawPath(b, stroke(OUT, 6))
        cv.save(); cv.clipPath(b, doAntiAlias=True)
        con_vat.ca_voi(cv, t, xray=ramp(t, t_xray, 0.5))
        if t > t_lung:
            for j in range(3):
                u = ((t - t_lung) * 1.2 + j * 0.3) % 1
                cv.drawPath(oval(-150 + 20 * (j - 1) * u, -90 - 120 * u, 14 * (1 - u) + 4, 14 * (1 - u) + 4), fill((150, 210, 255), int(230 * (1 - u))))
        cv.restore(); cv.restore()
    S.over.append(bubble)
    S.do.act(S.cue("câu đố"), 2.0, "excited")
    S.do.act(S.cue("pakicetus"), 2.4, "point", target=(1150, 760))
    S.focus = (1150, 760)
    S.sfx.append((t_wade + 1.6, "splash", 0.7))
    S.card(S.cue("năm mươi triệu"), "PAKICETUS · ~50 TRIỆU NĂM TRƯỚC")
    S.big(S.cue("biến thành vây"), "CHÂN TRƯỚC THÀNH VÂY")
    S.stamp(t_xray + 0.3, "XƯƠNG HÔNG!", (240, 130, 20))
    S.big(S.cue("thú có vú"), "CÁ VOI = THÚ CÓ VÚ")
    S.xu.act(S.L(-1)["t1"], 1.3, "laugh")


# ====================================================================== S05 Paraceratherium
def s05(S):
    S.year = "30 TRIỆU NĂM TRƯỚC"
    S.free_cam = True
    t_up = S.cue("nhìn lên", d=0.1)
    t_out = S.cue("to dữ vậy") + 0.6
    S.do.home, S.xu.home, S.do.s, S.xu.s = 430, 300, 0.55, 0.55
    S.do.gy = S.xu.gy = 960
    def scene(cv, t):
        cv.drawRect(skia.Rect(-3000, -3000, 5000, 3000), lingrad((0, -1200), (0, 1080), (110, 170, 230), (250, 230, 190)))
        canh.sun(cv, 1700, -500, 90)
        for ox in (-W, 0, W):
            cv.save(); cv.translate(ox, 0)
            canh.hills(cv, 760, 60, (200, 180, 130), 1, ox, 1.0)
            cv.drawRect(skia.Rect(-60, 900, W + 60, 3000), fill((200, 170, 110)))
            canh.ground(cv, 960, (210, 180, 120), (180, 150, 90))
            cv.restore()
        cv.drawRect(skia.Rect(-3000, 1070, 5000, 3000), fill((180, 150, 90)))
    S.scene = scene
    def giant(cv, t):
        ch = 1.0 if t > S.t0 - 1 else 0
        con_vat.cay_dau_bang(cv, 760, 970, 2.3, t, eaten=ramp(t, S.t0, 6.0))
        A(cv, "paracera", 1350, 970, 1.0, t, chew=ch)
        for k in range(10): canh.grass(cv, -300 + k * 300, 1000 + (k * 41) % 50, 1.2, t, (170, 160, 80), seed=k)
    S.mid.append(giant)
    S.xu.act(S.cue("ngọn cây"), 2.0, "point", target=(800, 100))
    S.do.act(t_up - 0.2, 2.5, "point", target=(1000, -200))
    S.xu.act(S.cue("trời ơi"), 1.8, "cheeks")
    for a in (S.do, S.xu): a.act(t_up + 0.8, 2.6, "lookup", soft=True)
    S.focus = (980, -150)
    S.cam(S.start, 1.0, W / 2, 560)
    S.cam(t_up, 1.0, 1000, -150)
    S.cam(t_out, 0.52, 1150, 330)
    S.cam(S.cue("họ hàng của con voi"), 0.7, 1000, 520)
    S.cam(S.L(-1)["t0"], 0.6, 1050, 400)
    t_vai = S.cue("tới vai")
    S.measure(t_vai + 0.5, 970, 430, 1700, "~5 MÉT", 3.5, vertical=True)
    S.card(S.cue("mười lăm tấn"), "~15 TẤN = 2–3 CON VOI", "voi", n=3, dur=3.8)
    S.stamp(S.cue("không có sừng"), "KHÔNG CÓ SỪNG")
    S.big(S.cue("tê giác"), "HỌ HÀNG TÊ GIÁC 🦏".replace(" 🦏", ""))
    S.xu.act(S.L(-1)["t0"], 2.5, "shrug")
    S.sfx.append((t_up + 0.3, "whoosh", 0.5))


# ====================================================================== S06 chim khủng bố
def s06(S):
    S.year = "15 TRIỆU NĂM TRƯỚC"
    S.do.home, S.xu.home, S.do.s, S.xu.s = 560, 380, 0.62, 0.62
    t_in = S.L(0)["t0"] + 1.0
    t_run = S.cue("chạy thôi")
    bx, bmov = track([(S.start, 2300), (t_in, 2300), (S.L(2)["t0"] + 1.5, 1300), (S.L(-1)["t1"] + 0.2, 1300)])
    S.ptr = 0
    S.scene = lambda cv, t: canh.scene_dong_co(cv, t, 0)
    def bird(cv, t):
        x = bx(t)
        op = max(0, math.sin(t * 2.5)) if t > S.L(2)["t0"] else 0
        A(cv, "chim_khung_bo", x, GY, 1.15, t, walk=x / 260, stride=1.0 if bmov(t) else 0.0, open_=op)
    S.mid.append(bird)
    S.sfx.append((S.L(2)["t0"] + 0.5, "roar", 0.6))
    S.do.act(S.L(0)["t0"], 2.5, "whisper")
    S.do.act(S.cue("cao khoảng"), 2.2, "point", target=(1250, 300))
    S.focus = (1200, 320)
    S.measure(S.cue("ba mét"), GY - 5, GY - 690, 1580, "~3 MÉT", 3.6, vertical=True)
    S.card(S.cue("cái rìu"), "MỎ TO NHƯ CÁI RÌU", dur=3.0)
    # Xu chạy vòng vòng
    S.xu.act(t_run - 0.1, 3.2, "panic")
    S.xu.walk(t_run, 90, 700); S.xu.walk(t_run + 0.6, 700, 700); S.xu.walk(t_run + 1.6, 380, 700)
    S.sfx.append((t_run, "boing", 0.5))
    S.stamp(S.cue("chim khủng bố", after=t_run), "CHIM KHỦNG BỐ")
    S.big(S.cue("quay trở lại"), "CHIM = KHỦNG LONG!")
    S.do.act(S.L(-1)["t1"], 1.3, "laugh")


# ====================================================================== S07 Megalodon
def s07(S):
    S.year = "10 TRIỆU NĂM TRƯỚC"
    WX, WY, WR = 1250, 450, 400
    t_shadow = S.L(2)["t0"]
    t_meg = S.cue("megalodon")
    mx, _ = track([(S.start, 2600), (t_shadow, 2200), (t_meg, 1290), (S.L(-3)["t0"], 1220), (S.L(-1)["t0"], 1150), (S.L(-1)["t1"] + 2, -400)])
    S.ptr = 0
    S.do.home, S.xu.home = 520, 290
    S.do.gy = S.xu.gy = 960
    def scene(cv, t):
        cv.save()
        clip = skia.Path(); clip.addCircle(WX, WY, WR + 12); cv.clipPath(clip, doAntiAlias=True)
        canh.sea(cv, t)
        for k in range(9):
            fx_ = (k * 210 - t * 60 * (1 + k % 3 * 0.3)) % 1800 + 300
            con_vat.ca_nho(cv, fx_, 200 + k * 70, 0.9, t, (250, 200, 60) if k % 2 else (120, 220, 230))
        dark = 1 - ramp(t, t_meg - 0.4, 0.8)
        s_ = lerp(0.55, 0.95, ramp(t, t_meg - 0.5, 1.0))
        op = max(0, math.sin((t - t_meg) * 1.6)) if t > t_meg else 0
        cv.save(); cv.translate(mx(t), WY + 40 + 20 * math.sin(t)); cv.scale(s_, s_)
        con_vat.megalodon(cv, t, open_=op)
        if dark > 0:
            cv.drawRect(skia.Rect(-600, -400, 700, 400), fill((8, 24, 50), int(200 * dark)))
        cv.restore()
        canh.particles(cv, t, "bubble", 40)
        cv.restore()
        canh.cabin(cv, t, (WX, WY, WR))
    S.scene = scene
    S.xu.act(S.L(0)["t0"], 2.0, "excited")
    S.do.act(S.cue("cửa sổ"), 2.0, "point", target=(WX, WY))
    S.xu.act(t_shadow, 3.0, "scared")
    S.do.act(t_meg, 2.0, "point", target=(WX, WY + 60))
    S.xu.act(t_meg + 0.2, 1.6, "cheeks")
    S.sfx.append((t_meg + 0.3, "roar", 0.7))
    S.focus = (WX, WY)
    S.big(S.cue("mười lăm tới"), "DÀI ~15–20 MÉT!")
    S.card(S.cue("bàn tay"), "RĂNG ~18 CM ≈ BÀN TAY", "rang", dur=3.8)
    S.card(S.cue("sụn"), "XƯƠNG SỤN: KHÓ THÀNH HÓA THẠCH", dur=3.4)
    S.do.act(S.L(-1)["t1"], 1.3, "laugh")


# ====================================================================== S08 Kỷ Băng Hà
def s08(S):
    S.year = "20.000 NĂM TRƯỚC"
    S.do.home, S.xu.home, S.do.s, S.xu.s = 520, 330, 0.66, 0.66
    t_m = S.cue("voi ma mút lông xoăn") - 1.5
    mx, mmov = track([(S.start, 2400), (t_m, 2400), (t_m + 4, 1330), (S.L(-2)["t0"], 1330), (S.L(-1)["t1"] + 3, 2600)])
    S.ptr = 0
    def scene(cv, t):
        canh.scene_bang_ha(cv, t, 0)
        for k, (x0, y, s_) in enumerate(((2200, 800, 0.32), (2500, 810, 0.28))):
            x = x0 - (t - S.start) * 22
            if x > -300: A(cv, "ma_mut", x, y, s_, t, walk=x / 160, stride=1.0)
    S.scene = scene
    def mam(cv, t):
        x = mx(t)
        A(cv, "ma_mut", x, GY + 10, 0.92, t, walk=x / 200, stride=1.0 if mmov(t) else 0.0, face=-1 if x <= mx(t - 0.1) + 0.5 else 1)
    S.mid.append(mam)
    S.front.append(lambda cv, t: canh.particles(cv, t, "snow", 110, seed=3))
    S.xu.act(S.L(0)["t0"], 0.9, "sneeze")
    S.xu.act(S.L(0)["t0"] + 0.9, 200, "cold", soft=True)
    S.do.act(S.cue("có chứ"), 2.4, "point", target=(1250, 560))
    S.focus = (1250, 560)
    S.big(S.cue("hai, ba cây"), "BĂNG DÀY TỚI 2–3 KM!")
    S.measure(S.cue("ba mét"), GY, GY - 470, 1700, "~3 MÉT", 3.4, vertical=True)
    S.card(S.cue("bốn mét"), "NGÀ DÀI TỚI ~4 MÉT", dur=3.0)
    S.card(S.cue("mất hơi ấm"), "TAI NHỎ = ĐỠ LẠNH")
    S.card(S.cue("kim tự tháp"), "~4.000 NĂM TRƯỚC VẪN CÒN MA MÚT", "kim_tu_thap", dur=4.2)
    S.do.act(S.cue("mũ len") + 0.6, 1.3, "laugh")
    S.sfx.append((t_m + 2.5, "roar", 0.4))


# ====================================================================== S09 hổ răng kiếm & bạn bè
def s09(S):
    S.year = "20.000 NĂM TRƯỚC"
    S.do.home, S.xu.home, S.do.s, S.xu.s = 560, 400, 0.7, 0.7
    t_hide_end = S.cue("giả danh") + 1.0
    t_jaw = S.cue("con dao")
    t_sloth = S.cue("con gì to")
    t_gly = S.cue("glyptodon")
    cx_, cmov = track([(S.start, 1350), (t_hide_end - 1.5, 1350), (t_hide_end + 2.5, 2500)])
    gx, gmov = track([(S.start, 2400), (t_gly - 1.6, 2400), (t_gly + 1.5, 1500), (S.L(-1)["t1"] + 2, 1400)])
    S.ptr = 0
    def scene(cv, t):
        canh.scene_bang_ha(cv, t, 0)
        if t > t_sloth - 1.5:
            k = ramp(t, t_sloth - 1.5, 0.8)
            canh_y = 420
            A(cv, "luoi_dat", 1650, GY - 40, 0.72 * k, t, pull=1.0)
            con_vat.canh_cay(cv, 1500, canh_y - 30 * math.sin(t * 2.2), 1900, canh_y - 80, t)
    S.scene = scene
    def cats(cv, t):
        x = cx_(t)
        jaw = max(0, math.sin((t - t_jaw) * 2.2)) if t_jaw < t < t_jaw + 5 else 0
        A(cv, "smilodon", x, GY - 10, 0.95, t, walk=x / 150, stride=1.0 if cmov(t) else 0.0, jaw=jaw,
          crouch=0.6 if t < t_jaw else 0.0, face=1 if cmov(t) else -1)
        if t > t_gly - 2:
            g = gx(t); A(cv, "glyptodon", g, GY + 20, 0.85, t, walk=g / 100, stride=1.0 if gmov(t) else 0.0)
    S.mid.append(cats)
    def rock_front(cv, t):
        canh.rock(cv, 600, GY + 20, 1.9, (140, 140, 150), snow=True)
    S.front.append(rock_front)
    for a in (S.do, S.xu): a.act(S.start, t_hide_end - S.start, "hide", soft=True)
    S.do.act(S.L(0)["t0"], S.L(0)["t1"] - S.L(0)["t0"], "whisper")
    S.sfx.append((t_jaw + 0.2, "roar", 0.8))
    S.xu.act(S.cue("hổ răng kiếm"), 1.5, "cheeks")
    S.focus = (1250, 700)
    S.card(S.cue("bút chì"), "RĂNG NANH ≈ 1 CÂY BÚT CHÌ", "but_chi", dur=3.6)
    S.card(S.cue("sư tử"), "HÁ MIỆNG RỘNG HƠN SƯ TỬ NHIỀU", dur=3.0)
    S.stamp(S.cue("không phải"), "KHÔNG PHẢI HỔ!")
    S.xu.act(t_sloth, 2.0, "point", target=(1650, 500))
    S.card(S.cue("cỡ con voi"), "TO CỠ CON VOI", "voi", dur=3.0)
    S.do.act(t_gly, 2.0, "point", target=(1500, 760))
    S.card(S.cue("ô tô"), "MAI TO BẰNG Ô TÔ NHỎ", "o_to", dur=3.6)
    S.do.act(S.L(-1)["t1"], 1.3, "laugh")
    S.cam(t_sloth - 0.5, 1.05, 1100, 520)


# ====================================================================== S10 con người
def s10(S):
    S.year = "17.000 NĂM TRƯỚC"
    t_mouse = S.L(-2)["t0"]
    def scene(cv, t):
        canh.scene_hang(cv, t, 0)
        canh.campfire(cv, 1250, GY - 30, t, 1.5)
    S.scene = scene
    def mouse(cv, t):
        if t < t_mouse: return
        cv.save(); cv.translate(1650, GY - 20); cv.scale(1.1, 1.1)
        con_vat.hang(cv); con_vat.chuot(cv, t, peek=ramp(t, t_mouse + 0.4, 0.4)); con_vat.hang(cv, front=True)
        cv.restore()
    S.mid.append(mouse)
    S.front.append(lambda cv, t: canh.particles(cv, t, "ember", 40, seed=5))
    S.do.act(S.cue("con người"), 2.0, "point", target=(1250, 760))
    S.xu.act(S.cue("trên vách"), 2.4, "point", target=(500, 360))
    S.focus = (800, 400)
    S.card(S.cue("ba trăm nghìn"), "LOÀI NGƯỜI: ~300.000 NĂM")
    S.card(S.cue("lascaux"), "HANG LASCAUX (PHÁP) · ~17.000 NĂM", dur=3.8)
    S.do.act(S.L(-5)["t1"], 1.2, "laugh")
    S.xu.act(S.L(-4)["t1"], 1.2, "laugh")
    S.big(S.cue("cũng là thú có vú"), "CON NGƯỜI CŨNG LÀ THÚ CÓ VÚ!")
    S.xu.act(t_mouse, 2.0, "point", target=(1650, 860))
    S.sfx.append((t_mouse + 0.4, "squeak", 0.6))
    S.do.act(S.L(-1)["t0"], 1.6, "cheer")


# ====================================================================== OUTRO
def outro(S):
    S.year = "HÔM NAY"
    t_bye = S.cue("tạm biệt")
    def scene(cv, t):
        canh.scene_intro(cv, t, 0)
        canh.time_machine(cv, 1500, 760, 1.25, t)
        for k in range(4):
            u = ((t - S.start) * 0.4 + k * 0.25) % 1
            cv.drawPath(oval(1500 + 60 * (k - 1.5) + 40 * u, 880 - 160 * u, 40 + 40 * u, 40 + 40 * u), fill((255, 255, 255), int(150 * (1 - u) * (1 - ramp(t, S.start + 4, 2)))))
        x = 1080 + 120 * math.sin(t * 0.4)
        pk = (t * 0.7) % 1
        A(cv, "con_ga", x, 900, 1.0, t, face=-1 if math.cos(t * 0.4) > 0 else 1, walk=x / 60, stride=0.6,
          peck=pk if pk < 0.3 else 0)
    S.scene = scene
    S.xu.act(S.cue("con ngựa"), 2.0, "excited")
    S.card(S.cue("đăng ký"), "ĐĂNG KÝ KHÁM PHÁ VUI", dur=3.6, col=(220, 40, 40))
    for a in (S.do, S.xu): a.act(t_bye, 8, "wave")
    def end(cv, t):
        if t < S.t1 + 0.5: return
        k = eback((t - S.t1 - 0.5) / 0.5)
        cv.save(); cv.translate(W / 2, 300); cv.scale(k, k)
        text(cv, "HẸN GẶP LẠI TẬP SAU!", 0, 0, 100, (255, 214, 0), outline=16, oc=(10, 60, 30))
        cv.restore()
    S.over.append(end)
