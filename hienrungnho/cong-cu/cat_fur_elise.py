"""Cắt Für Elise dài 72 giây chỉ gồm giai điệu chính: hết đoạn chính thì quay lại câu trước, bỏ đoạn giữa mạnh. Lọc ù nền theo mẫu 1,5 giây đầu."""
import numpy as np, soundfile as sf, librosa, sys
a, s = sf.read('nhac/beethoven-fur-elise.ogg'); y = a.mean(1)
N, H = 4096, 1024
def loc(x):
    S = librosa.stft(x, n_fft=N, hop_length=H); n = np.sqrt((np.abs(S[:, int(.4*s/H):int(1.6*s/H)])**2).mean(1, keepdims=True))
    g = np.clip(1 - (1.6*n/(np.abs(S)+1e-9))**2, .2, 1); return librosa.istft(S*g, hop_length=H, length=len(x))
b = np.stack([loc(a[:, c]) for c in range(a.shape[1])], 1)
on = librosa.onset.onset_detect(y=y[:70*s], sr=s, hop_length=256, units='time', backtrack=True)
print('nốt 39-43:', on[(on > 39) & (on < 43)].round(2)); print('nốt 57.5-61.5:', on[(on > 57.5) & (on < 61.5)].round(2))
print('ù nền dB', *(round(20*np.log10(z[int(.4*s):int(1.6*s)].std()), 1) for z in (a, b)))
if len(sys.argv) > 2:
    ra, vao = map(float, sys.argv[1:3]); k = int(.03*s); i, j = int(ra*s), int(vao*s); w = np.linspace(0, 1, k)[:, None]
    z = np.concatenate([b[int(1.95*s):i], b[i:i+k]*(1-w) + b[j:j+k]*w, b[j+k:j+int(20*s)]])[:72*s]
    sf.write('nhac/fur-elise-72s.wav', z, s); print('điểm nối trong video', round(ra-1.95, 2), 'dài', len(z)/s)
