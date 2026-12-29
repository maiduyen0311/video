"""Tập 10: ghép các lần đọc đã chọn thành ke.wav và ke.json (mốc từng câu). Chạy bằng python có soundfile, imageio_ffmpeg."""
import json, subprocess, numpy as np, soundfile as sf, imageio_ffmpeg
from tap10_giong import LOI, RA
from pathlib import Path
P = Path(__file__).resolve().parent.parent / "studio/public/tap/tap10_cam"; CHON = [2, 1, 2, 2, 0, 0, 0, 3, 4, 1, 2, 1, 1, 3]
NGHI = [1.0, .8, .45, .8, 1.0, .45, .8, 1.1, .7, 1.1, 1.3, 1.0, .9, 0]; SR = 48000; t = .7; doan = []; moc = []
for i, k in enumerate(CHON):
    r = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-i", str(RA / f"moi-Thanh Bình_{i:02d}_{k}.wav"), "-af", "atempo=0.92,highpass=f=70", "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True)
    a = np.frombuffer(r.stdout, np.float32).copy(); on = np.where(np.abs(a) > np.abs(a).max() * .03)[0]; a = a[max(0, on[0] - 2400):on[-1] + 4800]; a[:480] *= np.linspace(0, 1, 480); a[-2400:] *= np.linspace(1, 0, 2400)
    v = a[np.abs(a) > np.abs(a).max() * .05]; a *= .1 / np.sqrt((v ** 2).mean()); moc.append([round(t, 3), round(t + len(a) / SR, 3)]); doan.append((t, a)); t += len(a) / SR + NGHI[i]
dai = round(t + 4.2, 1); y = np.zeros(int(dai * SR), np.float32)
for s, a in doan: j = int(s * SR); y[j:j + len(a)] += a
sf.write(P / "ke.wav", y / np.abs(y).max() * .9, SR); json.dump(dict(dai=dai, cau=[[*m, l] for m, l in zip(moc, LOI)]), open(P / "ke.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(dai, moc)
