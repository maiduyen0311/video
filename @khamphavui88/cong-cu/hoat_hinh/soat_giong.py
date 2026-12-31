"""Nghe lại từng câu của một tập, in các câu máy nghe lệch nhiều. venv-tts/python soat_giong.py <mã> <phần> <tổng phần> [ngưỡng]"""
import sys, re, json, difflib, soundfile as sf, librosa
from pathlib import Path
from faster_whisper import WhisperModel
ma, q, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); ng = float(sys.argv[4]) if len(sys.argv) > 4 else .85
A = Path(__file__).resolve().parents[2] / ma / "audio"; L = json.load(open(A / "timeline.json", encoding="utf-8"))["lines"]
a, sr = sf.read(A / f"{ma}-dai.wav", dtype="float32"); m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=3)
chu = lambda s: re.sub(r"[^\w ]", " ", s.lower()).split(); tong = 0
for i, l in enumerate(L):
    if i % n != q: continue
    y = librosa.resample(a[int((l["t0"] - .05) * sr):int((l["t1"] + .1) * sr)], orig_sr=sr, target_sr=16000)
    nghe = " ".join(s.text for s in m.transcribe(y, language="vi", beam_size=2)[0]).strip(); d = difflib.SequenceMatcher(None, chu(l["text"]), chu(nghe)).ratio(); tong += 1
    if d < ng: print(f"[{i}] {l['sec']} {l['t0']:.0f}s đúng {d:.2f} {len(chu(l['text']))/(l['t1']-l['t0']):.1f} chữ/s\n   viết: {l['text']}\n   nghe: {nghe}", flush=True)
print("đã soát", tong, "câu")
