"""Tập 8 "Chuyến tàu của Xu": ghép giọng Trang, nhạc và tiếng động. Giọng: giong/Trang_doan1.wav, Trang_doan2.wav.
  D:/DuyenNguyen/venv-tts/Scripts/python.exe cong-cu/tap08_tieng.py moc     -> mốc từng chữ: studio/src/tap08.json, giong.wav
  D:/DuyenNguyen/venv-tts/Scripts/python.exe cong-cu/tap08_tieng.py tron    -> trộn: tieng.wav"""
import sys, json, re, difflib, subprocess, numpy as np, soundfile as sf, librosa
from pathlib import Path
G = Path(__file__).resolve().parent.parent; T = next(G.glob("Tập 8*")) / "giong"; P = G / "studio/public/tap/tap08_tau"; J = G / "studio/src/tap08.json"
FF = __import__("shutil").which("ffmpeg") or __import__("imageio_ffmpeg").get_ffmpeg_exe(); SR = 48000
# Chữ trên hình; "|" tách từng lần hiện, "^" tách và nghỉ thêm để nhấn. Số chữ mỗi câu phải bằng loi-v3.json.
CHU = [
 "Ta giỏi chạy theo mọi thứ,|giỏi đến mức,^quên mất cả mình|đang thở ra sao.",
 "Nhưng bạn ơi, chậm lại,|đâu phải là tụt lại.^Chậm lại,|là để học cách nghỉ ngơi,|dù chỉ một nhịp thôi.",
 "Đó là điều|nhà sư Hàn Quốc Hae Min|gửi vào cuốn sách|Bước chậm lại giữa thế gian vội vã.",
 "Cuốn sách giống như|một chuyến tàu.^Mỗi chương là một ga,|và ở mỗi ga,|đều có điều thầy|muốn nhắn nhủ.",
 "Ga đầu tiên, nghỉ ngơi.",
 "Thầy vừa là nhà sư,|vừa là giảng viên đại học,|lúc nào cũng bận rộn.^Rồi thầy tự hỏi:^thế gian này đang bận,|hay lòng người đang bận?",
 "Và thầy nhận ra:",
 "Nếu bạn nghỉ ngơi,^thế gian này cũng sẽ nghỉ theo.",
 "Ga thứ hai, những mối quan hệ.",
 "Trong sách, thầy ví|người với người,|như ngồi quanh|một đống lửa.^Gần quá, thì bỏng.^Mà xa quá,|thì lại lạnh.^Giữ khoảng cách vừa đủ,|thì ai cũng thấy ấm.",
 "Ga thứ ba, tương lai.",
 "Có một bạn trẻ lo lắng,|vì thấy mình thua kém bạn bè.^Thầy khuyên: đời người|không phải cuộc đua với ai cả.^Đó là đường dài,^mỗi người chạy|với chính mình.",
 "Ga thứ tư, cuộc sống.",
 "Thầy viết, phần lớn cuộc đời|là những ngày rất bình thường.^Hạnh phúc, là tìm được niềm vui|ngay trong một bông hoa,^một bữa cơm nóng.",
 "Và ga thứ năm, tình yêu.",
 "Thầy nhắc rằng,|ai trong đời cũng từng|vấp ngã, và cô đơn.^Vì vậy, muốn thương người khác|cho trọn,^trước hết,^hãy dịu dàng|với chính bản thân mình.",
 "Khép cuốn sách lại,|tàu vẫn chạy,|thế gian vẫn vội.^Nhưng khi lòng người chậm lại,^sẽ thấy được|những điều trước giờ|đã vội vàng lướt qua.",
 "Còn bạn thì sao?^Hôm nay,|bạn muốn xuống ga nào?"
]
NGHI = [.6, .8, 1.5, .8, .45, .7, .3, 1.2, .45, .9, .45, .9, .45, .9, .5, 1.2, 1, 0]
LANG = .3                                   # giây nghỉ thêm ở mỗi dấu ^
TO = {}
gon = lambda s: re.sub(r"[^\w]", "", s.lower())
if sys.argv[1] == "moc":
    # Giọng Trang do chủ kênh tự tạo (hai đoạn): giữ nguyên tiếng, chỉ thêm khoảng lặng giữa các câu cho đủ NGHI.
    from faster_whisper import WhisperModel
    doc = lambda f: librosa.resample(sf.read(f)[0], orig_sr=sf.info(f).samplerate, target_sr=SR)
    rms = lambda x: np.sqrt((x[np.abs(x) > .02] ** 2).mean()); d1, d2 = (doc(T / f) for f in ("Trang_doan1.wav", "Trang_doan2.wav"))
    print(f"đoạn 1 {len(d1)/SR:.1f}s, đoạn 2 {len(d2)/SR:.1f}s, lệch to nhỏ {20*np.log10(rms(d2)/rms(d1)):.1f} dB"); d2 = d2 * rms(d1) / rms(d2)
    b = np.concatenate([d1, np.zeros(int(.3 * SR)), d2]); b = b * .09 / rms(b)
    m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=6); w = []
    for x, le in ((d1, 0), (d2, len(d1) / SR + .3)):
        w += [(gon(q.word), q.start + le) for g in m.transcribe(librosa.resample(x, orig_sr=SR, target_sr=16000), language="vi", word_timestamps=True)[0] for q in g.words]
    chu = [x for c in CHU for x in re.split(r"[|^ ]+", c)]; moc = [None] * len(chu)
    for k in difflib.SequenceMatcher(None, [gon(x) for x in chu], [x[0] for x in w], autojunk=False).get_matching_blocks():
        for q in range(k.size): moc[k.a + q] = float(w[k.b + q][1])
    print("khớp", sum(x is not None for x in moc), "/", len(chu), "| máy nghe:", " ".join(x[0] for x in w))
    print("không khớp:", [(q, chu[q]) for q in range(len(chu)) if moc[q] is None])
    biet = [(q, x) for q, x in enumerate(moc) if x is not None]; biet = ([(0, 0)] if biet[0][0] else []) + biet + [(len(chu), len(b) / SR)]
    moc = np.interp(range(len(chu)), *zip(*biet))
    # các khoảng lặng thật trong bản thu
    h = SR // 100; e = np.sqrt((b[:len(b) // h * h].reshape(-1, h) ** 2).mean(1)); im = e < .09 * 10 ** (-30 / 20); lang, q = [], 0
    while q < len(im):
        r = q
        while r < len(im) and im[r]: r += 1
        if r - q >= 8: lang.append((q / 100, r / 100))
        q = max(r, q + 1)
    dau, n = [], 0
    for i, c in enumerate(CHU): dau.append(n); n += len(re.split(r"[|^ ]+", c))
    ran = [(0.0, next(z for a, z in lang if a < .05) if im[0] else 0.0)]       # (lặng bắt đầu, lặng kết thúc) trước mỗi câu
    for i in range(1, len(CHU)):
        x = moc[dau[i]]; L = min(lang, key=lambda l: abs(l[1] - x) + (2 if l[0] <= ran[-1][1] else 0)); ran.append(L)
        if abs(L[1] - x) > .3: print(f"   xem lại câu {i}: chữ đầu {x:.2f}, khoảng lặng {L[0]:.2f}-{L[1]:.2f}")
    cuoi = lang[-1][0] if im[-1] else len(b) / SR; t, ra, cau = .15, [np.zeros(int(.15 * SR))], []
    for i, c in enumerate(CHU):
        a0 = max(0, ran[i][1] - .04); a1 = (ran[i + 1][0] if i + 1 < len(CHU) else cuoi) + .1; doan = b[int(a0 * SR):int(a1 * SR)].copy(); k = SR // 100
        doan[:k] *= np.linspace(0, 1, k); doan[-k:] *= np.linspace(1, 0, k); dai = len(doan) / SR; cum, q = [], dau[i]
        for g in re.split(r"[|^]", c):
            cum.append([[x, round(t + float(np.clip(moc[q + r] - a0, 0, dai)), 2)] for r, x in enumerate(g.split())]); q += len(g.split())
        cum[0][0][1] = round(t, 2); cau.append({"a": round(t, 2), "b": round(t + dai - .1, 2), "cum": cum})
        co = ran[i + 1][1] - ran[i + 1][0] if i + 1 < len(CHU) else 0; nghi = max(NGHI[i], co) - .1 if i + 1 < len(CHU) else 0
        print(i, f"{t:.2f}-{t+dai:.2f} nghỉ sẵn {co:.2f} -> {nghi+.1:.2f}", c[:40]); ra += [doan, np.zeros(int(nghi * SR))]; t += (len(doan) + int(nghi * SR)) / SR
    sf.write(P / "giong.wav", np.concatenate(ra), SR)   # không chỉnh âm sắc, không nén, không vang (chủ kênh dặn 29/12/2026)
    json.dump({"dai": round(t + 2.6, 2), "cau": cau}, open(J, "w", encoding="utf-8"), ensure_ascii=False); print("dài", round(t + 2.6, 2))
