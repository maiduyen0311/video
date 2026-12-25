"""Chọn lần đọc đúng chữ nhất cho mỗi đoạn, nối thành một file nền: chon_nen.py <nhãn>"""
import sys, re, difflib, numpy as np, soundfile as sf, librosa
from pathlib import Path
from faster_whisper import WhisperModel
sys.path.insert(0, str(Path(__file__).parent))
THO = Path(__file__).resolve().parent.parent / "giong/thu/2-mien/_tho"; n = sys.argv[1]
src = (Path(__file__).parent / "doc_nen.py").read_text(encoding="utf-8")
LOI = re.findall(r'"([^"]{30,})"', src.split("LOI = [")[1].split("]\n")[0])
assert len(LOI) == 4
chu = lambda s: re.sub(r"[^\w ]", "", s.lower()).split()
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2); out = []
for i, l in enumerate(LOI):
    ung = []
    for k in range(3):
        a, sr = sf.read(THO / f"nen-{n}_{i}_{k}.wav", dtype="float32"); y = librosa.resample(a, orig_sr=sr, target_sr=16000)
        nghe = " ".join(s.text for s in m.transcribe(y, language="vi", beam_size=1)[0])
        p = librosa.yin(y, fmin=90, fmax=450, sr=16000, hop_length=320, frame_length=1024); r = librosa.feature.rms(y=y, hop_length=320)[0][:len(p)]
        p = p[:len(r)][r > r.max() * .15]
        # nhấn vừa phải: phạt khi cao độ nhảy gắt giữa hai khung liền nhau
        gat = float(np.mean(np.abs(np.diff(12 * np.log2(p)))))
        ung.append((difflib.SequenceMatcher(None, chu(l), chu(nghe)).ratio(), -gat, a, nghe))
    b = max(ung, key=lambda x: (round(x[0], 1), x[1])); print(n, i, round(b[0], 2), round(-b[1], 2), b[3], flush=True)
    a = b[2]; on = np.where(np.abs(a) > np.abs(a).max() * .03)[0]; a = a[max(0, on[0] - 1500):on[-1] + 6000].copy()
    a[:1200] *= np.linspace(0, 1, 1200); a[-3000:] *= np.linspace(1, 0, 3000)
    out += [a / np.sqrt((a ** 2).mean()) * .08, np.zeros(int(sr * [.8, 1.1, 1.2, .5][i]), np.float32)]
sf.write(THO / f"nen-{n}.wav", np.concatenate(out), sr)
