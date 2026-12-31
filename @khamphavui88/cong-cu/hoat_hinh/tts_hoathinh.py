"""Khám Phá Vui: giọng đọc có NGỮ ĐIỆU cho video hoạt hình Đô & Xu.

python tts_hoathinh.py ../../kich-ban/khung-long/tap02-sau-khung-long.md khunglong02
Kết quả trong @khamphavui88/<mã>/audio/: <mã>-dai.wav (giọng, 44.1 kHz mono), <mã>-dai.srt, chapters.txt, timeline.json

Ngữ điệu:
- Mỗi câu thoại được tách thành từng câu nhỏ (theo . ! ? và "..."); mỗi câu nhỏ đọc với cao độ / tốc độ riêng,
  nên câu hỏi lên giọng, câu cảm thán bật lên, "..." kéo dài rồi ngừng, câu sau hạ dần như nói thật.
- Ký hiệu sau tên nhân vật: ! hào hứng, ~ tỉnh bơ, ? tò mò, # thì thầm/sợ, ^ hét/giật mình.
- {Hiển thị|cách đọc}: phụ đề hiện tên gốc, giọng đọc theo phiên âm.
"""
import os, re, sys, json, asyncio, hashlib, subprocess
import numpy as np
import edge_tts, imageio_ffmpeg

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CACHE = os.path.join(HERE, "..", "cache"); os.makedirs(CACHE, exist_ok=True)
FF = imageio_ffmpeg.get_ffmpeg_exe()
SR = 44100

