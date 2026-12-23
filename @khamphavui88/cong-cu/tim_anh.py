"""Tìm ảnh Wikimedia Commons có giấy phép mở (CC0 / CC BY / Public domain, KHÔNG lấy SA/GFDL).
python tim_anh.py search   -> tạo bảng ảnh ứng viên img/_candidates/<key>.png + candidates.json
python tim_anh.py get k:idx k:idx ...  -> tải ảnh 1920px đã chọn vào img/, ghi credits.json
"""
import os, sys, json, time, re, urllib.request, urllib.parse, io
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "img"); CAND = os.path.join(IMG, "_candidates")
os.makedirs(CAND, exist_ok=True)
UA = {"User-Agent": "EduVideoBuilder/1.0 (educational short videos)"}
API = "https://commons.wikimedia.org/w/api.php"

QUERIES = {
    "tardigrade": ["tardigrade", "Tardigrada"],
    "octopus": ["Octopus vulgaris", "octopus"],
    "platypus": ["platypus", "Ornithorhynchus anatinus"],
    "koala": ["koala", "Phascolarctos cinereus"],
    "wombat": ["wombat Vombatus ursinus", "wombat"],
    "mantis": ["Odontodactylus scyllarus", "mantis shrimp"],
    "hippo": ["Hippopotamus amphibius", "hippopotamus"],
    "shark": ["Somniosus microcephalus", "Greenland shark"],
    "sloth": ["Bradypus variegatus", "three-toed sloth"],
    "molerat": ["Heterocephalus glaber", "naked mole-rat"],
    "frog": ["Lithobates sylvaticus", "wood frog"],
    "seacuc": ["sea cucumber Holothuria", "sea cucumber"],
}


def get(params):
    url = API + "?" + urllib.parse.urlencode(params)
    for a in range(8):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
            if "error" in r: raise RuntimeError(r["error"].get("code"))
            return r
        except Exception as e:
            print("  api lỗi", a + 1, e); time.sleep(5 + 5 * a)
    raise SystemExit("API lỗi")


def ok_license(lic):
    l = lic.lower()
    if "sa" in re.split(r"[\s\-]+", l) or "gfdl" in l or "nc" in re.split(r"[\s\-]+", l) or "nd" in re.split(r"[\s\-]+", l):
        return False
    return l.startswith("cc0") or l.startswith("cc by") or "public domain" in l or l.startswith("pd") or "no restrictions" in l


def clean(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html or "")).strip()


def search():
    cj = os.path.join(CAND, "candidates.json")
    allc = json.load(open(cj, encoding="utf-8")) if os.path.exists(cj) else {}
    for key, qs in QUERIES.items():
        if allc.get(key): continue
        seen, cands = set(), []
        for q in qs:
            r = get({"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
                     "gsrsearch": q + " filetype:bitmap", "gsrlimit": 40, "prop": "imageinfo",
                     "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 320})
            pages = sorted(r.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
            for p in pages:
                ii = p["imageinfo"][0]; md = ii.get("extmetadata", {})
                lic = md.get("LicenseShortName", {}).get("value", "")
                if p["title"] in seen or ii.get("mime") != "image/jpeg" or ii["width"] < 1400 or not ok_license(lic):
                    continue
                seen.add(p["title"])
                cands.append({"title": p["title"], "w": ii["width"], "h": ii["height"], "thumb": ii["thumburl"],
                              "license": lic, "artist": clean(md.get("Artist", {}).get("value", "")) or "Không rõ tác giả",
                              "page": ii["descriptionurl"]})
            time.sleep(1)
        cands = cands[:12]
        allc[key] = cands
        sheet = Image.new("RGB", (4 * 330, 3 * 270), (30, 30, 30)); d = ImageDraw.Draw(sheet)
        f = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 26)
        for i, c in enumerate(cands):
            try:
                data = urllib.request.urlopen(urllib.request.Request(c["thumb"], headers=UA), timeout=60).read()
                im = Image.open(io.BytesIO(data)).convert("RGB"); im.thumbnail((320, 240))
                x, y = (i % 4) * 330 + 5, (i // 4) * 270 + 5
                sheet.paste(im, (x, y)); d.text((x + 4, y + 2), str(i), font=f, fill=(255, 255, 0), stroke_width=3, stroke_fill=(0, 0, 0))
            except Exception as e:
                print("  thumb lỗi", key, i, e)
            time.sleep(0.4)
        sheet.save(os.path.join(CAND, key + ".png"))
        print(key, len(cands), flush=True)
    json.dump(allc, open(os.path.join(CAND, "candidates.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def fetch(picks):
    allc = json.load(open(os.path.join(CAND, "candidates.json"), encoding="utf-8"))
    cpath = os.path.join(IMG, "credits.json")
    credits = json.load(open(cpath, encoding="utf-8")) if os.path.exists(cpath) else {}
    for pk in picks:
        key, idx = pk.split(":"); c = allc[key][int(idx)]
        name = f"{key}{idx}"
        out = os.path.join(IMG, name + ".jpg")
        if not (os.path.exists(out) and os.path.getsize(out) > 0):
            r = get({"action": "query", "format": "json", "titles": c["title"], "prop": "imageinfo",
                     "iiprop": "url", "iiurlwidth": 1920})
            url = next(iter(r["query"]["pages"].values()))["imageinfo"][0]["thumburl"]
            for a in range(8):
                try:
                    data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
                    if not data: raise RuntimeError("rỗng")
                    open(out, "wb").write(data); break
                except Exception as e:
                    print("  tải lại", name, a + 1, e); time.sleep(8 + 8 * a)
            time.sleep(2)
        credits[name] = {k: c[k] for k in ("title", "artist", "license", "page")}
        print("ok", name, c["license"], c["artist"][:40], flush=True)
    json.dump(credits, open(cpath, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    search() if sys.argv[1] == "search" else fetch(sys.argv[2:])
