"""Làm ấm bản đã đổi chất giọng + đo: hoan_thien_giong.py <nhãn> <tên file ra>   (python venv-tts)"""
import sys, glob, subprocess, numpy as np, librosa
from pathlib import Path
RA = Path(__file__).resolve().parent.parent / "giong/thu/2-mien"; THO = RA / "_tho"
n, ten = sys.argv[1:3]; vc = glob.glob(str(THO / f"vc-{n}" / "*.wav"))[0]
FF = "C:/Python311/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"
fx = ("atempo=0.95,highpass=f=70,equalizer=f=200:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1.2:g=1,equalizer=f=7500:t=q:w=2:g=-1.5,"
      "acompressor=threshold=-18dB:ratio=1.6:attack=20:release=250,aecho=0.9:0.5:38|71:0.05|0.03,loudnorm=I=-16:TP=-1.5:LRA=11")
subprocess.run([FF, "-y", "-loglevel", "error", "-i", vc, "-af", fx, "-ar", "48000", "-b:a", "192k", str(RA / f"{ten}.mp3")], check=True)
def f0(f):
    y, _ = librosa.load(f, sr=16000)
    p, v, _ = librosa.pyin(y, fmin=90, fmax=450, sr=16000, hop_length=320, frame_length=1024); return p
a, b = f0(THO / f"nen-{n}.wav"), f0(vc); k = min(len(a), len(b)); a, b = a[:k], b[:k]; ok = ~np.isnan(a) & ~np.isnan(b)
la, lb = np.log2(a[ok]), np.log2(b[ok])
print(ten, "| cao độ nền", round(np.nanmedian(a)), "-> mới", round(np.nanmedian(b)), "Hz | giữ nhấn nhá (1 = y hệt)", round(float(np.corrcoef(la, lb)[0, 1]), 2),
      "| độ lên xuống", round(float(np.std(12 * la)), 1), "->", round(float(np.std(12 * lb)), 1))
from faster_whisper import WhisperModel
print("   nghe:", " ".join(s.text.strip() for s in WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2).transcribe(vc, language="vi", beam_size=1)[0]))
