"""Đạo diễn diễn xuất cho Đô & Xu: từ lời thoại (ai nói, ngữ điệu gì, lúc nào) + chỉ đạo trong dàn cảnh
-> tư thế từng khung hình (dùng với nhan_vat.draw).

Quy tắc tự động:
- Người nói: miệng nhép theo âm lượng thật; động tác theo ngữ điệu
  (thường: giơ tay giải thích | ! hào hứng, nhảy lên | ~ tỉnh bơ chống nạnh, mắt lim dim |
   ? nghiêng đầu suy nghĩ | # khom người, che miệng thì thầm | ^ giật mình ôm má, nhảy dựng).
- Người nghe: quay mặt, đưa mắt về phía người nói; sau câu chốt (~) của người kia thì cười ngặt nghẽo.
- Chỉ đạo riêng trong dàn cảnh (theo từ kích hoạt): chỉ tay vào con vật, đi tới, nấp, chạy, run vì lạnh...
"""
import math
from ve import lerp, smooth, clamp, noise
from nhan_vat import DIM, pose0

NUMS = ("x", "y", "lean", "hop", "squash", "crouch", "head_tilt", "turn", "stride", "shiver")


def gesture_pose(who, g, t, amp=0.0, target=None, k=0):
    """Tư thế cho một động tác (tọa độ cục bộ, nhìn sang phải). target: điểm cục bộ để chỉ tay."""
    d = DIM[who]; p = pose0(who); hy = d["hy"]; sx, sy = d["sh_x"], d["sh_y"]
    reach = d["l1"] + d["l2"]
    rest_r = (sx + reach * 0.2, sy + reach * 1.0, "open"); rest_l = (-rest_r[0], rest_r[1], "open")
    w = math.sin(t * 2.2 + k)        # dao động chậm cho tay đỡ "đơ"
    if g == "idle":
        p["hands"] = {"r": (rest_r[0] + 2 * w, rest_r[1], "open"), "l": (rest_l[0] - 2 * w, rest_l[1], "open")}
    elif g == "explain":
        beat = math.sin(t * 9) * amp
        side = "r" if k % 2 == 0 else "l"; sg = 1 if side == "r" else -1
        h = (sg * (sx + 58 + 8 * w), sy + 30 - 26 * amp - 10 * beat, "palm")
        p["hands"] = {"r": h if side == "r" else rest_r, "l": h if side == "l" else rest_l}
        p["head_tilt"] = 3 * beat
    elif g == "explain2":    # hai tay mở rộng
        beat = math.sin(t * 8) * amp
        p["hands"] = {"r": (sx + 62, sy + 20 - 16 * beat, "palm"), "l": (-sx - 62, sy + 20 + 10 * beat, "palm")}
        p["brows"] = "up"
    elif g == "excited":
        b = abs(math.sin(t * 7))
        p["hands"] = {"r": (sx + 46, sy - 95 - 14 * b, "open"), "l": (-sx - 46, sy - 95 - 14 * b, "open")}
        p["brows"] = "up"; p["hop"] = 10 * b * (0.6 + 0.4 * amp)
    elif g == "point":
        tx, ty = target if target else (500, sy - 60)
        dx, dy = tx - sx, ty - sy; L = math.hypot(dx, dy) or 1
        dx, dy = (dx, dy) if dx > -20 else (abs(dx) + 40, dy)
        L = math.hypot(dx, dy) or 1
        p["hands"] = {"r": (sx + dx / L * reach * 0.98, sy + dy / L * reach * 0.98, "point"), "l": (-sx - 6, sy + 92, "fist")}
        p["lean"] = 4; p["brows"] = "up"; p["look"] = (1, clamp(dy / L * 1.5, -1, 1))
    elif g == "wave":
        p["hands"] = {"r": (sx + 52 + 16 * math.sin(t * 13), hy - 20, "open"), "l": rest_l}
        p["brows"] = "up"; p["mshape"] = "grin"
    elif g == "cheer":
        b = abs(math.sin(t * 8))
        p["hands"] = {"r": (sx + 30, hy - 60 - 8 * b, "fist"), "l": (-sx - 30, hy - 60 - 8 * b, "fist")}
        p["hop"] = 22 * b; p["brows"] = "up"; p["eyes"] = "happy"; p["mshape"] = "grin"
    elif g == "cheeks":     # giật mình ôm má
        p["hands"] = {"r": (d["hr"] * 0.62, hy + 48, "open"), "l": (-d["hr"] * 0.62, hy + 48, "open")}
        p["eyes"] = "wide"; p["brows"] = "up"; p["mshape"] = "o"; p["lean"] = -5
    elif g == "think":
        p["hands"] = {"r": (14, hy + 82, "fist"), "l": (-20, sy + 62, "open")}
        p["head_tilt"] = 9; p["look"] = (0.6, -0.8); p["brows"] = "up"
    elif g == "shrug":
        p["hands"] = {"r": (sx + 62, sy + 2, "palm"), "l": (-sx - 62, sy + 2, "palm")}
        p["head_tilt"] = -7; p["brows"] = "up"
    elif g == "hips":       # chống nạnh, tỉnh bơ
        p["hands"] = {"r": (sx + 6, d["hip"] - 8, "fist"), "l": (-sx - 6, d["hip"] - 8, "fist")}
        p["eyes"] = "half"; p["brows"] = "flat"; p["mshape"] = "flat"; p["head_tilt"] = -4
    elif g == "cold":
        p["hands"] = {"r": (-sx + 4, sy + 26, "open"), "l": (sx - 4, sy + 30, "open")}
        p["shiver"] = 1; p["crouch"] = 0.15; p["brows"] = "worried"; p["mshape"] = "frown"
    elif g == "whisper":
        p["hands"] = {"r": (40, hy + 66, "open"), "l": rest_l}
        p["crouch"] = 0.28; p["lean"] = 6; p["brows"] = "worried"; p["look"] = (math.sin(t * 2.5), 0.2)
    elif g == "scared":
        p["hands"] = {"r": (24, sy + 6, "fist"), "l": (-24, sy + 6, "fist")}
        p["crouch"] = 0.3; p["lean"] = -7; p["eyes"] = "wide"; p["brows"] = "worried"; p["mshape"] = "frown"; p["shiver"] = 0.6
    elif g == "laugh":
        sh = math.sin(t * 22)
        p["hands"] = {"r": (18, sy + 68, "open"), "l": (-sx - 20, sy + 70, "open")}
        p["eyes"] = "happy"; p["mshape"] = "grin"; p["mouth"] = 0.55 + 0.25 * sh; p["lean"] = -6 + 2 * sh; p["hop"] = 3 * abs(sh)
    elif g == "panic":      # chạy loạn xạ, tay quơ
        a = math.sin(t * 16)
        p["hands"] = {"r": (sx + 30 + 16 * a, hy - 40, "open"), "l": (-sx - 30 + 16 * a, hy - 40 - 20 * a, "open")}
        p["eyes"] = "wide"; p["mshape"] = "o"; p["brows"] = "up"; p["mouth"] = 0.6
    elif g == "hide":
        p["hands"] = {"r": (30, sy + 40, "fist"), "l": (-30, sy + 40, "fist")}
        p["crouch"] = 0.75; p["brows"] = "worried"; p["eyes"] = "wide"
    elif g == "lookup":
        p["hands"] = {"r": rest_r, "l": rest_l}; p["head_tilt"] = -10; p["look"] = (0.4, -1); p["eyes"] = "wide"
        p["lean"] = -6; p["mshape"] = "o"; p["brows"] = "up"
    elif g == "nod":
        p["head_tilt"] = 5 * math.sin(t * 9)
    elif g == "run":        # chạy hết tốc lực: tay đánh mạnh, người đổ về trước
        sw = math.sin(t * 2 * math.pi * 3.2)
        p["hands"] = {"r": (sx + 14 + 44 * sw, sy + 64 - 30 * abs(sw), "fist"), "l": (-sx - 14 + 44 * sw, sy + 64 - 30 * abs(sw), "fist")}
        p["lean"] = 13; p["eyes"] = "wide"; p["brows"] = "worried"; p["mshape"] = "o"; p["mouth"] = 0.35
    elif g == "duck":       # cúi rạp, hai tay ôm đầu
        p["hands"] = {"r": (22, hy - 30, "open"), "l": (-22, hy - 30, "open")}
        p["crouch"] = 0.95; p["eyes"] = "closed"; p["brows"] = "worried"; p["mshape"] = "frown"; p["shiver"] = 0.4
    elif g == "crawl":      # bò/lom khom nhẹ nhàng
        p["hands"] = {"r": (sx + 40, sy + 120, "open"), "l": (-sx + 30, sy + 120, "open")}
        p["crouch"] = 0.8; p["lean"] = 18; p["brows"] = "worried"; p["look"] = (1, 0.4)
    elif g == "give":       # chìa tay đưa đồ
        p["hands"] = {"r": (sx + 80, sy + 30, "palm"), "l": (sx + 60, sy + 40, "palm")}
        p["lean"] = 8; p["brows"] = "up"; p["mshape"] = "smile"
    elif g == "hug":        # ôm nhau / nắm tay sợ hãi
        p["hands"] = {"r": (sx + 60, sy + 40, "open"), "l": (sx + 40, sy + 60, "open")}
        p["crouch"] = 0.2; p["eyes"] = "wide"; p["brows"] = "worried"; p["shiver"] = 0.5
    elif g == "sneeze":
        p["hands"] = {"r": (24, hy + 62, "open"), "l": rest_l}; p["eyes"] = "closed"; p["lean"] = 10; p["shiver"] = 0.5
    return p


