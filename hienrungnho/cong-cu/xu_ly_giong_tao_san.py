"""Hoàn thiện file giọng tạo sẵn: thêm khoảng nghỉ, làm ấm nhẹ, ghép thử nhạc nền.
D:/DuyenNguyen/venv-tts/Scripts/python.exe cong-cu/xu_ly_giong_tao_san.py <giọng.wav> <tên ra> "5.8:0.4,12.1:0.5" [nhạc.wav]
  "giây:thêm" = chèn thêm chừng đó giây lặng tại giây đó của file gốc (phải nằm trong chỗ đang nghỉ)."""
import sys, subprocess
from pathlib import Path
import numpy as np, soundfile as sf
RA = Path(__file__).resolve().parent.parent / "giong/thu"; FF = "C:/Python311/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"
a, sr = sf.read(sys.argv[1], dtype="float32"); ten = sys.argv[2]; out, truoc = [], 0
for c in sys.argv[3].split(","):
    s, d = map(float, c.split(":")); i = int(s * sr)
    assert np.abs(a[i - sr // 50:i + sr // 50]).max() < .03, f"giây {s} đang có tiếng"
    out += [a[truoc:i], np.zeros(int(d * sr), np.float32)]; truoc = i
a = np.concatenate(out + [a[truoc:], np.zeros(int(1.5 * sr), np.float32)]); tho = RA / "_nghi.wav"; sf.write(tho, a, sr); dai = len(a) / sr
am = "highpass=f=65,equalizer=f=190:t=q:w=1:g=1.2,equalizer=f=7000:t=q:w=2:g=-1.2,aresample=48000,aecho=0.92:0.5:35|67:0.045|0.03,loudnorm=I=-16:TP=-1.5:LRA=14"
r = lambda *x: subprocess.run([FF, "-y", "-loglevel", "error", *map(str, x)], check=True)
giong = RA / f"{ten}.wav"; r("-i", tho, "-af", am, "-ar", 48000, "-ac", 1, giong)
r("-i", giong, "-b:a", "192k", RA / f"{ten}.mp3")
if len(sys.argv) > 4:
    r("-i", giong, "-i", sys.argv[4], "-filter_complex",
      f"[0]adelay=1500,apad=pad_dur=1.5,asplit[g][k];[1]atrim=0:{dai + 3},loudnorm=I=-25:TP=-3,aresample=48000,afade=t=in:d=1.5,afade=t=out:st={dai}:d=3[n];"
      "[n][k]sidechaincompress=threshold=0.03:ratio=2.5:attack=150:release=900[nn];[g][nn]amix=inputs=2:normalize=0:duration=shortest,alimiter=limit=0.8:level=false",
      "-b:a", "192k", RA / f"{ten}-nhac.mp3")
tho.unlink(); print(f"{ten}: {dai:.1f}s")