BASE = {"A": ("vi-VN-NamMinhNeural", 10, 28), "B": ("vi-VN-HoaiMyNeural", 12, 40)}   # giọng trẻ con (edge)
# --giong=be : nhái giọng thật của 2 bé (VieNeu, offline). Mẫu giọng trong cong-cu/giong/.
GIONG = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--giong=")), os.environ.get("DOXU_GIONG", "edge"))
GIONG_DIR = os.path.join(HERE, "..", "giong")
# speed: tăng tốc (bé đọc chậm) · pitch: hạ/nâng cao độ (Đô hạ cho bớt điệu)
# cach_noi: lấy "cách nói" (vùng miền, nhịp) từ một giọng mẫu miền Nam của VieNeu, giữ chất giọng của bé. None = của bé.
# "khong_ma": chỉ chất giọng bé, bỏ mã mẫu (anh/chị chọn ngày 23/12/2026: nghe tự nhiên, bớt giọng Bắc)
BE_BO = {   # bộ giọng bé. "1": Tập 5 khủng long (mẫu cũ). "2": từ Video/Voice/Đô.m4a, Xu.m4a (12/2026), giữ cách nói của mẫu
    "1": {"A": dict(ref="do.wav", speed=1.30, pitch=0.85, cach_noi="khong_ma"),
          "B": dict(ref="xu.wav", speed=1.30, pitch=1.00, cach_noi="khong_ma")},
    "2": {"A": dict(ref="do2.wav", speed=1.38, pitch=0.94, cach_noi=None),
          "B": dict(ref="xu2.wav", speed=1.42, pitch=1.07, cach_noi=None)},
    # "3": giọng Trang (hienrungnho/giong/Trang-voice.wav, 8.8–15.8 s) đóng cả hai vai; chỉnh rất nhẹ (chủ kênh chê giọng bị đổi nhiều)
    "3": {"A": dict(ref="trang.wav", speed=1.12, pitch=1.00, cach_noi=None),
          "B": dict(ref="trang.wav", speed=1.14, pitch=1.05, cach_noi=None)},
    # "4": hai bé thu riêng ngày 28/12/2026 (Voice/Do_moi.wav 0–9.5 s, Xu_moi.wav 37.3–44.5 s), giữ cách nói của bé, gần như không chỉnh
    "4": {"A": dict(ref="do_moi.wav", speed=1.06, pitch=1.00, cach_noi=None),
          "B": dict(ref="xu_moi.wav", speed=1.16, pitch=1.00, cach_noi=None),
          # "K" = Đô kể chuyện / giải thích (câu "A>:"): mẫu là đoạn bé đọc "Để anh hai kể cho nghe nha. Hồi xưa..."
          "K": dict(ref="do_ke.wav", speed=1.03, pitch=1.00, cach_noi=None)},
    # "5": MỘT GIỌNG KỂ (từ tập cá voi, 29/12/2026): Đô kể cho Xu nghe. Mẫu Voice/Do_vuquan.wav 8.75–18.65 s, giữ đúng tốc độ file mẫu
    "5": {"A": dict(ref="do_vuquan.wav", speed=1.00, pitch=1.00, cach_noi=None),
          "B": dict(ref="xu_moi.wav", speed=1.16, pitch=1.00, cach_noi=None)},      # Xu chỉ hỏi một câu cuối tập
    # "6": như "5" nhưng sát giọng Vũ Quân hơn: chất giọng lấy từ cả file (do_vuquan2.npz), chọn lần đọc giống nhất, bù âm cao, KHÔNG kéo cao độ
    "6": {"A": dict(ref="do_vuquan2.wav", speed=1.00, pitch=1.00, cach_noi=None),
          "B": dict(ref="xu_moi.wav", speed=1.16, pitch=1.00, cach_noi=None)},
    # "7": tập 04 đáy đại dương (30/12/2026): giong-doc/khai_khang.wav 0–10,44 s. NGUYÊN BẢN: không chỉnh cao độ, tốc độ, âm sắc, độ to từng câu
    "7": {"A": dict(ref="khai_khang.wav", speed=1.00, pitch=1.00, cach_noi=None),
          "B": dict(ref="xu_moi.wav", speed=1.16, pitch=1.00, cach_noi=None)},
    # "8": tập 05 (31/12/2026), hai anh em trò chuyện. Anh = khai_khang như bộ 7, em gái = giong-doc/thuy_trang.wav (6,62–13,75 s). NGUYÊN BẢN, không chỉnh gì
    "8": {"A": dict(ref="khai_khang.wav", speed=1.00, pitch=1.00, cach_noi=None),
          "B": dict(ref="thuy_trang.wav", speed=1.00, pitch=1.00, cach_noi=None)},
    # "8b": như "8", em gái lấy mẫu 0–6,35 s của cùng file
    "8b": {"A": dict(ref="khai_khang.wav", speed=1.00, pitch=1.00, cach_noi=None),
           "B": dict(ref="thuy_trang_b.wav", speed=1.00, pitch=1.00, cach_noi=None)}}
NGUYEN_BAN = os.environ.get("DOXU_BO") in ("7", "8", "8b")
BE = BE_BO[os.environ.get("DOXU_BO", "4")]
MOT_GIONG = os.environ.get("DOXU_BO", "4") in ("5", "6", "7", "8", "8b"); GIU_CAO_DO = os.environ.get("DOXU_BO") in ("6", "7", "8", "8b")
VENV_PY = os.environ.get("DOXU_VENV", "d:/DuyenNguyen/venv-tts/Scripts/python.exe")
TONE = {"": (0, 0, 0), "!": (7, 9, 6), "~": (-9, -9, 0), "?": (3, 6, 0), "#": (-12, -7, -32), "^": (13, 17, 12), ">": (-3, -4, 0)}
GAP_LINE, GAP_TO_OTHER, GAP_PUNCH = 0.18, 0.24, 0.50
GAP_SEG = float(os.environ.get("DOXU_GAP_SEG", "2.6"))   # khoảng chuyển cảnh giữa hai đoạn
GAP_CHUNK, GAP_DOTS = 0.16, 0.45
GAP_AFTER_PUNCH = 0.45      # sau câu chốt "~": chừa chỗ cười / "tiêu hóa"
GAP_INTERRUPT = 0.06        # "^" chen ngang
GAP_NAME = 0.10             # ngừng nhẹ trước/sau tên khoa học
NAME_RATE = -12             # đọc tên chậm, rõ
MOOD = {"": (0, 0, 0), "sau": (-5, -5, -10), "toi": (-4, -4, -8)}   # giọng theo cảnh (rate, pitch, vol)
VOCAB = json.load(open(os.path.join(HERE, "tu_vung.json"), encoding="utf-8"))
NAMES = dict(VOCAB["ten"]); NAMES.update(VOCAB.get("chu_cai", {}))


