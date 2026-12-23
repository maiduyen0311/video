"""Đọc kịch bản Hiên Rừng Nhỏ bằng giọng của mẹ (VieNeu nhái giọng, offline).

Chạy bằng python của venv-tts:
  D:/DuyenNguyen/venv-tts/Scripts/python.exe cong-cu/tao_giong.py kich-ban/tap03-dem-cup-dien.json

Kết quả trong studio/public/tap/<id>/: giong.wav (đã xử lý ấm + vang nhẹ), timeline.json (mốc từng cảnh, câu, chữ).
Câu nào đã đọc thì lưu ở giong/cache, lần sau không đọc lại (sửa chữ trong câu thì câu đó đọc lại).
"""
import sys, json, hashlib, subprocess, os, re
from pathlib import Path
import numpy as np, soundfile as sf

GOC = Path(__file__).resolve().parent.parent
FF = "C:/Python311/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"
if not Path(FF).exists():
    import imageio_ffmpeg; FF = imageio_ffmpeg.get_ffmpeg_exe()

ep = json.load(open(sys.argv[1], encoding="utf-8"))
gi = ep["giong"]
ref = str(GOC / "giong" / gi["ref"])
out_dir = GOC / "studio" / "public" / "tap" / ep["id"]; out_dir.mkdir(parents=True, exist_ok=True)
cache = GOC / "giong" / "cache"; cache.mkdir(parents=True, exist_ok=True)

GIUA_CAU, SAU_CANH, DAU = 0.32, 0.55, 0.15      # giây nghỉ


def key(text):
    return hashlib.md5(f"{text}|{gi['ref']}|{gi.get('cach_noi')}|{gi.get('temp')}".encode()).hexdigest()[:14]


todo = [l for c in ep["canh"] for l in c["loi"] if not (cache / f"{key(l)}.wav").exists()]
if todo:
    from vieneu import Vieneu
    v = Vieneu(); sr = v.sample_rate
    emb, codes = v.encode_reference(ref)
    if gi.get("cach_noi"):
        codes = v._preset_voices[v.resolve_voice_name(gi["cach_noi"])]["codes"]
    voice = {"speaker_emb": emb, "codes": codes}
    for i, text in enumerate(todo):
        n = len(text.split())
        for temp in (gi.get("temp", 0.7), 0.6, 0.5, 0.45):
            a = np.asarray(v.infer(text, voice=voice, temperature=temp, silence_p=0.06,
                                   use_ref_codes=codes is not None), dtype=np.float32).ravel()
            dur = len(a) / sr
            if 0.17 * n <= dur <= 0.62 * n + 1.6: break    # quá dài = lặp chữ, quá ngắn = nuốt chữ
            print(f"   đọc lại ({dur:.1f}s/{n} chữ): {text[:40]}", flush=True)
        sf.write(cache / f"{key(text)}.wav", a, sr, subtype="FLOAT")
        print(f"  giọng {i + 1}/{len(todo)}  {dur:.1f}s  {text[:50]}", flush=True)


def trim(a, sr):
    """Cắt khoảng lặng đầu/cuối, chừa 60ms, vuốt mép."""
    env = np.convolve(np.abs(a), np.ones(int(sr * 0.02)) / int(sr * 0.02), "same")
    th = max(1e-4, env.max() * 0.03)
    idx = np.where(env > th)[0]
    if len(idx) == 0: return a
    s, e = max(0, idx[0] - int(sr * 0.06)), min(len(a), idx[-1] + int(sr * 0.09))
    a = a[s:e].copy(); f = int(sr * 0.012)
    a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    return a


def syl_weights(text):
    words = text.split()
    # chữ dài + dấu câu cuối từ được cộng thêm thời gian ngừng
    return words, [len(w) + 2 + (6 if re.search(r"[,.:!?…]$", w) else 0) for w in words]


sr = sf.info(cache / f"{key(ep['canh'][0]['loi'][0])}.wav").samplerate
track, t = [np.zeros(int(sr * DAU), np.float32)], DAU
scenes = []
for c in ep["canh"]:
    sc = {k: v for k, v in c.items() if k != "loi"}; sc["start"] = t; sc["lines"] = []
    for j, text in enumerate(c["loi"]):
        a, _ = sf.read(cache / f"{key(text)}.wav", dtype="float32")
        a = trim(a, sr); a = a / (np.abs(a).max() + 1e-6) * 0.85
        d = len(a) / sr
        words, w = syl_weights(text); cw = np.cumsum([0] + w) / sum(w)
        sc["lines"].append({"text": text, "start": round(t, 3), "end": round(t + d, 3),
                            "words": [{"w": wd, "s": round(t + cw[k] * d, 3), "e": round(t + cw[k + 1] * d, 3)}
                                      for k, wd in enumerate(words)]})
        track.append(a); t += d
        gap = GIUA_CAU if j < len(c["loi"]) - 1 else c.get("nghi", SAU_CANH)
        track.append(np.zeros(int(sr * gap), np.float32)); t += gap
    sc["end"] = round(t, 3); sc["start"] = round(sc["start"], 3)
    scenes.append(sc)
# cảnh đầu bắt đầu từ 0, cảnh cuối giữ thêm 1.2s cho logo
scenes[0]["start"] = 0.0
track.append(np.zeros(int(sr * 1.2), np.float32)); t += 1.2; scenes[-1]["end"] = round(t, 3)

raw = out_dir / "_giong_tho.wav"
sf.write(raw, np.concatenate(track), sr, subtype="PCM_16")
# Ấm hơn, gần hơn, có chút không gian: lọc ồn thấp, tăng ấm 180Hz, rõ chữ 3k, giảm xì 7.5k, nén nhẹ, vang phòng nhỏ, chuẩn -16 LUFS
fx = ("highpass=f=75,equalizer=f=180:t=q:w=1:g=2.5,equalizer=f=3200:t=q:w=1.2:g=1.5,"
      "equalizer=f=7500:t=q:w=2:g=-2.5,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=220:makeup=2,"
      "aecho=0.85:0.6:45|80:0.10|0.06,loudnorm=I=-16:TP=-1.5:LRA=9")
subprocess.run([FF, "-y", "-loglevel", "error", "-i", str(raw), "-af", fx, "-ar", "48000", "-ac", "1",
                str(out_dir / "giong.wav")], check=True)
raw.unlink()

tl = {"id": ep["id"], "so": ep["so"], "ten": ep["ten"], "fps": 30, "total": round(t, 3),
      "nhac": ep.get("nhac"), "tiep_thi": ep.get("tiep_thi"), "scenes": scenes}
json.dump(tl, open(out_dir / "timeline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"Xong: {out_dir}  tổng {t:.1f}s, {len(scenes)} cảnh")
