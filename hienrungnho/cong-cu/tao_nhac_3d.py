"""Nhạc nền + tiếng mưa cho bản 3D Tập 1 (tự tổng hợp, không bản quyền).
python cong-cu/tao_nhac_3d.py studio/public/tap/tap01_3d 31
  -> nhac.wav (piano chậm La thứ + dây trầm + hộp nhạc xa + vang dài, buồn gợi nhớ, dâng ở đoạn ký ức, tắt dần cuối)
  -> mua.wav  (mưa rơi ngoài cửa sổ, 13 giây, tắt dần)
  -> lat_sach.wav (tiếng lật trang sách khẽ, ~1 giây)
"""
import sys
from pathlib import Path
import numpy as np, soundfile as sf

SR = 48000
d = Path(sys.argv[1]); d.mkdir(parents=True, exist_ok=True)
total = float(sys.argv[2]) if len(sys.argv) > 2 else 31.0
rng = np.random.default_rng(11)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)


def loc(x, lo=None, hi=None):
    """Lọc dải bằng FFT (lo/hi Hz)."""
    X = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(len(x), 1 / SR)
    g = np.ones_like(f)
    if hi: g *= 1 / np.sqrt(1 + (f / hi) ** 4)
    if lo: g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** 4)
    return np.fft.irfft(X * (g[:, None] if x.ndim > 1 else g), n=len(x), axis=0).astype(np.float32)


def vang(x, tre=0.23, fb=0.42, wet=0.35):
    """Tiếng vang đơn giản: vài đường trễ lệch trái/phải."""
    y = x.copy()
    for k, (dl, pan) in enumerate([(tre, 0), (tre * 1.37, 1), (tre * 1.81, 0), (tre * 2.43, 1)]):
        n = int(dl * SR); a = wet * fb ** k
        y[n:, pan] += x[:-n, pan] * a; y[n:, 1 - pan] += x[:-n, 1 - pan] * a * .6
    return y


# ---------------- Nhạc: piano chậm + dây trầm (cello) + vang dài, La thứ, sâu lắng ----------------
N = int(SR * total); t = np.arange(N) / SR
mix = np.zeros((N, 2), np.float32)


def put(y, at, pan=0.0):
    s = int(at * SR); e = min(N, s + len(y))
    if s >= N or e <= s: return
    mix[s:e, 0] += y[:e - s] * (1 - pan); mix[s:e, 1] += y[:e - s] * (1 + pan)


def piano(f, dur, amp):
    """Phím đàn mềm: nhiều bồi âm hơi lệch, bồi cao tắt nhanh, búa đàn dịu."""
    n = int(SR * dur); tt = np.arange(n) / SR
    y = np.zeros(n)
    for k, (a, dk) in enumerate([(1, .9), (.45, 1.6), (.22, 2.4), (.12, 3.3), (.06, 4.5)], 1):
        y += a * np.sin(2 * np.pi * f * k * (1 + .0004 * k * k) * tt) * np.exp(-tt * dk * (1 + f / 900))
    y *= np.minimum(1, tt / .008)
    y[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR))
    return (y * amp).astype(np.float32)


def day(f, dur, amp, vao=1.8):
    """Đàn dây: vài dây hơi lệch tần số, rung nhẹ, vào ra chậm."""
    n = int(SR * dur); tt = np.arange(n) / SR
    vib = 1 + .003 * np.sin(2 * np.pi * 5.2 * tt) * np.minimum(1, tt / 1.5)
    y = sum(np.sin(2 * np.pi * f * d * vib * tt + ph) for d, ph in [(1, 0), (1.0025, 1.3), (.9978, 2.1)])
    y += .35 * np.sin(2 * np.pi * 2 * f * vib * tt) + .12 * np.sin(2 * np.pi * 3 * f * tt)
    y *= np.minimum(1, tt / vao) * np.minimum(1, (dur - tt) / 1.6)
    return (y * amp / 3).astype(np.float32)


bpm = 50; beat = 60 / bpm; bar = 4 * beat
# Am – Em – F – C – Dm – Am – Bb – E: buồn, gợi nhớ (Bb là chỗ "nhói" nhẹ trước khi về E)
chords = [[57, 60, 64], [52, 55, 59], [53, 57, 60], [48, 52, 55], [50, 53, 57], [45, 48, 52], [46, 50, 53], [52, 56, 59]]
melody = [[(0, 76, 3), (3, 74, 1)], [(0, 71, 2), (2, 72, 1), (3, 71, 1)], [(0, 69, 3), (3, 72, 1)], [(0, 67, 4)],
          [(0, 69, 2), (2, 65, 2)], [(0, 64, 3), (3, 60, 1)], [(0, 62, 2), (2, 65, 2)], [(0, 64, 4)]]