# ------------------------------------------------------------------ kịch bản
def parse(md):
    secs, cur = [], None
    for line in open(md, encoding="utf-8").read().splitlines():
        s = line.strip()
        if s.startswith("## "):
            name = s[3:].strip()
            cur = {"id": name.split("|")[0].strip(), "title": name.split("|")[-1].strip(), "lines": [], "mood": ""}
            secs.append(cur); continue
        mp = re.match(r"^⏸\s*([\d.]+)", s)            # ⏸ 4 : chừa 4 giây im lặng trước câu kế (cho người xem đoán / xem hình)
        if mp and cur is not None:
            cur["pre"] = cur.get("pre", 0) + float(mp.group(1)); continue
        mg = re.match(r"^@giong:\s*(\w+)", s)
        if mg and cur is not None:
            cur["mood"] = mg.group(1); continue
        m = re.match(r"^([AB])([!~?#^>]?):\s*(.+)$", s)
        if m and cur is not None:
            who, tone, text = m.groups()
            cur["lines"].append({"who": who, "tone": tone, "raw": text, "pre": cur.pop("pre", 0)})
    return secs


def split_chunks(raw):
    """Tách thành các câu nhỏ; giữ "..." ở cuối câu nhỏ để biết chỗ ngừng."""
    raw = raw.replace("…", "...")
    if GIONG == "be": return [raw.strip()]     # giọng bé: cả câu thoại một hơi -> nói tự nhiên, không ngắt kiểu đọc
    parts = re.findall(r".+?(?:\.\.\.|[.!?]+(?=\s|$)|$)", raw)
    return [p.strip() for p in parts if p.strip(" .")]


VI_SYL = re.compile(r"^(ngh|ng|nh|ch|gh|gi|kh|ph|qu|th|tr|b|c|d|g|h|k|l|m|n|p|r|s|t|v|x)?[aeiouy]+(ng|nh|ch|c|m|n|p|t)?$")


def bare(w):
    import unicodedata
    w = w.lower().replace("đ", "d")
    return "".join(ch for ch in unicodedata.normalize("NFD", w) if unicodedata.category(ch) != "Mn")


def lint(secs):
    """Soát cứng từ vựng: tên lạ / viết sai / cách gọi nhân vật sai -> chặn."""
    import difflib
    errs = []
    for s in secs:
        for ln in s["lines"]:
            raw = ln["raw"]
            for m in re.finditer(r"\{([^|}]+)\|([^}]+)\}", raw):
                if m.group(1) not in NAMES:
                    errs.append(f"{s['id']}: tên '{m.group(1)}' chưa có trong tu_vung.json")
            raw = re.sub(r"\{([^|}]+)\|[^}]+\}", r"\1", raw)
            for tok in raw.split():
                w = tok.strip(".,!?;:…\"'()")
                if not w or w in NAMES or w in VOCAB["nhan_vat"]: continue
                if w in VOCAB["cam_viet"]:
                    errs.append(f"{s['id']}: '{w}' phải viết là '{VOCAB['cam_viet'][w]}'  ->  {ln['raw'][:60]}"); continue
                for part in w.split("-"):
                    if not part or part.isdigit() or part.lower() in VOCAB["cho_phep"]: continue
                    if not VI_SYL.match(bare(part)):
                        near = difflib.get_close_matches(w, list(NAMES), 1, 0.6)
                        errs.append(f"{s['id']}: từ lạ '{w}'" + (f" (có phải '{near[0]}'?)" if near else " (thêm vào tu_vung.json)"))
    return errs


