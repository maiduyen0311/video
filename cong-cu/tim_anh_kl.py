"""Tìm ảnh cho tập Khủng long: CHỈ Public domain / CC0 (không bắt buộc ghi công).
python tim_anh_kl.py search            -> img/_kl/<chủ đề>.png (bảng ảnh đánh số) + candidates.json
python tim_anh_kl.py get chủđề:số ...  -> tải ảnh 1920px vào img/kl_<chủđề><số>.jpg (ghi vào img/credits.json để lưu vết)
"""
import os, sys, json, time, re, urllib.request, urllib.parse, io
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "img"); CAND = os.path.join(IMG, "_kl")
os.makedirs(CAND, exist_ok=True)
UA = {"User-Agent": "EduVideoBuilder/1.0 (educational videos)"}
API = "https://commons.wikimedia.org/w/api.php"

QUERIES = {
    "museum": ["dinosaur skeleton museum hall", "dinosaur hall museum"],
    "early": ["Eoraptor skeleton", "Herrerasaurus skeleton", "Plateosaurus skeleton"],
    "owen": ["Richard Owen portrait"],
    "fossil": ["dinosaur bone excavation", "dinosaur fossil bone quarry", "Dinosaur National Monument wall of bones"],
    "track": ["dinosaur footprint", "dinosaur tracks"],
    "coprolite": ["coprolite"],
    "ptero": ["Pteranodon fossil", "Pterodactylus fossil", "pterosaur skeleton"],
    "marine": ["Ichthyosaurus fossil", "Plesiosaurus fossil", "plesiosaur skeleton"],
    "trex": ["Tyrannosaurus rex skeleton", "Tyrannosaurus skeleton museum", "Sue Tyrannosaurus"],
    "trexskull": ["Tyrannosaurus skull", "Tyrannosaurus rex skull"],
    "trextooth": ["Tyrannosaurus tooth"],
    "sauropod": ["Brachiosaurus skeleton", "Giraffatitan skeleton", "Diplodocus skeleton", "Patagotitan"],
    "stego": ["Stegosaurus skeleton", "Stegosaurus fossil", "Stegosaurus plates"],
    "trike": ["Triceratops skull", "Triceratops skeleton"],
    "velo": ["Velociraptor skull", "Velociraptor fossil", "Velociraptor skeleton"],
    "feather": ["Sinosauropteryx", "feathered dinosaur fossil", "Microraptor fossil", "Anchiornis"],
    "archaeo": ["Archaeopteryx Berlin specimen", "Archaeopteryx fossil"],
    "egg": ["dinosaur egg fossil", "dinosaur eggs", "dinosaur nest fossil"],
    "maia": ["Maiasaura", "Maiasaura skeleton"],
    "chicxulub": ["Chicxulub crater", "Chicxulub impact"],
    "kpg": ["cat:Cretaceous–Paleogene boundary", "cat:K–Pg boundary"],
    "_asteroid": ["asteroid", "asteroid impact painting NASA"],
    "deccan": ["cat:Deccan Traps"],
    "bird": ["cat:Quality images of Gallus gallus domesticus", "cat:Featured pictures of Gallus gallus domesticus", "cat:Roosters"],
    "_knight": ["Charles R. Knight dinosaur", "Charles Knight Tyrannosaurus", "Charles Knight Triceratops"],
    "_earth": ["Pangaea map", "Earth from space"],
}


def get(params):
    url = API + "?" + urllib.parse.urlencode(params)
    for a in range(8):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
            if "error" in r: raise RuntimeError(r["error"].get("code"))
            return r
        except Exception as e:
            print("  api lỗi", a + 1, e, flush=True); time.sleep(5 + 5 * a)
    raise SystemExit("API lỗi")


def ok_license(lic):
    l = lic.lower().strip()
    return l.startswith("cc0") or "public domain" in l or l.startswith("pd") or "no restrictions" in l


