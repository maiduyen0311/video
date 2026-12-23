"""Chạy bằng Python của venv-tts (có vieneu): đọc danh sách việc JSON, nhái giọng Đô/Xu từ file mẫu.
d:/DuyenNguyen/venv-tts/Scripts/python.exe giong_be.py jobs.json
Mỗi việc: {"text":..., "ref":..., "out":...}. Ghi WAV PCM16 ở tần số gốc của mô hình."""
import sys, json, time
import numpy as np, soundfile as sf
from vieneu import Vieneu

jobs = json.load(open(sys.argv[1], encoding="utf-8"))
v = Vieneu(); sr = v.sample_rate
t0 = time.time()
def voice_of(j):
    """Chất giọng của bé + (tùy chọn) cách nói của một giọng mẫu miền Nam."""
    emb, codes = v.encode_reference(j["ref"])
    if j.get("cach_noi") == "khong_ma":
        codes = None                                   # chỉ chất giọng, để mô hình tự nói tự nhiên
    elif j.get("cach_noi"):
        codes = v._preset_voices[v.resolve_voice_name(j["cach_noi"])]["codes"]
    return {"speaker_emb": emb, "codes": codes}

for i, j in enumerate(jobs):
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