def segments(chunk):
    """Tách câu nhỏ thành các đoạn thường / tên khoa học (đọc riêng, chậm, rõ)."""
    if GIONG == "be": return [(chunk, False)]  # giọng bé: tên đọc liền trong câu (đã phiên âm)
    chunk = re.sub(r"\{([^|}]+)\|[^}]+\}", r"\1", chunk)
    segs, cur = [], []
    for tok in chunk.split():
        core = tok.strip(".,!?;:…\"'()")
        if core in NAMES:
            if cur: segs.append((" ".join(cur), False)); cur = []
            segs.append((tok, True))
        else:
            cur.append(tok)
    if cur: segs.append((" ".join(cur), False))
    return segs


def alias(chunk):
    """-> (spoken_text, display_tokens[(text, n_spoken_words)])"""
    spoken, disp = [], []
    for m in re.finditer(r"\{([^|}]+)\|([^}]+)\}([^\s]*)|(\S+)", chunk):
        if m.group(4):
            core = m.group(4).strip(".,!?;:…\"'()")
            if core in NAMES:
                sw = NAMES[core].split(); tail = m.group(4)[m.group(4).index(core) + len(core):]
                spoken += sw[:-1] + [sw[-1] + tail]; disp.append((m.group(4), len(sw))); continue
            spoken.append(m.group(4)); disp.append((m.group(4), 1))
        else:
            sw = m.group(2).split(); tail = m.group(3)
            spoken += sw[:-1] + [sw[-1] + tail]; disp.append((m.group(1) + tail, len(sw)))
    return " ".join(spoken), disp


def prosody(who, tone, chunk, k, n, mood="", name=False):
    voice, r, p = BASE[who]; dr, dp, dv = TONE[tone]
    if GIONG == "be":                                    # giọng bé đã là giọng trẻ con thật
        voice, r, p = "be:" + ("K" if tone == ">" and "K" in BE else who), 0, 0
    if GIONG == "be" and MOT_GIONG: dr = max(-5, min(1, dr))      # một giọng kể: không tăng tốc, giữ rõ chữ
    r += dr; p += dp; v = dv
    if tone != "^":
        mr, mp, mv = MOOD.get(mood, (0, 0, 0)); r += mr; p += mp; v += mv
    if name:
        return voice, f"{r + NAME_RATE:+d}%", f"{p:+d}Hz", f"{v:+d}%"
    end = chunk.rstrip()
    if end.endswith("?") or end.endswith("?!"): p += 8; r += 2          # câu hỏi lên giọng
    elif end.endswith("!"): p += 4; r += 3                                 # cảm thán bật lên
    elif end.endswith("..."): p -= 3; r -= 6                               # ngập ngừng, kéo dài
    if tone in ("", "~", ">") and n > 1: p -= min(6, 2 * k)                     # hạ giọng dần như nói thật
    if tone == "~" and k == n - 1 and n > 1: p -= 4; r -= 5                # câu chốt tỉnh bơ
    if tone == "!" and k == 0: p += 3
    return voice, f"{r:+d}%", f"{p:+d}Hz", f"{v:+d}%"


# ------------------------------------------------------------------ TTS
SEM = None


def tts_key(text, voice, rate, pitch, vol):
    if voice.startswith("be:"):
        who = voice[3:]; ref = os.path.join(GIONG_DIR, BE[who]["ref"])
        tag = hashlib.md5(open(ref, "rb").read()).hexdigest()[:8]        # đổi mẫu giọng -> đọc lại
        return hashlib.md5(f"{voice}|{tag}|{BE[who]}|{rate}|{pitch}|{vol}|{text}".encode()).hexdigest()[:12]
    return hashlib.md5(f"{voice}|{rate}|{pitch}|{vol}|{text}".encode()).hexdigest()[:12]


