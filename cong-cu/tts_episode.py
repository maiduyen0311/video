"""Khám Phá Vui: tạo giọng đọc 2 giọng cho 1 tập (bản dài + các bản short).

Cách dùng:  python tts_episode.py ../kich-ban/sinh-vat/tap01-10-sinh-vat-lay-loi.md tap01
Kết quả trong @khamphavui88/<mã tập>/audio/:
  <mã>-dai.mp3, <mã>-dai.srt, chapters.txt
  <mã>-short01.mp3 ... (+ .srt)
  timeline.json   (mốc từng câu, từng từ, dùng cho bước dựng video)
"""
import os, re, sys, json, asyncio, hashlib, subprocess
import numpy as np
import edge_tts, imageio_ffmpeg

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))   # thư mục kênh @khamphavui88
CACHE = os.path.join(HERE, "cache"); os.makedirs(CACHE, exist_ok=True)
FF = imageio_ffmpeg.get_ffmpeg_exe()
SR = 24000

VOICES = {  # A: người dẫn hào hứng | B: "đứa bạn hay hỏi" lanh lảnh
    "A": ("vi-VN-NamMinhNeural", "+14%", "+3Hz"),
    "B": ("vi-VN-HoaiMyNeural", "+16%", "+14Hz"),
    "A!": ("vi-VN-NamMinhNeural", "+22%", "+9Hz"),     # hào hứng
    "B!": ("vi-VN-HoaiMyNeural", "+22%", "+22Hz"),
    "A~": ("vi-VN-NamMinhNeural", "+2%", "-6Hz"),      # tỉnh bơ, câu chốt
    "B~": ("vi-VN-HoaiMyNeural", "+4%", "+4Hz"),
}
VOICES_TRE = {  # VOICE_SET=tre: Đô (A, anh trai) và Xu (B, em gái): nâng cao độ cho giọng trẻ con
    "A": ("vi-VN-NamMinhNeural", "+10%", "+28Hz"),
    "B": ("vi-VN-HoaiMyNeural", "+12%", "+40Hz"),
    "A!": ("vi-VN-NamMinhNeural", "+16%", "+34Hz"),
    "B!": ("vi-VN-HoaiMyNeural", "+18%", "+48Hz"),
    "A~": ("vi-VN-NamMinhNeural", "+2%", "+20Hz"),
    "B~": ("vi-VN-HoaiMyNeural", "+4%", "+32Hz"),
}
if os.environ.get("VOICE_SET") == "tre":
    VOICES = VOICES_TRE
GAP_PUNCH = 0.38   # ngừng một nhịp trước câu chốt (~) để tạo tiếng cười
GAP_LINE, GAP_TO_B, GAP_SEG = 0.12, 0.06, 2.4   # GAP_SEG: chừa chỗ cho thẻ tiêu đề mỗi con vật


def parse(md):
    txt = open(md, encoding="utf-8").read().split("\n# ĐĂNG BÀI")[0]
    secs, cur = [], None
    for line in txt.splitlines():
        s = line.strip()
        if s.startswith("## "):
            name = s[3:].strip()
            cur = {"id": name.split("|")[0].strip(), "title": name.split("|")[-1].strip(), "lines": []}
            secs.append(cur); continue
        m = re.match(r"^([SL]?)([AB])([!~]?):\s*(.+)$", s)
        if m and cur is not None:
            md, who, tone, text = m.groups()
            cur["lines"].append({"mode": md or "*", "who": who, "tone": tone, "text": text})
    return secs


async def tts(text, who):
    voice, rate, pitch = VOICES[who]
    key = hashlib.md5(f"{voice}|{rate}|{pitch}|{text}".encode()).hexdigest()[:12]
    mp3, js = os.path.join(CACHE, key + ".mp3"), os.path.join(CACHE, key + ".json")
    if os.path.exists(mp3) and os.path.exists(js) and os.path.getsize(mp3) > 0:
        return key, json.load(open(js, encoding="utf-8"))
    for attempt in range(14):
        try:
            words, audio = [], bytearray()
            async for ch in edge_tts.Communicate(text, voice, rate=rate, pitch=pitch,
                                                 boundary="WordBoundary").stream():
                if ch["type"] == "audio":
                    audio += ch["data"]
                elif ch["type"] == "WordBoundary":
                    words.append([round(ch["offset"] / 1e7, 3), round((ch["offset"] + ch["duration"]) / 1e7, 3), ch["text"]])
            if not audio:
                raise RuntimeError("no audio")
            break
        except Exception as e:
            print("   thử lại", attempt + 1, type(e).__name__, flush=True)
            await asyncio.sleep(min(90, 10 + 10 * attempt))
    else:
        raise SystemExit("TTS lỗi: " + text[:50])
    open(mp3, "wb").write(audio)
    json.dump({"words": words}, open(js, "w", encoding="utf-8"), ensure_ascii=False)
    await asyncio.sleep(0.5)
    return key, {"words": words}