def clean(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html or "")).strip()


def search():
    cj = os.path.join(CAND, "candidates.json")
    allc = json.load(open(cj, encoding="utf-8")) if os.path.exists(cj) else {}
    f = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 26)
    for key, qs in QUERIES.items():
        if allc.get(key) or key.startswith("_"): continue
        seen, cands = set(), []
        for q in qs:
            if q.startswith("cat:"):   # liệt kê theo thể loại (không qua máy tìm kiếm hay bị quá tải)
                r = get({"action": "query", "format": "json", "generator": "categorymembers", "gcmtype": "file",
                         "gcmtitle": "Category:" + q[4:], "gcmlimit": 50, "prop": "imageinfo",
                         "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 320})
            else:
                r = get({"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
                         "gsrsearch": q + " filetype:bitmap", "gsrlimit": 50, "prop": "imageinfo",
                         "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 320})
            pages = sorted(r.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
            for p in pages:
                ii = p["imageinfo"][0]; md = ii.get("extmetadata", {})
                lic = md.get("LicenseShortName", {}).get("value", "")
                if p["title"] in seen or ii.get("mime") not in ("image/jpeg", "image/png") or ii["width"] < 1200 or not ok_license(lic):
                    continue
                seen.add(p["title"])
                cands.append({"title": p["title"], "w": ii["width"], "h": ii["height"], "thumb": ii["thumburl"],
                              "license": lic, "artist": clean(md.get("Artist", {}).get("value", "")) or "?",
                              "page": ii["descriptionurl"]})
            time.sleep(1)
        cands = cands[:16]
        allc[key] = cands
        sheet = Image.new("RGB", (4 * 330, 4 * 270), (30, 30, 30)); d = ImageDraw.Draw(sheet)
        for i, c in enumerate(cands):
            try:
                data = urllib.request.urlopen(urllib.request.Request(c["thumb"], headers=UA), timeout=60).read()
                im = Image.open(io.BytesIO(data)).convert("RGB"); im.thumbnail((320, 240))
                x, y = (i % 4) * 330 + 5, (i // 4) * 270 + 5
                sheet.paste(im, (x, y)); d.text((x + 4, y + 2), str(i), font=f, fill=(255, 255, 0), stroke_width=3, stroke_fill=(0, 0, 0))
            except Exception as e:
                print("  thumb lỗi", key, i, e, flush=True)
            time.sleep(0.4)
        sheet.save(os.path.join(CAND, key + ".png"))
        json.dump(allc, open(cj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(key, len(cands), flush=True)


def fetch(picks):
    allc = json.load(open(os.path.join(CAND, "candidates.json"), encoding="utf-8"))
    cpath = os.path.join(IMG, "credits.json")
    credits = json.load(open(cpath, encoding="utf-8")) if os.path.exists(cpath) else {}
    for pk in picks:
        key, idx = pk.split(":"); c = allc[key][int(idx)]
        name = f"kl_{key}{idx}"
        out = os.path.join(IMG, name + ".jpg")
        if not (os.path.exists(out) and os.path.getsize(out) > 0):
            r = get({"action": "query", "format": "json", "titles": c["title"], "prop": "imageinfo",
                     "iiprop": "url", "iiurlwidth": 1920})
            url = next(iter(r["query"]["pages"].values()))["imageinfo"][0]["thumburl"]
            for a in range(8):
                try:
                    data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
                    if not data: raise RuntimeError("rỗng")
                    Image.open(io.BytesIO(data)).convert("RGB").save(out, quality=92); break
                except Exception as e:
                    print("  tải lại", name, a + 1, e, flush=True); time.sleep(8 + 8 * a)
            time.sleep(2)
        credits[name] = {k: c[k] for k in ("title", "artist", "license", "page")}
        print("ok", name, c["license"], flush=True)
    json.dump(credits, open(cpath, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    search() if sys.argv[1] == "search" else fetch(sys.argv[2:])