def audio_path(key):
    w = os.path.join(CACHE, key + ".wav")
    return w if os.path.exists(w) else os.path.join(CACHE, key + ".mp3")


def est_words(a, text):
    """Giọng bé không có mốc từng chữ: chia theo chỗ có tiếng, mỗi từ nặng theo số chữ cái."""
    toks = text.split()
    hop = int(0.01 * SR); env = np.array([np.sqrt((a[i:i + hop] ** 2).mean()) for i in range(0, max(1, len(a) - hop), hop)])
    on = env > 0.06 * (env.max() if len(env) else 1)
    times = np.nonzero(on)[0] * 0.01                     # các mốc 10 ms có tiếng
    if not len(times) or not toks: return []
    wt = np.array([len(bare(t)) + 1.5 for t in toks], float); cum = np.concatenate([[0], np.cumsum(wt)]) / wt.sum()
    idx = lambda f: times[min(len(times) - 1, int(f * (len(times) - 1)))]
    return [[round(float(idx(cum[i])), 3), round(float(idx(cum[i + 1])) + 0.01, 3), t] for i, t in enumerate(toks)]


def be_batch(jobs):
    """Nhái giọng bé cho mọi đoạn chưa có trong cache (1 lần nạp mô hình), rồi áp ngữ điệu bằng ffmpeg."""
    import tempfile, wave
    todo, raw_jobs, seen = [], [], set()
    for sp, v, r, p, vo in jobs:
        if not v.startswith("be:"): continue
        key = tts_key(sp, v, r, p, vo)
        who = v[3:]; ref = os.path.join(GIONG_DIR, BE[who]["ref"])
        rk = hashlib.md5(f"raw2|{hashlib.md5(open(ref, 'rb').read()).hexdigest()[:8]}|{BE[who]['cach_noi']}|{sp}".encode()).hexdigest()[:12]
        raw = os.path.join(CACHE, "be_" + rk + ".wav")
        cu = os.path.join(CACHE, key + ".wav")             # bản đọc gốc mới hơn thì làm lại
        if os.path.exists(cu) and os.path.exists(cu[:-4] + ".json") and not (os.path.exists(raw) and os.path.getmtime(raw) > os.path.getmtime(cu)): continue
        todo.append((key, sp, who, r, p, vo, raw))
        if not os.path.exists(raw) and raw not in seen:
            seen.add(raw); raw_jobs.append({"text": sp, "ref": ref, "out": raw, "cach_noi": BE[who]["cach_noi"], "chon": MOT_GIONG})
    if raw_jobs:
        print(f"Giọng bé: nhái {len(raw_jobs)} đoạn mới (VieNeu, offline)...", flush=True)
        jf = os.path.join(tempfile.gettempdir(), "doxu_be_jobs.json")
        ps = []                                            # 2 tiến trình đọc song song (máy 16 GB RAM chịu được)
        for q in range(2 if len(raw_jobs) > 6 else 1):
            fq = jf.replace(".json", f"_{q}.json")
            json.dump(raw_jobs[q::2] if len(raw_jobs) > 6 else raw_jobs, open(fq, "w", encoding="utf-8"), ensure_ascii=False)
            ps.append(subprocess.Popen([VENV_PY, "-I", os.path.join(HERE, "giong_be.py"), fq]))
        if any([p_.wait() for p_ in ps]): raise SystemExit("Đọc giọng lỗi")
    for key, sp, who, r, p, vo, raw in todo:
        with wave.open(raw) as w: rsr = w.getframerate()
        rf = 1 + min(int(r.rstrip("%")), 2 if MOT_GIONG else 99) / 100; vf = max(0.2, 1 + int(vo.rstrip("%")) / 100)
        lo = 0.03 if (MOT_GIONG or BE in (BE_BO["3"], BE_BO["4"])) else 0.08
        if GIU_CAO_DO: lo = 0
        pf = BE[who]["pitch"] * min(1 + lo, max(1 - lo, 1 + int(p.rstrip("Hz")) / 400))     # ngữ điệu nhẹ quanh cao độ gốc
        tempo = BE[who]["speed"] * rf / pf
        af = (f"silenceremove=stop_periods=-1:stop_duration={0.4 if MOT_GIONG else 0.12}:stop_threshold=-38dB,"      # bỏ khoảng lặng thừa giữa câu
              f"asetrate={int(rsr * pf)},aresample={SR},atempo={tempo:.4f},volume={vf:.3f}")
        if NGUYEN_BAN: af = f"aresample={SR}"
        out = os.path.join(CACHE, key + ".wav")
        subprocess.run([FF, "-y", "-loglevel", "error", "-i", raw, "-af", af, "-ac", "1", "-ar", str(SR), out], check=True)
        rawpcm = subprocess.run([FF, "-loglevel", "error", "-i", out, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
        a = np.frombuffer(rawpcm, np.int16).astype(np.float32) / 32768
        json.dump({"words": est_words(a, sp)}, open(os.path.join(CACHE, key + ".json"), "w", encoding="utf-8"), ensure_ascii=False)


async def tts(text, voice, rate, pitch, vol):
    key = tts_key(text, voice, rate, pitch, vol)
    mp3, js = os.path.join(CACHE, key + ".mp3"), os.path.join(CACHE, key + ".json")
    if voice.startswith("be:"):
        return key, json.load(open(js, encoding="utf-8"))["words"]     # đã làm trong be_batch
    if os.path.exists(mp3) and os.path.exists(js) and os.path.getsize(mp3) > 0:
        return key, json.load(open(js, encoding="utf-8"))["words"]
    async def once():
        words, audio = [], bytearray()
        async for ch in edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, volume=vol,
                                             boundary="WordBoundary").stream():
            if ch["type"] == "audio": audio += ch["data"]
            elif ch["type"] == "WordBoundary":
                words.append([round(ch["offset"] / 1e7, 3), round((ch["offset"] + ch["duration"]) / 1e7, 3), ch["text"]])
        if not audio: raise RuntimeError("no audio")
        return words, audio
    for attempt in range(25):
        try:
            async with SEM:
                words, audio = await asyncio.wait_for(once(), 45)      # không để treo
            break
        except Exception as e:
            print("   thử lại", attempt + 1, type(e).__name__, text[:30], flush=True)
            await asyncio.sleep(min(40, 3 + 4 * attempt))
    else:
        raise SystemExit("TTS lỗi: " + text[:50])
    open(mp3, "wb").write(audio)
    json.dump({"words": words}, open(js, "w", encoding="utf-8"), ensure_ascii=False)
    await asyncio.sleep(0.3)
    return key, words


def load_pcm(key):
    raw = subprocess.run([FF, "-loglevel", "error", "-i", audio_path(key),
                          "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    nz = np.where(np.abs(a) > 0.01)[0]
    if len(nz):
        s0 = max(0, nz[0] - int(0.03 * SR)); s1 = min(len(a), nz[-1] + int(0.07 * SR))
        return a[s0:s1], s0 / SR
    return a, 0.0


def map_words(words, disp):
    """Ghép mốc thời gian từ của TTS (theo cách đọc) về các từ hiển thị."""
    n_sp = sum(n for _, n in disp)
    if not words:
        return []
    out, i = [], 0
    for text, n in disp:
        if len(words) == n_sp:
            a, b = words[i][0], words[i + n - 1][1]
        else:   # số từ lệch: chia theo tỉ lệ
            j0 = int(i * len(words) / n_sp); j1 = max(j0, int((i + n) * len(words) / n_sp) - 1)
            a, b = words[min(j0, len(words) - 1)][0], words[min(j1, len(words) - 1)][1]
        out.append([a, b, text]); i += n
    return out


def fmt(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"


async def main():
    md, code = sys.argv[1], sys.argv[2]
    OUT = os.path.join(ROOT, code, "audio"); os.makedirs(OUT, exist_ok=True)
    secs = [s for s in parse(md) if s["lines"]]          # bỏ mục không có lời (bảng số liệu, nguồn)
    errs = lint(secs)
    if errs:
        print("SOÁT TỪ VỰNG: CHẶN vì", len(errs), "lỗi"); [print("  -", e) for e in errs]
        if "--bo-qua" not in sys.argv: raise SystemExit(1)
    print("Soát từ vựng: OK. Tên khoa học dùng:", sorted({w for s in secs for ln in s["lines"] for w, nm in
          [(x.strip(".,!?;:…\"'()"), 1) for x in re.sub(r"\{([^|}]+)\|[^}]+\}", r"\1", ln["raw"]).split()] if w in NAMES}))
    global SEM, GAP_LINE, GAP_TO_OTHER, GAP_PUNCH, GAP_AFTER_PUNCH, GAP_INTERRUPT
    SEM = asyncio.Semaphore(3)
    if GIONG == "be":   # hội thoại: đáp nhanh như nói chuyện thật, chỉ ngừng ở câu chốt
        GAP_LINE, GAP_TO_OTHER, GAP_PUNCH, GAP_AFTER_PUNCH, GAP_INTERRUPT = 0.10, 0.12, 0.38, 0.35, 0.0
        if MOT_GIONG: GAP_LINE, GAP_PUNCH, GAP_AFTER_PUNCH = 0.34, 0.55, 0.55     # một người kể: có chỗ lấy hơi
        if NGUYEN_BAN: GAP_LINE, GAP_PUNCH, GAP_AFTER_PUNCH = 0.50, 0.60, 0.65     # nghỉ dài hơn chút cho nhịp kể khoan thai
        if os.environ.get("DOXU_BO", "")[:1] == "8": GAP_TO_OTHER, GAP_PUNCH, GAP_AFTER_PUNCH = 0.30, 0.45, 0.50     # hai người trò chuyện
    jobs = []
    for s in secs:
        for ln in s["lines"]:
            for k, c in enumerate(split_chunks(ln["raw"])):
                segs = segments(c)
                for q, (sg, is_name) in enumerate(segs):
                    spoken, disp = alias(sg)
                    if not spoken.strip(" .,!?"): continue
                    jobs.append((spoken,) + prosody(ln["who"], ln["tone"], c if q == len(segs) - 1 else sg.rstrip(".!?") + ",", k, len(split_chunks(ln["raw"])), s["mood"], is_name))
    if GIONG == "be": be_batch(jobs)
    done = [0]
    async def run(j):
        sp, v, r, p, vo = j
        await tts(sp, v, r, p, vo); done[0] += 1
        if done[0] % 10 == 0: print(f"  ... {done[0]}/{len(jobs)} đoạn", flush=True)
    await asyncio.gather(*[run(j) for j in jobs])
    for s in secs:
        for ln in s["lines"]:
            ln["sec"] = s["id"]
            chunks = split_chunks(ln["raw"]); ln["chunks"] = []
            for k, c in enumerate(chunks):
                segs = segments(c)
                for q, (sg, is_name) in enumerate(segs):
                    spoken, disp = alias(sg)
                    if not spoken.strip(" .,!?"): continue
                    v, r, p, vo = prosody(ln["who"], ln["tone"], c if q == len(segs) - 1 else sg.rstrip(".!?") + ",", k, len(chunks), s["mood"], is_name)
                    key, words = await tts(spoken, v, r, p, vo)
                    ln["chunks"].append({"key": key, "words": words, "disp": disp, "dots": c.endswith("...") and q == len(segs) - 1,
                                         "name": is_name, "sub": q > 0})
            ln["text"] = " ".join(t for c in ln["chunks"] for t, _ in c["disp"])
            print(f"  {s['id']:5} {ln['who']}{ln['tone'] or ' '} {len(chunks)}c  {ln['text'][:70]}", flush=True)

    parts, t, tl, prev, seg_t0 = [np.zeros(int(1.2 * SR), np.float32)], 1.2, [], None, {}
    for i, s in enumerate(secs):
        for j, ln in enumerate(s["lines"]):
            if j == 0:
                gap = GAP_SEG if i else 0
            else:
                gap = GAP_LINE if ln["who"] == prev else GAP_TO_OTHER
                if ln["tone"] == "~": gap = GAP_PUNCH
                if s["lines"][j - 1]["tone"] == "~": gap = max(gap, GAP_AFTER_PUNCH)
                if ln["tone"] == "^" and ln["who"] != prev: gap = GAP_INTERRUPT
            gap += ln.get("pre", 0)
            parts.append(np.zeros(int(gap * SR), np.float32)); t += gap
            if j == 0: seg_t0[s["id"]] = round(t, 3)
            t_line, words = t, []
            for k, c in enumerate(ln["chunks"]):
                if k:
                    g = GAP_DOTS if ln["chunks"][k - 1]["dots"] else GAP_CHUNK
                    if c["sub"] or c["name"] or ln["chunks"][k - 1]["name"]: g = GAP_NAME if (c["name"] or ln["chunks"][k - 1]["name"]) else 0.04
                    parts.append(np.zeros(int(g * SR), np.float32)); t += g
                pcm, cut = load_pcm(c["key"])
                if NGUYEN_BAN:                                   # chỉ cân độ to đều giữa các câu (nhân một hệ số), không nén
                    pcm = pcm * min(0.20 / np.sqrt((pcm[np.abs(pcm) > .02] ** 2).mean()), .95 / np.abs(pcm).max())
                ws = [[round(t + a - cut, 3), round(t + b - cut, 3), w] for a, b, w in c["words"]]
                words += map_words(ws, c["disp"])
                parts.append(pcm); t += len(pcm) / SR
            tl.append({"t0": round(t_line, 3), "t1": round(t, 3), "who": ln["who"], "tone": ln["tone"], "pre": ln.get("pre", 0),
                       "text": ln["text"], "sec": s["id"], "words": words, "mood": s["mood"],
                       "names": [[w[0], w[2].strip(".,!?;:…\"'()")] for w in words if w[2].strip(".,!?;:…\"'()") in NAMES]})
            prev = ln["who"]
    tail = 6.0
    parts.append(np.zeros(int(tail * SR), np.float32)); t += tail
    a = np.concatenate(parts)
    pcm16 = (np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()
    wav = os.path.join(OUT, f"{code}-dai.wav")
    subprocess.run([FF, "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-af", "anull" if NGUYEN_BAN else "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR), wav], input=pcm16, check=True)

    srt, n = [], 1
    for e in tl:
        ws = e["words"]
        for q in range(0, len(ws), 8):
            ch = ws[q:q + 8]; t1 = ws[q + 8][0] if q + 8 < len(ws) else e["t1"]
            srt.append(f"{n}\n{fmt(ch[0][0])} --> {fmt(t1)}\n{' '.join(w[2] for w in ch)}\n"); n += 1
    open(os.path.join(OUT, f"{code}-dai.srt"), "w", encoding="utf-8").write("\n".join(srt))
    chap = []
    for s in secs:
        t0 = 0 if s["id"] == "INTRO" else max(0, seg_t0[s["id"]] - 2.2)
        chap.append(f"{int(t0 // 60)}:{int(t0 % 60):02d} {s['title']}")
    open(os.path.join(OUT, "chapters.txt"), "w", encoding="utf-8").write("\n".join(chap))
    json.dump({"dur": round(t, 3), "seg_t0": seg_t0, "vocab": NAMES, "titles": {s["id"]: s["title"] for s in secs}, "lines": tl},
              open(os.path.join(OUT, "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"\nTỔNG: {int(t // 60)} phút {t % 60:.0f} giây")

if __name__ == "__main__":
    asyncio.run(main())