def hop_nhac(f, amp):
    """Hộp nhạc xa xa: tiếng ting trong, tắt nhanh."""
    n = int(SR * 2.5); tt = np.arange(n) / SR
    y = (np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * 4.07 * f * tt) * np.exp(-tt * 9)) * np.exp(-tt * 2.2)
    return (y * np.minimum(1, tt / .003) * amp).astype(np.float32)


i = 0; at = 0.0
while at < total - 1:
    ch = chords[i % len(chords)]
    put(day(hz(ch[0] - 24), bar + 1.4, .16), at, pan=-.1)              # cello trầm giữ nốt gốc
    for n_ in ch: put(day(hz(n_), bar + 1.4, .045), at, pan=(n_ % 3 - 1) * .3)
    for k, nn in enumerate([ch[0] - 12, ch[2] - 12, ch[1], ch[2]]):   # rải hợp âm piano thưa
        put(piano(hz(nn), 3.8, .045), at + k * beat + rng.uniform(0, .02), pan=-.2)
    if at >= 3.5:                                                       # giai điệu piano, đi xuống chậm
        for (b0, m, d_) in melody[i % len(melody)]:
            put(piano(hz(m), 2.8 + d_ * beat, .11), at + b0 * beat + rng.uniform(0, .02), pan=.15)
    if i % 2 == 1:                                                      # vài tiếng hộp nhạc như ký ức vọng lại
        for k, m in enumerate([ch[2] + 24, ch[1] + 24, ch[0] + 24]):
            put(hop_nhac(hz(m), .028), at + 2 * beat + k * beat * .5, pan=.5)
    at += bar; i += 1

# vang dài như phòng hòa nhạc nhỏ: nhân chập với đáp ứng xung giả 3 giây
L_ir = int(3.0 * SR); ti = np.arange(L_ir) / SR
ir = rng.standard_normal((L_ir, 2)) * np.exp(-ti * 2.3)[:, None]
ir = loc(ir.astype(np.float32), hi=5000); ir[0] = 0
n_fft = 1 << int(np.ceil(np.log2(N + L_ir)))
wet = np.stack([np.fft.irfft(np.fft.rfft(mix[:, c], n_fft) * np.fft.rfft(ir[:, c], n_fft), n_fft)[:N] for c in range(2)], 1)
mix = mix / (np.abs(mix).max() + 1e-6) + .55 * wet / (np.abs(wet).max() + 1e-6)

# nhỏ dưới tiếng mưa đầu phim, dâng ở ký ức, lắng xuống cuối
env = np.interp(t, [0, 3, 11, 21, 30, total - 4, total], [0, .5, .7, .95, 1, .9, 0])
mix *= env[:, None]
mix = mix / (np.abs(mix).max() + 1e-6) * .75
sf.write(d / "nhac.wav", mix.astype(np.float32), SR)

# ---------------- Mưa ----------------
L = 13.0; M = int(SR * L); tm = np.arange(M) / SR
w = rng.standard_normal((M, 2)).astype(np.float32)
mua = loc(w, lo=400, hi=5000) * .5 + loc(w, lo=2500, hi=11000) * .25        # mưa rào đều
mua += loc(rng.standard_normal((M, 2)).astype(np.float32), hi=250) * .5        # ù trầm ngoài trời
song = 1 + .25 * np.sin(2 * np.pi * .13 * tm) + .15 * np.sin(2 * np.pi * .31 * tm + 1)   # mưa dày thưa
mua *= song[:, None]
for _ in range(int(L * 38)):  # giọt mưa gõ lên kính, mái
    s = rng.integers(0, M - 2000); n = rng.integers(300, 1400); tt = np.arange(n) / SR
    g = rng.standard_normal(n) * np.exp(-tt * rng.uniform(60, 180)) * rng.uniform(.05, .35)
    g = np.convolve(g, np.ones(6) / 6, 'same')
    pan = rng.uniform(-.8, .8); mua[s:s + n, 0] += g * (1 - pan); mua[s:s + n, 1] += g * (1 + pan)
mua *= np.interp(tm, [0, .8, 10.0, L], [0, 1, 1, 0])[:, None]
mua = mua / (np.abs(mua).max() + 1e-6) * .8
sf.write(d / "mua.wav", mua.astype(np.float32), SR)
# ---------------- Lật sách ----------------
K = int(SR * 1.0); tk = np.arange(K) / SR
x = loc(rng.standard_normal((K, 2)).astype(np.float32), lo=900, hi=7000)
env = np.zeros(K)
for c, w, a in [(.12, .05, .5), (.26, .12, 1.0), (.42, .07, .6), (.55, .04, .3)]:   # sột... soạt... phập
    env += a * np.exp(-((tk - c) / w) ** 2)
env *= 1 + .5 * np.sin(2 * np.pi * 37 * tk) ** 2       # sần sột giấy
lat = x * env[:, None]
lat = lat / (np.abs(lat).max() + 1e-6) * .6
sf.write(d / "lat_sach.wav", lat.astype(np.float32), SR)
print("ok", d / "nhac.wav", d / "mua.wav")
