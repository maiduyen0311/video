"""Nhạc nền tự tổng hợp (không bản quyền): hộp nhạc + đệm êm + tiếng dế (tùy chọn) + vài hiệu ứng.
python cong-cu/tao_nhac.py studio/public/tap/tap03   -> nhac.wav, sfx_tach.wav, sfx_phut.wav, sfx_ting.wav
Độ dài lấy theo timeline.json. Kiểu nhạc: timeline["nhac"] = nhac_dem | nhac_ngay
"""
import sys, json
from pathlib import Path
import numpy as np, soundfile as sf

SR = 48000
d = Path(sys.argv[1]); tl = json.load(open(d / "timeline.json", encoding="utf-8"))
total = tl["total"] + 0.5; kieu = tl.get("nhac") or "nhac_dem"
rng = np.random.default_rng(7)
N = int(SR * total); t = np.arange(N) / SR
mix = np.zeros((N, 2), np.float32)


def note(f, dur, amp, kind="box"):
    n = int(SR * dur); tt = np.arange(n) / SR
    if kind == "box":     # hộp nhạc: sine + bồi âm, tắt dần nhanh
        y = (np.sin(2*np.pi*f*tt) + 0.35*np.sin(2*np.pi*2*f*tt)*np.exp(-tt*6) + 0.12*np.sin(2*np.pi*3.01*f*tt)*np.exp(-tt*9)) * np.exp(-tt*2.6)
        y *= np.minimum(1, tt / 0.004)
    else:                 # đệm: sine mềm, vào ra chậm
        y = (np.sin(2*np.pi*f*tt) + 0.3*np.sin(2*np.pi*f*1.003*tt) + 0.15*np.sin(2*np.pi*2*f*tt))
        y *= np.minimum(1, tt/0.8) * np.minimum(1, (dur - tt)/0.9)
    return (y * amp).astype(np.float32)


def put(y, at, pan=0.0):
    s = int(at * SR); e = min(N, s + len(y))
    if s >= N: return
    mix[s:e, 0] += y[:e-s] * (1 - pan) ; mix[s:e, 1] += y[:e-s] * (1 + pan)


hz = lambda m: 440 * 2 ** ((m - 69) / 12)
bpm = 68 if kieu == "nhac_dem" else 84
beat = 60 / bpm
# I – vi – IV – V (Đô trưởng), mỗi hợp âm 4 phách
chords = [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]]
melody = [[72, 76, 79, 76], [69, 72, 76, 74], [72, 69, 65, 69], [71, 74, 67, 71],
          [76, 74, 72, 74], [72, 69, 72, 76], [77, 76, 72, 69], [71, 67, 71, 74]]
bar = 0; at = 1.2
while at < total:
    ch = chords[bar % 4]
    for m in ch:   # đệm
        put(note(hz(m - 12), beat * 4 + 0.6, 0.05, "pad"), at, pan=rng.uniform(-.3, .3))
    mel = melody[bar % 8]
    for k in range(4):     # giai điệu hộp nhạc, thỉnh thoảng nghỉ cho thoáng
        if rng.random() < 0.12 and k: continue
        put(note(hz(mel[k]), 2.2, 0.075), at + k * beat + rng.uniform(0, 0.02), pan=rng.uniform(-.4, .4))
        if k % 2 == 1:
            put(note(hz(ch[k % 3] + 12), 1.6, 0.03), at + k * beat + beat / 2, pan=rng.uniform(-.5, .5))
    bar += 1; at += beat * 4

# vang mềm: vài lớp trễ giảm dần
wet = np.zeros_like(mix)
for dl, g in [(0.083, .32), (0.131, .26), (0.197, .2), (0.29, .14), (0.43, .09)]:
    k = int(dl * SR); wet[k:, 0] += mix[:-k, 1] * g; wet[k:, 1] += mix[:-k, 0] * g
mix += wet

if kieu == "nhac_dem":   # tiếng dế: tiếng rít 4.3kHz theo nhịp, rất nhỏ
    for c in range(3):
        f0 = 4200 + c * 260; rate = 3.1 + c * 0.7; ph = rng.uniform(0, 6)
        env = (np.sin(2*np.pi*rate*t + ph) > 0.55).astype(np.float32)
        env *= (np.sin(2*np.pi*0.07*t + ph) > -0.2)
        env = np.convolve(env, np.ones(200) / 200, "same")
        y = np.sin(2*np.pi*f0*t) * np.sin(2*np.pi*38*t) * env * 0.012
        mix[:, c % 2] += y.astype(np.float32)

# mở/tắt dần
fade = np.minimum(1, t / 2.5) * np.minimum(1, (total - t) / 3.0)
mix *= fade[:, None]
mix /= max(1e-6, np.abs(mix).max()) / 0.7
sf.write(d / "nhac.wav", mix, SR, subtype="PCM_16")

# hiệu ứng ngắn
def sfx(name, y): sf.write(d / name, (y / np.abs(y).max() * 0.6).astype(np.float32), SR, subtype="PCM_16")
n = int(SR * 0.08); tt = np.arange(n) / SR
sfx("sfx_tach.wav", rng.normal(0, 1, n) * np.exp(-tt * 90) + np.sin(2*np.pi*1800*tt) * np.exp(-tt * 120))
n = int(SR * 0.5); tt = np.arange(n) / SR
sfx("sfx_phut.wav", np.sin(2*np.pi*(320 * np.exp(-tt*5))*tt) * np.exp(-tt * 7) + rng.normal(0, .15, n) * np.exp(-tt*20))
n = int(SR * 1.5); tt = np.arange(n) / SR
sfx("sfx_ting.wav", sum(np.sin(2*np.pi*f*tt) * np.exp(-tt * (3 + i)) / (i + 1) for i, f in enumerate([1568, 2093, 2637])))
print("Xong nhạc", d, f"{total:.1f}s")
