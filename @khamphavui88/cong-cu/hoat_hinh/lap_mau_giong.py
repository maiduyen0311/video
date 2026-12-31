"""Lập lại mẫu giọng của bộ DOXU_BO=8 (tập 05) từ hai bản thu trong giong-doc/. Chạy ở thư mục @khamphavui88:
venv-tts/python cong-cu/hoat_hinh/lap_mau_giong.py [thư mục ra, mặc định cong-cu/giong]
Chỉ cắt đoạn mẫu, không chỉnh âm. File đã có thì bỏ qua."""
import os, sys, tempfile, numpy as np, soundfile as sf
from vieneu import Vieneu
RA = sys.argv[1] if len(sys.argv) > 1 else "cong-cu/giong"; os.makedirs(RA, exist_ok=True)
MAU = {"khai_khang": ("khai_khang", 0, 10.44), "thuy_trang": ("thuy_trang", 6.62, 13.75), "thuy_trang_b": ("thuy_trang", 0, 6.35)}
v = Vieneu(); chuan = lambda x: np.asarray(x).ravel() / np.linalg.norm(x)
tam = os.path.join(tempfile.gettempdir(), "mau_giong_tam.wav")
for ten, (goc, a, b) in MAU.items():
    f = os.path.join(RA, ten + ".wav")
    if os.path.exists(f) and os.path.exists(f[:-4] + ".npz"): print("đã có", ten); continue
    x, sr = sf.read(f"giong-doc/{goc}.wav", dtype="float32"); doan = []
    for k in range(int(len(x) / sr // 7.5)):                 # chất giọng trung bình cả bản thu, để chấm độ giống
        sf.write(tam, x[int(k * 7.5 * sr):int((k + 1) * 7.5 * sr)], sr, subtype="PCM_16"); doan.append(chuan(v.encode_reference(tam, denoise=False)[0]))
    sf.write(f, x[int(a * sr):int(b * sr)], sr, subtype="PCM_16"); emb, codes = v.encode_reference(f, denoise=False)
    np.savez(f[:-4] + ".npz", emb=np.asarray(emb, np.float32).ravel(), codes=np.asarray(codes), R=chuan(np.mean(doan, 0)).astype(np.float32), du_giong=np.float64(.87)); print("xong", ten)
