"""Chạy bằng Python của venv-tts (có vieneu): đọc danh sách việc JSON, nhái giọng Đô/Xu từ file mẫu.
d:/DuyenNguyen/venv-tts/Scripts/python.exe giong_be.py jobs.json
Mỗi việc: {"text":..., "ref":..., "out":...}. Ghi WAV PCM16 ở tần số gốc của mô hình."""
import sys, os, json, time, tempfile
import numpy as np, soundfile as sf
from vieneu import Vieneu

jobs = json.load(open(sys.argv[1], encoding="utf-8"))
v = Vieneu(); sr = v.sample_rate
t0 = time.time()
from functools import lru_cache
def voice_of(j): return _voice(j["ref"], j.get("cach_noi"))
@lru_cache(None)
def _voice(ref, cach_noi):
    """Chất giọng của bé + (tùy chọn) cách nói của một giọng mẫu miền Nam."""
    if os.path.exists(ref[:-4] + ".npz"):              # mẫu đã lập sẵn: chất giọng trung bình cả file + đường bù âm sắc
        z = np.load(ref[:-4] + ".npz"); return {"speaker_emb": z["emb"], "codes": z["codes"], "R": z["R"], "eq": (z["eq_f"], z["eq_db"]) if "eq_f" in z else None, "du_giong": float(z["du_giong"]) if "du_giong" in z else None}
    emb, codes = v.encode_reference(ref)
    if cach_noi == "khong_ma":
        codes = None                                   # chỉ chất giọng, để mô hình tự nói tự nhiên
    elif cach_noi:
        codes = v._preset_voices[v.resolve_voice_name(cach_noi)]["codes"]
    return {"speaker_emb": emb, "codes": codes}

def giong_mau(a, R):
    """Độ giống chất giọng mẫu (1 = trùng)."""
    f = os.path.join(tempfile.gettempdir(), f"doxu_so_{os.getpid()}.wav"); sf.write(f, a, sr)
    x = np.asarray(v.encode_reference(f, denoise=False)[0]).ravel(); return float(x @ R / np.linalg.norm(x))

def bu_am(a, eq):
    """Bù âm sắc cho khớp file mẫu."""
    from scipy.signal import firwin2, fftconvolve
    f = np.r_[0, eq[0], sr / 2]; g = 10 ** (np.r_[eq[1][0], eq[1], eq[1][-1]] / 20); return fftconvolve(a, firwin2(1025, f, g, fs=sr), "same").astype(np.float32)

def doc_chon(j, voice, lan=3, du=0.93):
    """Đọc tối đa `lan` lần, cho Whisper nghe lại, giữ lần đúng chữ nhất (dừng sớm khi đã đủ rõ)."""
    global NGHE
    import re, difflib, librosa
    if NGHE is None:
        from faster_whisper import WhisperModel
        NGHE = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=3)
    chu = lambda s: re.sub(r"[^\w ]", " ", s.lower()).split(); tot = (-1, None); R = voice.get("R"); ds = []; lan = j.get("lan", 4) if R is not None else lan; nang = j.get("ro", 1.0)      # "ro": coi trọng rõ chữ hơn
    for k in range(lan):
        a = np.asarray(v.infer(j["text"], voice=voice, temperature=0.6, silence_p=0.15, use_ref_codes=voice["codes"] is not None), dtype=np.float32).ravel()
        y = librosa.resample(a, orig_sr=sr, target_sr=16000)
        nghe = " ".join(s.text for s in NGHE.transcribe(y, language="vi", beam_size=2)[0])
        d = difflib.SequenceMatcher(None, chu(j["text"]), chu(nghe)).ratio()
        if R is not None:                                  # vừa rõ chữ vừa giống mẫu
            g = giong_mau(a, R); ds.append((round(d, 2), round(g, 2))); diem = nang * min(d, .95 if nang > 1 else .9) + 1.5 * g
            if diem > tot[0]: tot = (diem, a)
            if d >= .9 and g >= (voice.get("du_giong") or (.90 if nang == 1 else .84)): break
            continue
        if d > tot[0]: tot = (d, a)
        if d >= du: break
    if R is not None: print(f"   {ds} {j['text'][:40]}", flush=True); return bu_am(tot[1], voice["eq"]) if voice["eq"] else tot[1]
    print(f"   {tot[0]:.2f} ({k + 1} lần) {j['text'][:50]}", flush=True)
    return tot[1]
NGHE = None

for i, j in enumerate(jobs):
    if j.get("chon"):
        a = doc_chon(j, voice_of(j)); sf.write(j["out"], a / max(1e-6, float(np.abs(a).max())) * 0.9, sr, subtype="PCM_16"); continue
    n = max(1, len(j["text"].split()))
    voice = voice_of(j)
    for k, temp in enumerate((0.8, 0.65, 0.5)):
        a = np.asarray(v.infer(j["text"], voice=voice, temperature=temp, silence_p=0.06,
                               use_ref_codes=voice["codes"] is not None), dtype=np.float32).ravel()
        if len(a) / sr <= 0.85 * n + 1.8: break        # dài bất thường = đọc lặp/lắp bắp -> đọc lại
        print(f"   đọc lại ({len(a)/sr:.1f}s cho {n} chữ): {j['text'][:40]}", flush=True)
    sf.write(j["out"], a / max(1e-6, float(np.abs(a).max())) * 0.9, sr, subtype="PCM_16")
    if (i + 1) % 10 == 0 or i + 1 == len(jobs):
        print(f"  ... giọng bé {i + 1}/{len(jobs)}  ({time.time() - t0:.0f}s)", flush=True)
