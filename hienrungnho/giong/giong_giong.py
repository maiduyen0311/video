"""Đo độ giống giọng (cosine CAM++) giữa từng file thử và giọng gốc."""
import sys, glob, torch, torchaudio, numpy as np
sys.path.insert(0, "D:/DuyenNguyen/seed-vc")
from modules.campplus.DTDNN import CAMPPlus
m = CAMPPlus(feat_dim=80, embedding_size=192)
m.load_state_dict(torch.load("D:/DuyenNguyen/seed-vc/campplus_cn_common.bin", map_location="cpu")); m.eval()
def emb(f):
    import soundfile as sf
    w, sr = sf.read(f, dtype="float32")
    if w.ndim > 1: w = w.mean(1)
    w = torch.from_numpy(w)[None]
    w = torchaudio.functional.resample(w, sr, 16000)
    fb = torchaudio.compliance.kaldi.fbank(w, num_mel_bins=80, dither=0, sample_frequency=16000)
    fb = fb - fb.mean(0, keepdim=True)
    with torch.no_grad(): e = m(fb[None])[0]
    return e / e.norm()
ref = emb(sys.argv[1])
for f in sorted(glob.glob(sys.argv[2])):
    print(f"{float(ref @ emb(f)):.3f}  {f}")
