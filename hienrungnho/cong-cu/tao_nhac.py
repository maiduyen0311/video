"""Nhạc nền tự tổng hợp (không bản quyền): hộp nhạc + đệm êm + tiếng dế (tùy chọn) + vài hiệu ứng.
python cong-cu/tao_nhac.py studio/public/tap/tap03   -> nhac.wav, sfx_tach.wav, sfx_phut.wav, sfx_ting.wav
Độ dài lấy theo timeline.json. Kiểu nhạc: timeline["nhac"] = nhac_dem | nhac_ngay | nhac_hien (đàn gảy chậm + gió, chim, ếch nhái theo cảnh của Tập 1)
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

if kieu == "nhac_hien":   # tập mái hiên: đàn gảy chậm, thưa, chừa chỗ cho gió và chim
    mix[:] = 0
    def gay(f, amp, dur=3.6):     # dây đàn: bồi âm cao tắt nhanh hơn bồi âm trầm
        tt = np.arange(int(SR * dur)) / SR
        y = sum(np.sin(2*np.pi*f*h*tt) * np.exp(-tt * (1.1 + 0.9*h)) / h**1.3 for h in range(1, 7))
        return (y * np.minimum(1, tt / 0.003) * np.minimum(1, (dur - tt) / 0.3) * amp).astype(np.float32)
    beat = 60 / 60; at = 0.8; bar = 0
    while at < total:
        ch = chords[bar % 4]
        for m in ch: put(note(hz(m - 12), beat * 4 + 0.8, 0.028, "pad"), at, pan=rng.uniform(-.3, .3))
        for k, m in enumerate([ch[0] - 12, ch[2] - 12, ch[1], ch[2]]):
            put(gay(hz(m), 0.075), at + k * beat + rng.uniform(0, .025), pan=-0.2)
        if bar % 2 == 0:          # giai điệu chỉ vang lên một ô nhịp, rồi nghỉ một ô
            for k in (0, 1, 2):
                put(gay(hz(melody[bar % 8][k]), 0.085, 4.2), at + (k + .5) * beat + rng.uniform(0, .03), pan=0.25)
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

if kieu == "nhac_hien":   # tiếng ngoài hiên, đặt theo cảnh: bước qua cửa mới có gió + chim, chiều xuống thì ếch nhái
    moc = {s["canh"]: s for s in tl["scenes"]}
    def khoang(a, b, mem=1.5):    # 1 trong đoạn từ cảnh a tới cảnh b, vuốt mềm hai đầu
        if a not in moc or b not in moc: return np.zeros(N, np.float32)
        s, e = moc[a]["start"], moc[b]["end"]
        return (np.clip((t - s) / mem, 0, 1) * np.clip((e - t) / mem, 0, 1)).astype(np.float32)
    ngay, chieu = khoang("HienNha", "HoaRa"), khoang("TrichThachLam", "HoaRa")
    xuc = khoang("LanCuoi", "HoaRa")      # đoạn cảm xúc: ếch nhái lùi ra xa, chừa chỗ cho giọng và đàn
    X = np.fft.rfft(rng.normal(0, 1, N)); fr = np.fft.rfftfreq(N, 1 / SR)      # gió: ồn lọc thấp, phập phồng
    gio = np.fft.irfft(X * (fr > 90) / (1 + (fr / 380) ** 2), N); gio /= np.abs(gio).max()
    gio *= 0.10 * (0.55 + 0.45 * np.sin(2*np.pi*0.11*t)) * ngay
    mix += gio[:, None].astype(np.float32)
    if "DocSach" in moc:     # mưa ngoài cửa kính: ồn dải giữa, hai kênh lệch nhau, thêm giọt lộp độp
        mua = khoang("DocSach", "DocSach", 1.2)
        for c in range(2):
            y = np.fft.irfft(np.fft.rfft(rng.normal(0, 1, N)) * (fr > 350) / (1 + (fr / 2600) ** 2), N); y /= np.abs(y).max()
            mix[:, c] += (y * .075 * (.85 + .15 * np.sin(2*np.pi*.17*t + c)) * mua).astype(np.float32)
        for at in np.arange(moc["DocSach"]["start"] + .5, moc["DocSach"]["end"] - .5, .16):
            tt = np.arange(int(SR * .05)) / SR; f0 = rng.uniform(700, 1900)
            put((np.sin(2*np.pi*f0*tt) * np.exp(-tt * 95) * rng.uniform(.003, .012)).astype(np.float32), at + rng.uniform(0, .15), rng.uniform(-.8, .8))
    at = 0.0
    while at < total:             # chim: vài tiếng chíp ngắn, thưa
        i = min(N - 1, int(at * SR)); g = ngay[i] * (1 - chieu[i])
        if g > 0.3:
            pan = rng.uniform(-.7, .7); f0 = rng.uniform(2600, 3600)
            for k in range(rng.integers(2, 5)):
                tt = np.arange(int(SR * .09)) / SR
                put((np.sin(2*np.pi*(f0*tt + 5200*tt**2)) * np.sin(np.pi*tt/.09)**2 * .012 * g).astype(np.float32), at + k * .15, pan)
        at += rng.uniform(1.4, 3.4)
    for c, (f0, nhip) in enumerate([(310, 1.35), (420, 1.05), (365, 1.7)]):    # ếch nhái xa xa
        y = np.sin(2*np.pi*f0*t) * (np.sin(2*np.pi*27*t) > 0) * np.clip(np.sin(2*np.pi*t/nhip + c*2), 0, 1) ** 3
        mix[:, c % 2] += (np.convolve(y, np.ones(90) / 90, "same") * 0.03 * chieu * (1 - .65 * xuc)).astype(np.float32)

if kieu == "nhac_hien":   # khoét 6 dB quanh 2 kHz: nhường dải rõ chữ cho giọng kể
    fq = np.fft.rfftfreq(N, 1 / SR); hs = 10 ** (-6 / 20 * np.exp(-(np.log2(np.maximum(fq, 1) / 2000) / 1.1) ** 2))
    for c in range(2): mix[:, c] = np.fft.irfft(np.fft.rfft(mix[:, c]) * hs, N)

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
n = int(SR * 1.6); tt = np.arange(n) / SR      # cửa thần: gió hút + chuông lấp lánh
sfx("sfx_cua.wav", np.convolve(rng.normal(0, 1, n), np.ones(40) / 40, "same") * np.sin(np.pi * tt / 1.6) ** 2 * 1.6
    + sum(np.sin(2*np.pi*f*tt) * np.clip((tt - i*.12) / .02, 0, 1) * np.exp(-np.clip(tt - i*.12, 0, 9) * 4) * .12 for i, f in enumerate([1047, 1319, 1568, 2093, 2637])))
print("Xong nhạc", d, f"{total:.1f}s")
