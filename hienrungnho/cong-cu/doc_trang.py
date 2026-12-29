"""Đọc bằng giọng Trang (nhái trên máy từ giong/Trang-voice.wav). Hai bước tách riêng cho đỡ tốn RAM:
  D:/DuyenNguyen/venv-tts/Scripts/python.exe cong-cu/doc_trang.py doc  <loi.json> <thư mục>   -> 3 lần mỗi câu
  D:/DuyenNguyen/venv-tts/Scripts/python.exe cong-cu/doc_trang.py chon <loi.json> <thư mục>   -> chọn lần đúng chữ nhất: cau<n>.wav"""
import sys, json, re, difflib, time, numpy as np, soundfile as sf
from pathlib import Path
loi = json.load(open(sys.argv[2], encoding="utf-8")); ra = Path(sys.argv[3]); LAN = 3
MAU, TU, DEN = (sys.argv[4], float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (Path(__file__).resolve().parent.parent / "giong/Trang-voice.wav", 20.45, 28.4)   # doi mau: doc <loi.json> <thu muc> <mau.wav> <tu giay> <den giay>
if sys.argv[1] == "doc":
    from vieneu import Vieneu
    a, sr = sf.read(MAU, dtype="float32")
    sf.write(ra / "_ref.wav", a[int(TU * sr):int(DEN * sr)], sr)      # đoạn tình cảm nhất, 8 giây
    v = Vieneu(); emb, codes = v.encode_reference(str(ra / "_ref.wav"), denoise=False)
    for i, l in enumerate(loi):
        for k in range(LAN):
            if (ra / f"{i}_{k}.wav").exists(): continue
            t = time.time(); b = np.asarray(v.infer(l, voice={"speaker_emb": emb, "codes": codes}, temperature=.6 if len(sys.argv) > 6 else .75, silence_p=.3), dtype=np.float32).ravel()
            sf.write(ra / f"{i}_{k}.wav", b, v.sample_rate); print(i, k, f"{len(b)/v.sample_rate:.1f}s, mất {time.time()-t:.0f}s", flush=True)
else:
    import librosa
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=6); chu = lambda s: re.sub(r"[^\w ]", "", s.lower()).split()
    for i, l in enumerate(loi):
        ung = []
        for k in range(LAN):
            b, S = sf.read(ra / f"{i}_{k}.wav", dtype="float32"); y = librosa.resample(b, orig_sr=S, target_sr=16000)
            nghe = " ".join(s.text for s in m.transcribe(y, language="vi", beam_size=2)[0])
            p = librosa.yin(y, fmin=90, fmax=450, sr=16000, hop_length=320, frame_length=1024); r = librosa.feature.rms(y=y, hop_length=320)[0][:len(p)]; p = p[:len(r)][r > r.max() * .15]
            ung.append((round(difflib.SequenceMatcher(None, chu(l), chu(nghe)).ratio(), 2), min(4.0, float(np.std(12 * np.log2(p / np.median(p))))), k, b, nghe))
        DEU = "deu" in sys.argv   # "deu": kiểu đọc sách, chọn lần lên xuống vừa phải; mặc định chọn lần nhiều cảm xúc nhất
        ung.sort(key=lambda x: (x[0], -abs(x[1] - 3) if DEU else x[1]), reverse=True); _, _, k, b, nghe = ung[0]
        on = np.where(np.abs(b) > np.abs(b).max() * .03)[0]; b = b[max(0, on[0] - 1500):on[-1] + 6000].copy(); b[:1000] *= np.linspace(0, 1, 1000); b[-3000:] *= np.linspace(1, 0, 3000)
        sf.write(ra / f"cau{i}.wav", b, S); print(i, "lần", k, [u[0] for u in ung], f"{len(b)/S:.1f}s |", nghe.strip(), flush=True)
