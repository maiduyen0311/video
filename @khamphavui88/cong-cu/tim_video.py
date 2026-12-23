"""Tìm VIDEO thật có giấy phép mở trên Wikimedia Commons (CC0 / CC BY / Public domain; không SA/NC/ND).
python tim_video.py search <khóa> "<truy vấn 1>" "<truy vấn 2>" ...   -> vid/_cand/<khóa>.json + bảng khung hình
python tim_video.py get <khóa>:<số> ...                               -> tải về vid/<khóa><số>.webm, ghi credits.json
"""
import os, sys, json, time, re, subprocess, urllib.request, urllib.parse
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

HERE = os.path.dirname(os.path.abspath(__file__))
VID = os.path.join(HERE, "vid"); CAND = os.path.join(VID, "_cand"); os.makedirs(CAND, exist_ok=True)
FF = imageio_ffmpeg.get_ffmpeg_exe()
UA = {"User-Agent": "EduVideoBuilder/1.0 (educational short videos)"}
API = "https://commons.wikimedia.org/w/api.php"


def api(params):
    url = API + "?" + urllib.parse.urlencode(params)
    for a in range(10):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
            if "error" in r: raise RuntimeError(r["error"].get("code"))
            return r
        except Exception as e:
            print("  api lỗi", a + 1, e, flush=True); time.sleep(6 + 6 * a)
    raise SystemExit("API lỗi")


def ok_license(lic):
    l = lic.lower(); toks = re.split(r"[\s\-]+", l)
    if any(t in toks for t in ("sa", "nc", "nd")) or "gfdl" in l: return False
    return l.startswith("cc0") or l.startswith("cc by") or "public domain" in l or l.startswith("pd") or "no restrictions" in l


def clean(h): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h or "")).strip()


def download(url, out):
    for a in range(8):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()
            if not data: raise RuntimeError("rỗng")
            open(out, "wb").write(data); return
        except Exception as e:
            print("  tải lại", a + 1, e, flush=True); time.sleep(8 + 8 * a)
    raise SystemExit("không tải được " + url)


def search(key, queries):
    seen, cands = set(), []
    for q in queries:
        r = api({"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
                 "gsrsearch": q + " filetype:video", "gsrlimit": 30, "prop": "imageinfo|videoinfo",
                 "viprop": "url|size|extmetadata|mime|derivatives", "iiprop": "url|size|extmetadata|mime"})
        pages = sorted(r.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
        for p in pages:
            info = (p.get("videoinfo") or p.get("imageinfo") or [{}])[0]
            md = info.get("extmetadata", {}); lic = md.get("LicenseShortName", {}).get("value", "")
            if p["title"] in seen or not ok_license(lic): continue
            dur = float(md.get("Duration", {}).get("value", 0) or 0) if isinstance(md.get("Duration"), dict) else 0
            seen.add(p["title"])
            ders = info.get("derivatives", [])
            # chọn bản chuyển mã webm ~720p nếu có, nếu không lấy file gốc
            best = None
            for dv in ders:
                if "webm" in dv.get("type", "") and dv.get("height", 0) and dv["height"] <= 1080:
                    if best is None or dv["height"] > best["height"]: best = dv
            url = best["src"] if best else info.get("url")
            cands.append({"title": p["title"], "w": info.get("width"), "h": info.get("height"), "url": url,
                          "license": lic, "artist": clean(md.get("Artist", {}).get("value", "")) or "Không rõ tác giả",
                          "page": info.get("descriptionurl"), "desc": clean(md.get("ImageDescription", {}).get("value", ""))[:160]})
        time.sleep(1)
    json.dump(cands, open(os.path.join(CAND, key + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # tải tạm & chụp 3 khung hình mỗi video để chọn
    f = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 22)
    rows = []
    for i, c in enumerate(cands[:16]):
        tmp = os.path.join(CAND, f"{key}_{i}.webm")
        if not os.path.exists(tmp):
            try: download(c["url"], tmp)
            except SystemExit: continue
            time.sleep(1)
        pr = subprocess.run([FF, "-i", tmp], capture_output=True, text=True, errors="ignore").stderr
        m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", pr)
        dur = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)) if m else 0
        c["dur"] = round(dur, 1)
        row = Image.new("RGB", (3 * 330 + 10, 200), (25, 25, 25))
        for k in range(3):
            t = dur * (0.15 + 0.35 * k)
            raw = subprocess.run([FF, "-loglevel", "error", "-ss", f"{t:.2f}", "-i", tmp, "-frames:v", "1",
                                  "-vf", "scale=320:180:force_original_aspect_ratio=decrease,pad=320:180:(ow-iw)/2:(oh-ih)/2",
                                  "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            if len(raw) == 320 * 180 * 3:
                row.paste(Image.frombytes("RGB", (320, 180), raw), (10 + k * 330, 10))
        d = ImageDraw.Draw(row)
        d.text((14, 12), f"{i}  {dur:.0f}s  {c['license']}", font=f, fill=(255, 255, 0), stroke_width=3, stroke_fill=(0, 0, 0))
        rows.append(row)
    json.dump(cands, open(os.path.join(CAND, key + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if rows:
        sheet = Image.new("RGB", (rows[0].width, 200 * len(rows)))
        for i, r_ in enumerate(rows): sheet.paste(r_, (0, i * 200))
        sheet.save(os.path.join(CAND, key + ".png"))
    for i, c in enumerate(cands[:16]):
        print(i, c.get("dur"), c["license"], "|", c["title"][:70], "|", c["desc"][:90])


def get(picks):
    cp = os.path.join(VID, "credits.json")
    credits = json.load(open(cp, encoding="utf-8")) if os.path.exists(cp) else {}
    for pk in picks:
        key, i = pk.split(":"); c = json.load(open(os.path.join(CAND, key + ".json"), encoding="utf-8"))[int(i)]
        name = f"{key}{i}"; out = os.path.join(VID, name + ".webm"); tmp = os.path.join(CAND, f"{key}_{i}.webm")
        if os.path.exists(tmp): os.replace(tmp, out)
        elif not os.path.exists(out): download(c["url"], out)
        credits[name] = {k: c[k] for k in ("title", "artist", "license", "page")}
        print("ok", name, c["license"], c["artist"][:50])
    json.dump(credits, open(cp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    if sys.argv[1] == "search": search(sys.argv[2], sys.argv[3:])
    else: get(sys.argv[2:])