def blend(p0, p1, w):
    if w <= 0: return p0
    if w >= 1: return p1
    q = dict(p1 if w > 0.5 else p0)
    for k in NUMS:
        q[k] = lerp(p0.get(k, 0), p1.get(k, 0), w)
    q["look"] = (lerp(p0["look"][0], p1["look"][0], w), lerp(p0["look"][1], p1["look"][1], w))
    q["hands"] = {}
    for s in ("r", "l"):
        a, b = p0["hands"][s], p1["hands"][s]
        q["hands"][s] = (lerp(a[0], b[0], w), lerp(a[1], b[1], w), b[2] if w > 0.5 else a[2])
    return q


TONE_G = {"": ("explain", 0), "!": ("excited", 0), "~": ("hips", 0), "?": ("think", 0), "#": ("whisper", 0), "^": ("cheeks", 0)}


class Actor:
    """Một nhân vật trong một đoạn (section)."""

    def __init__(self, who, home_x, ground_y, s, face=1):
        self.who, self.home, self.gy, self.s, self.face0 = who, home_x, ground_y, s, face
        self.acts = []      # (t0, t1, gesture, target_world | None, extra)
        self.moves = []     # (t0, t1, x0, x1, kind)  kind: walk | run | sneak | place
        self.faces = []     # (t, face)
        self.gys, self.sizes = [], []   # (t, ground_y), (t, scale): đổi theo cảnh quay
        self.jumps = []     # (t0, dur, height)
        self.hides = []     # (t0, t1): không vẽ (ra khỏi khung)

    def act(self, t0, dur, g, target=None, **kw):
        self.acts.append((t0, t0 + dur, g, target, kw))

    def walk(self, t0, x1, speed=260, kind="walk"):
        x0 = self.x_at(t0)
        self.moves.append((t0, t0 + max(0.05, abs(x1 - x0) / speed), x0, x1, kind)); self.moves.sort(key=lambda m: m[0])
        return self.moves[-1][1] if self.moves[-1][0] == t0 else t0 + abs(x1 - x0) / speed

    def run(self, t0, x1, speed=720):
        """Chạy hết tốc lực tới x1. Trả về lúc tới nơi."""
        x0 = self.x_at(t0); t1 = t0 + max(0.05, abs(x1 - x0) / speed)
        self.moves.append((t0, t1, x0, x1, "run")); self.moves.sort(key=lambda m: m[0]); return t1

    def sneak(self, t0, x1, speed=140):
        x0 = self.x_at(t0); t1 = t0 + max(0.05, abs(x1 - x0) / speed)
        self.moves.append((t0, t1, x0, x1, "sneak")); self.moves.sort(key=lambda m: m[0]); return t1

    def place(self, t, x=None, gy=None, s=None, face=None):
        """Đặt ngay vào vị trí mới (dùng khi đổi cảnh quay)."""
        if x is not None: self.moves.append((t, t + 1e-4, x, x, "place")); self.moves.sort(key=lambda m: m[0])
        if gy is not None: self.gys.append((t, gy)); self.gys.sort()
        if s is not None: self.sizes.append((t, s)); self.sizes.sort()
        if face is not None: self.faces.append((t, face)); self.faces.sort()

    def jump(self, t0, h=110, dur=0.55):
        self.jumps.append((t0, dur, h))

    def hide(self, t0, t1):
        self.hides.append((t0, t1))

    def hidden(self, t):
        return any(a <= t < b for a, b in self.hides)

    def gy_at(self, t):
        y = self.gy
        for tt, v in self.gys:
            if t >= tt: y = v
        return y

    def s_at(self, t):
        s = self.s
        for tt, v in self.sizes:
            if t >= tt: s = v
        return s

    def jump_at(self, t):
        for t0, dur, h in self.jumps:
            u = (t - t0) / dur
            if 0 <= u <= 1: return h * 4 * u * (1 - u), u
        return 0.0, None

    def x_at(self, t):
        x = self.home
        for t0, t1, a, b, kind in self.moves:
            if t >= t1: x = b
            elif t >= t0:
                u = (t - t0) / (t1 - t0)
                return lerp(a, b, u if kind == "run" else smooth(u))
        return x

    def moving(self, t):
        for t0, t1, a, b, kind in self.moves:
            if t0 <= t < t1 and kind != "place" and a != b: return (1 if b > a else -1), (t - t0), kind
        return 0, 0, None


