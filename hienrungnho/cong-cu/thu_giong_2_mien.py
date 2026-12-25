"""Thử giọng kể hai miền trên cùng một đoạn lời.
python cong-cu/thu_giong_2_mien.py doc <giọng,giọng>   -> đọc 2 lần mỗi đoạn vào giong/thu/2-mien/_tho
python cong-cu/thu_giong_2_mien.py ghep                -> chọn lần đọc đúng chữ và có lên xuống nhất, ghép ra mp3
"""
import sys, re, json, subprocess, difflib, os
from pathlib import Path
import numpy as np, soundfile as sf
GOC = Path(__file__).resolve().parent.parent; RA = GOC / "giong/thu/2-mien"; THO = RA / "_tho"
NAM = ["Hồi nhỏ, chiều nào hai anh em cũng ngồi ngoài hiên... đợi tiếng xe của ba.",
       "Có bữa, mình thấy ba đứng ngoài ngõ thiệt lâu. Ba lau mặt, phủi áo, rồi mới cười, bước vô nhà.",
       "Lớn lên, mình mới hiểu... Ba để cái mệt lại ngoài ngõ, chỉ đem nụ cười về cho tụi mình.",
       "Tối nay, gọi cho ba nha. Hỏi một câu thôi... ba ăn cơm chưa?"]
BAC = ["Hồi bé, chiều nào hai anh em cũng ngồi ngoài hiên... đợi tiếng xe của bố.",
       "Có hôm, mình thấy bố đứng ngoài ngõ rất lâu. Bố lau mặt, phủi áo, rồi mới cười, bước vào nhà.",
       "Lớn lên, mình mới hiểu... Bố để cái mệt lại ngoài ngõ, chỉ mang nụ cười về cho chúng mình.",
       "Tối nay, gọi cho bố nhé. Hỏi một câu thôi... bố ăn cơm chưa?"]
# tên: (lời, chất giọng, cách nói, độ biến hóa). ref = mẫu giọng Mẹ, không có thì dùng giọng có sẵn
GIONG = {
 "0-cach-cu":            (NAM, "me_ref_c.wav", "Thục Đoan", .75),
 "nam-1-me-tu-nhien":    (NAM, "me_ref_b.wav", None, .85),
 "nam-2-me-ke-chuyen":   (NAM, "me_ref_b.wav", "Kim Thanh", .85),
 "nam-3-kim-thanh":      (NAM, None, "Kim Thanh", .85),
 "nam-4-my-duyen":       (NAM, None, "Mỹ Duyên", .85),
 "bac-1-me-giong-bac":   (BAC, "me_ref_b.wav", "Ngọc Linh", .85),
 "bac-2-ngoc-linh":      (BAC, None, "Ngọc Linh", .85),
 "bac-3-quynh-anh":      (BAC, None, "Quỳnh Anh", .85),
 "bac-4-ngoc-huyen":     (BAC, None, "Ngọc Huyền", .85)}

def doc(ten):
    from vieneu import Vieneu
    v = Vieneu(); sr = v.sample_rate
    for t in ten:
        loi, ref, cach, temp = GIONG[t]
        if ref:
            emb, codes = v.encode_reference(str(GOC / "giong" / ref))
            if cach: codes = v._preset_voices[v.resolve_voice_name(cach)]["codes"]
            voice = {"speaker_emb": emb, "codes": codes}
        else: voice = cach
        for i, l in enumerate(loi):
            for k in range(2):
                f = THO / f"{t}_{i}_{k}.wav"
                if f.exists(): continue
                a = np.asarray(v.infer(l, voice=voice, temperature=temp, silence_p=.35), dtype=np.float32).ravel()
                sf.write(f, a, sr)
        print("xong", t, flush=True)

def ghep(chon):
    import librosa
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
    chu = lambda s: re.sub(r"[^\w ]", "", s.lower()).split()
    for t in chon:
        loi = GIONG[t][0]
        out, ghi = [], []
        for i, l in enumerate(loi):
            ung = []
            for k in range(2):
                f = THO / f"{t}_{i}_{k}.wav"
                if not f.exists(): continue
                a, sr = sf.read(f, dtype="float32"); y = librosa.resample(a, orig_sr=sr, target_sr=16000)
                nghe = " ".join(s.text for s in m.transcribe(y, language="vi", beam_size=1)[0])
                dung = difflib.SequenceMatcher(None, chu(l), chu(nghe)).ratio()
                p = librosa.yin(y, fmin=90, fmax=450, sr=16000, hop_length=320, frame_length=1024)
                r = librosa.feature.rms(y=y, hop_length=320)[0][:len(p)]; p = p[:len(r)][r > r.max() * .15]
                len_xuong = float(np.std(12 * np.log2(p / np.median(p))))
                ung.append((round(dung, 1), min(len_xuong, 4.5), a, dung, nghe))
            b = max(ung, key=lambda x: (x[0], x[1])); a = b[2]
            ghi.append((round(b[3], 2), round(b[1], 1), b[4].strip()))
            on = np.where(np.abs(a) > np.abs(a).max() * .03)[0]; a = a[max(0, on[0] - 1500):on[-1] + 6000].copy()
            n = 1200; a[:n] *= np.linspace(0, 1, n); a[-n:] *= np.linspace(1, 0, n)
            out += [a / (np.sqrt((a ** 2).mean()) + 1e-6) * .08, np.zeros(int(sr * (.32 if t[0] == "0" else [.8, 1.1, 1.2, .6][i])), np.float32)]
        tmp = THO / f"{t}.wav"; sf.write(tmp, np.concatenate(out), sr, subtype="FLOAT")
        fx = ("" if t[0] == "0" else "atempo=0.95,") + ("highpass=f=70,equalizer=f=200:t=q:w=1:g=1.5,equalizer=f=7500:t=q:w=2:g=-2,"
              "acompressor=threshold=-18dB:ratio=1.6:attack=20:release=250,aecho=0.9:0.5:38|71:0.06|0.04,loudnorm=I=-16:TP=-1.5:LRA=11")
        subprocess.run(["C:/Python311/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe", "-y", "-loglevel", "error", "-i", str(tmp), "-af", fx, "-ar", "48000", "-b:a", "192k", str(RA / f"{t}.mp3")], check=True)
        print(t, round(len(np.concatenate(out)) / sr, 1), "s", ghi, flush=True)

if __name__ == "__main__": doc(sys.argv[2].split(",")) if sys.argv[1] == "doc" else ghep(sys.argv[2].split(",") if len(sys.argv) > 2 else list(GIONG))