def load_pcm(key):
    raw = subprocess.run([FF, "-loglevel", "error", "-i", os.path.join(CACHE, key + ".mp3"),
                          "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    # cắt khoảng lặng đầu/cuối để nhịp nói nhanh, "tếu" hơn
    nz = np.where(np.abs(a) > 0.01)[0]
    if len(nz):
        s0 = max(0, nz[0] - int(0.03 * SR)); s1 = min(len(a), nz[-1] + int(0.06 * SR))
        return a[s0:s1], s0 / SR
    return a, 0.0


def build(items, out_base, lead=0.3, tail=0.8):
    """items: list of (line, key, info, gap_before). Ghép audio, trả về timeline."""
    parts, t, tl = [np.zeros(int(lead * SR), np.float32)], lead, []
    for ln, key, info, gap in items:
        if gap:
            parts.append(np.zeros(int(gap * SR), np.float32)); t += gap
        pcm, cut = load_pcm(key)
        words = [[round(t + a - cut, 3), round(t + b - cut, 3), w] for a, b, w in info["words"]]
        tl.append({"t0": round(t, 3), "t1": round(t + len(pcm) / SR, 3), "who": ln["who"],
                   "text": ln["text"], "sec": ln["sec"], "words": words})
        parts.append(pcm); t += len(pcm) / SR
    parts.append(np.zeros(int(tail * SR), np.float32)); t += tail
    a = np.concatenate(parts)
    pcm16 = (np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()
    subprocess.run([FF, "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "44100", "-b:a", "192k", out_base + ".mp3"],
                   input=pcm16, check=True)
    write_srt(tl, out_base + ".srt")
    return tl, t


def fmt(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"


def write_srt(tl, path):
    out, n = [], 1
    for e in tl:  # chia câu dài thành cụm khoảng 8 từ
        ws = e["words"] or [[e["t0"], e["t1"], e["text"]]]
        toks = e["text"].split()
        use_toks = len(toks) == len(ws)
        for i in range(0, len(ws), 8):
            chunk = ws[i:i + 8]
            text = " ".join(toks[i:i + 8]) if use_toks else " ".join(w[2] for w in chunk)
            t1 = ws[i + 8][0] if i + 8 < len(ws) else e["t1"]
            out.append(f"{n}\n{fmt(chunk[0][0])} --> {fmt(t1)}\n{text}\n"); n += 1
    open(path, "w", encoding="utf-8").write("\n".join(out))


async def main():
    md, code = sys.argv[1], sys.argv[2]
    OUT = os.path.join(ROOT, code, "audio"); os.makedirs(OUT, exist_ok=True)
    secs = parse(md)
    for s in secs:
        for ln in s["lines"]:
            ln["sec"] = s["id"]
            ln["key"], ln["info"] = await tts(ln["text"], ln["who"] + ln["tone"])
            print(f"  {s['id']:5} {ln['mode']}{ln['who']}  {ln['text'][:70]}", flush=True)

    def seq(lines, first_gap):
        items, prev = [], None
        for ln in lines:
            gap = first_gap if prev is None else (GAP_TO_B if ln["who"] != prev else GAP_LINE)
            if prev is not None and ln["tone"] == "~": gap = GAP_PUNCH
            items.append((ln, ln["key"], ln["info"], gap)); prev = ln["who"]; first_gap = 0
        return items

    # ---- bản dài
    items, chapters = [], []
    for i, s in enumerate(secs):
        lines = [l for l in s["lines"] if l["mode"] in "*L"]
        items += seq(lines, GAP_SEG if i else 0)
    tl, dur = build(items, os.path.join(OUT, f"{code}-dai"), lead=3.2, tail=8.0)
    for s in secs:
        t0 = next(e["t0"] for e in tl if e["sec"] == s["id"])
        t0 = 0 if s["id"] == "INTRO" else max(0, t0 - 0.5)
        chapters.append(f"{int(t0 // 60)}:{int(t0 % 60):02d} {s['title'] if s['id'] not in ('INTRO', 'OUTRO') else ('Mở đầu' if s['id'] == 'INTRO' else 'Tổng kết')}")
    open(os.path.join(OUT, "chapters.txt"), "w", encoding="utf-8").write("\n".join(chapters))
    report = {"dai": {"dur": round(dur, 1), "lines": tl}}
    print(f"\nBẢN DÀI: {int(dur // 60)} phút {dur % 60:.0f} giây")

    # ---- các short
    for s in secs:
        if not s["id"].startswith("S"):
            continue
        lines = [l for l in s["lines"] if l["mode"] in "*S"]
        name = f"{code}-short{s['id'][1:]}"
        tl, dur = build(seq(lines, 0), os.path.join(OUT, name), lead=0.15, tail=1.4)
        report[name] = {"dur": round(dur, 1), "title": s["title"], "lines": tl}
        flag = "" if 45 <= dur <= 90 else "   <-- ngoài 45–90s"
        print(f"{name}: {dur:5.1f}s  {s['title']}{flag}")
    json.dump(report, open(os.path.join(OUT, "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

asyncio.run(main())