def _bare(w):
    import unicodedata
    w = w.lower().replace("đ", "d")
    return "".join(ch for ch in unicodedata.normalize("NFD", w) if unicodedata.category(ch) != "Mn")


def _viseme(word):
    """Hình miệng theo nguyên âm chính của chữ: o/u -> tròn, i/e/y -> dẹt cười, a -> mở."""
    import re as _re
    b = _bare(word); m = _re.search(r"[aeiouy]+", b)
    if not m: return None
    v = m.group(0)
    if v[0] in "ou" or v in ("uo", "ua"): return "o"
    if v[0] in "iey": return "wide"
    return "open"


class Director:
    def __init__(self, lines, level_fn, fps=30, names=()):
        self.lines = lines          # timeline lines (t0, t1, who, tone, words)
        self.level = level_fn       # level(t) -> 0..1 âm lượng giọng tại t
        self.fps = fps
        self.names = set(names)
        import random
        self.blinks = {}
        for who, seed in (("do", 3), ("xu", 11)):
            rng = random.Random(seed); bt, out = rng.uniform(0.5, 2), []
            end = (lines[-1]["t1"] + 20) if lines else 60
            while bt < end:
                out.append(bt)
                if rng.random() < 0.2: out.append(bt + 0.28)      # chớp đôi
                bt += rng.uniform(2.0, 5.2)
            self.blinks[who] = out

    def blinking(self, who, t):
        import bisect
        bl = self.blinks[who]; i = bisect.bisect_right(bl, t) - 1
        return i >= 0 and t - bl[i] < 0.13

    def word_at(self, ln, t):
        for i, (a, b, w) in enumerate(ln["words"]):
            if a - 0.03 <= t < b: return i, a, b, w
        return None

    def speaking(self, t):
        for ln in self.lines:
            if ln["t0"] - 0.04 <= t <= ln["t1"] + 0.04: return ln
        return None

    def pose(self, actor, t, other_x=None, focus=None, idx_line=0):
        who = actor.who; tag = "A" if who == "do" else "B"
        ln = self.speaking(t)
        me_talk = ln is not None and ln["who"] == tag
        amp = self.level(t) if me_talk else 0.0
        # ---- chọn động tác nền theo lời thoại
        g, gt0, k = "idle", 0.0, 0
        if me_talk:
            gname, _ = TONE_G[ln["tone"]]
            k = int(ln["t0"] * 7) % 2
            g, gt0 = gname, ln["t0"]
            if ln["tone"] == "!" and t - ln["t0"] > 1.3: g = "explain2" if k else "explain"
            if ln["tone"] == "^" and who == "do": g = "excited"
            if ln["tone"] == "?" and who == "do": g = "shrug" if k else "explain"
            if ln["tone"] == "" and ln["t1"] - ln["t0"] > 5 and int((t - ln["t0"]) / 2.6) % 2: g = "explain2"
        else:
            # người nghe: cười sau câu chốt, giật mình theo tiếng hét
            for l2 in self.lines:
                if l2["who"] != tag and l2["tone"] == "~" and l2["t1"] < t < l2["t1"] + 1.5:
                    g, gt0 = "laugh", l2["t1"]
                if l2["who"] != tag and l2["tone"] == "^" and l2["t0"] + 0.1 < t < l2["t1"] + 0.3 and g == "idle":
                    g, gt0 = "scared" if who == "xu" else "idle", l2["t0"]
                if (l2["who"] != tag and l2["tone"] in ("", "!") and l2["t1"] - l2["t0"] > 2.5
                        and l2["t1"] - 0.2 < t < l2["t1"] + 0.6 and g == "idle"):
                    g, gt0 = "nod", l2["t1"] - 0.2           # người nghe gật gù
        target = None; extra = {}
        # ---- chỉ đạo riêng (ưu tiên)
        for a0, a1, ga, tgt, kw in actor.acts:
            if kw.get("soft") and me_talk: continue
            if a0 <= t < a1:
                g, gt0, target, extra = ga, a0, tgt, kw
        x = actor.x_at(t); y = actor.gy_at(t); sc = actor.s_at(t)
        face = actor.face0
        for ft, fc in actor.faces:
            if t >= ft: face = fc
        mv, mt, mkind = actor.moving(t)
        if mv: face = mv
        if mkind == "run" and not me_talk and g in ("idle", "nod", "scared", "explain", "explain2", "excited", "laugh"):
            g, gt0 = "run", t - mt
        loc = None
        if target is not None:
            loc = ((target[0] - x) * face / sc, (target[1] - y) / sc)
        p = gesture_pose(who, g, t, amp, loc, k)
        # chuyển động mượt từ động tác trước
        w = smooth((t - gt0) / 0.22)
        if w < 1:
            prev_g = "idle"
            p = blend(gesture_pose(who, prev_g, t, amp, None, k), p, w)
        # ---- đi bộ
        if mv:
            p["walk"] = mt * 1.9; p["stride"] = 1.0
            if mkind == "run":
                p["walk"] = mt * 3.2; p["stride"] = 1.35; p["lean"] = max(p.get("lean", 0), 12)
                p["hop"] = p.get("hop", 0) + 12 * abs(math.sin(mt * 3.2 * 2 * math.pi))
                if g != "run":     # vừa chạy vừa nói: tay vẫn đánh
                    sw = math.sin(mt * 3.2 * 2 * math.pi); d = DIM[who]
                    p["hands"] = {"r": (d["sh_x"] + 14 + 44 * sw, d["sh_y"] + 64 - 30 * abs(sw), "fist"),
                                  "l": (-d["sh_x"] - 14 + 44 * sw, d["sh_y"] + 64 - 30 * abs(sw), "fist")}
            elif mkind == "sneak":
                p["walk"] = mt * 1.2; p["stride"] = 0.7; p["crouch"] = max(p.get("crouch", 0), 0.35); p["lean"] = max(p.get("lean", 0), 8)
            if g in ("idle", "explain", "explain2", "excited", "think", "whisper"):
                sw = math.sin(mt * 1.9 * 2 * math.pi)
                d = DIM[who]
                p["hands"] = {"r": (d["sh_x"] + 10 - 22 * sw, d["sh_y"] + 100, "open"),
                              "l": (-d["sh_x"] - 10 + 22 * sw, d["sh_y"] + 100, "open")}
            if g == "panic": p["walk"] = mt * 3.2
        # ---- miệng (khẩu hình theo chữ), nhấn nhá, mắt
        if me_talk:
            wa = self.word_at(ln, t)
            if wa is None:
                amp *= 0.45                                   # khép miệng giữa hai chữ
            else:
                i_w, a_w, b_w, w_txt = wa
                vz = _viseme(w_txt)
                if vz and amp > 0.08 and g not in ("cheer", "laugh"):
                    if vz == "o": p["mshape"] = "o"; amp *= 0.85
                    elif vz == "wide": p["mshape"] = "smile"; amp *= 0.7
                    elif p["mshape"] not in ("grin", "frown"): p["mshape"] = "smile"
                core = w_txt.strip(".,!?;:…\"'()")
                stress = core in self.names or w_txt.endswith(("!", "?")) or i_w == 0
                e = math.exp(-(t - a_w) * 7) * (1.0 if stress else 0.45)
                p["head_tilt"] = p.get("head_tilt", 0) + (3.5 if i_w % 2 else -3.5) * e
                p["hop"] = p.get("hop", 0) + 3 * e
                if stress and e > 0.35 and p["brows"] in ("neutral",): p["brows"] = "up"
            p["mouth"] = amp
            if p["mshape"] == "grin" and amp > 0.05 and g not in ("cheer",): p["mshape"] = "smile"
        elif g not in ("laugh", "panic"):
            p["mouth"] = 0
        if self.blinking(who, t) and p["eyes"] in ("open", "wide"): p["eyes"] = "blink"
        # nhìn về phía người nói / con vật
        if not me_talk and other_x is not None and g in ("idle", "nod", "scared"):
            dirx = 1 if (other_x - x) * face > 0 else -1
            if ln is not None:
                p["look"] = (dirx * 0.9, 0.1); p["turn"] = 0.45 * dirx + 0.2
        if focus is not None and g in ("point", "lookup", "excited", "explain2", "cheeks"):
            p["look"] = (1 if (focus[0] - x) * face > 0 else -1, clamp((focus[1] - (y - 330 * sc)) / 400, -1, 1))
        # thở nhẹ
        p["hop"] = p.get("hop", 0) + 1.5 * (0.5 + 0.5 * math.sin(t * 2.4 + (who == "xu")))
        jh, ju = actor.jump_at(t)
        if ju is not None:
            y -= jh; p["crouch"] = max(p.get("crouch", 0), 0.35 * (1 - abs(2 * ju - 1)) if ju < 0.15 or ju > 0.85 else 0)
            p["hands"] = {"r": (DIM[who]["sh_x"] + 40, DIM[who]["sh_y"] - 60, "open"), "l": (-DIM[who]["sh_x"] - 40, DIM[who]["sh_y"] - 60, "open")}
            p["eyes"] = "wide"; p["mshape"] = "o"
        p.update(x=x, y=y, face=face, s=sc, _t=t)
        if "dy" in extra: p["y"] += extra["dy"]
        return p