else:
    from scipy.signal import butter, sosfilt; from scipy.ndimage import uniform_filter1d
    d = json.load(open(J, encoding="utf-8")); C = d["cau"]; N = int(d["dai"] * SR); tt = np.arange(N) / SR; R = np.random.default_rng(8)
    loc = lambda x, lo, hi: sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), x)
    env = lambda *p: np.interp(tt, *zip(*p))
    g, _ = sf.read(P / "giong.wav"); g = np.pad(g, (0, max(0, N - len(g))))[:N]
    fx = np.zeros(N)
    def dat(y, s, v): i = int(s * SR); k = min(len(y), N - i); fx[i:i + k] += y[:k] * v
    n = lambda s: R.standard_normal(int(s * SR)); tat = lambda s, t0: np.exp(-np.arange(int(s * SR)) / SR / t0)
    # bấm vé: hai tiếng "tách" sát nhau, có một chút thân gỗ
    tach = loc(n(.12), 1800, 7000) * tat(.12, .006); k = int(.055 * SR); tach[k:] += 1.3 * (loc(n(.12), 900, 5000) * tat(.12, .009))[:len(tach) - k]
    tach /= np.abs(tach).max()
    for i in (4, 8, 10, 12, 14): dat(tach, C[i]["a"] - .22, .22)
    # chuông nhỏ khi tàu vào ga
    u = np.arange(int(2.2 * SR)) / SR; ch = sum(a * np.sin(2 * np.pi * f * u) * np.exp(-u / q) for f, a, q in ((1175, 1, .7), (2360, .35, .35), (3530, .15, .2)))
    dat(ch, C[3]["a"] - .55, .035); dat(ch, C[3]["a"] - .1, .025)
    # tàu: nền trầm và nhịp bánh qua mối ray
    nen = loc(R.standard_normal(N), 45, 260); nen /= nen.std()
    vao = C[1]["cum"][4][0][1] - .1
    v = env((0, 1), (C[0]["b"], 1), (vao - 1.5, .8), (vao + 2.5, .15), (C[3]["b"], .1), (C[4]["a"], 0), (C[15]["b"], 0), (C[16]["a"] + 1, .4), (C[17]["a"], .3), (d["dai"] - .5, 0))
    fx += nen * v * .016
    coc = loc(n(.14), 90, 700) * tat(.14, .025); coc /= np.abs(coc).max(); s = .3
    while s < d["dai"] - 1:
        x = float(np.interp(s, tt[::4800], v[::4800])); cham = s > C[4]["a"]
        if x > .1: dat(coc, s, .09 * x); dat(coc, s + (.24 if cham else .13), .07 * x)
        s += 1.7 if cham else .62 + max(0, s - C[1]["a"]) * .06
    # củi nổ lách tách
    a, b = C[8]["a"] - .2, C[9]["b"] + .9
    lua = loc(R.standard_normal(N), 200, 1200); fx += lua / lua.std() * env((a - .2, 0), (a + .5, 1), (b - .6, 1), (b, 0)) * .005
    for s in np.sort(R.uniform(a + .2, b - .3, 38)): dat(loc(n(.03), 1500, 9000) * tat(.03, .003), s, R.uniform(.05, .22))
    # nhạc: Gymnopédie No. 1 của Satie, cách ghép chủ kênh dặn 29/12/2026:
    # câu mở đầu chỉ có tiếng tàu; nốt đầu vang ở "dù chỉ một nhịp thôi"; các ga nhạc đều, nhỏ hơn hẳn giọng;
    # gần tắt khoảng 1 giây ở "Nhưng khi lòng người chậm lại", rồi lên nhẹ tới hết câu hỏi cuối
    M, ms = sf.read(G / "nhac/satie-gymnopedie-1-alciatore.ogg", dtype="float32"); M = M.mean(1) if M.ndim > 1 else M
    M = librosa.resample(M[:int(130 * ms)], orig_sr=ms, target_sr=SR); M = sosfilt(butter(2, 40, "high", fs=SR, output="sos"), M)
    dau = int(np.argmax(np.abs(M) > np.abs(M).max() * .06)); M = M[max(0, dau - int(.03 * SR)):]
    i = int(vao * SR); nh = np.zeros(N); nh[i:] = M[:N - i]; nh[i:i + SR // 50] *= np.linspace(0, 1, SR // 50)
    H = SR // 10; e = np.sqrt(np.maximum(uniform_filter1d(nh ** 2, SR * 6), 0)[::H] + 1e-9); nh *= np.interp(tt, np.arange(len(e)) / 10, np.clip((np.median(e[i // H + 30:]) / e) ** .5, .6, 1.5))
    vg = np.sqrt((g[np.abs(g) > .02] ** 2).mean()); vn = np.sqrt((nh[i + SR:] ** 2).mean()); co = np.zeros(N)
    for c in C: co[int(c["a"] * SR):int((c["b"] + .1) * SR)] = 1
    co = np.convolve(co[::480], np.hanning(120) / np.hanning(120).sum(), "same"); co = np.interp(tt, np.arange(len(co)) / 100, co)
    lang = C[16]["cum"][3][0][1]; cuoi = C[17]["b"]
    nh *= vg / vn * 10 ** ((-17 + 3 * (1 - co)) / 20) * env((lang - 1.3, 1), (lang - .3, .13), (lang + .7, .13), (lang + 2.3, 1), (C[17]["a"], 1.25), (cuoi, 1.35), (d["dai"] - 1.6, 1.35), (d["dai"] - .1, 0))
    sf.write(T / "_nhac.wav", nh, SR); print(f"nốt đầu {vao:.1f}s, lặng quanh {lang:.1f}s")
    mix = np.stack([g + fx + nh] * 2, 1); sf.write(T / "_tron.wav", mix / np.abs(mix).max() * .9, SR)
    # chỉ tăng giảm đều một mức cho cả bài, không dùng loudnorm động vì nó làm biến giọng
    o = subprocess.run([FF, "-i", str(T / "_tron.wav"), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="ignore").stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1]); db = -15 - I; y = mix / np.abs(mix).max() * .9 * 10 ** (db / 20); dinh = np.abs(y).max()
    subprocess.run([FF, "-y", "-v", "error", "-i", str(T / "_tron.wav"), "-af", f"volume={db}dB,alimiter=limit=0.8:level=false", "-ar", str(SR), str(P / "tieng.wav")], check=True); print(f"tăng đều {db:.1f} dB, đỉnh trước khi chặn {20*np.log10(dinh):.1f} dB")
    r = lambda x: round(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9), 1); noi = co > .95
    print("khi có lời: giọng", r(g[noi]), "nhạc ở các ga", r(nh[noi & (tt > C[4]["a"]) & (tt < C[15]["b"])]), "nhạc lúc lặng", r(nh[(tt > lang - .3) & (tt < lang + .7)]), "tiếng động", r(fx[noi]), "dB")
