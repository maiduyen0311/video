"""Trích khung hình xem thử: python cong-cu/xem_thu.py video.mp4 timeline.json out.png [cols]"""
import sys, json, subprocess, os
from PIL import Image
FF = "C:/Python311/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"
vid, tlf, out = sys.argv[1:4]; cols = int(sys.argv[4]) if len(sys.argv) > 4 else 9
tl = json.load(open(tlf, encoding='utf-8'))
ts = [x for sc in tl['scenes'] for x in (sc['start'] + (sc['end'] - sc['start']) * .3, sc['start'] + (sc['end'] - sc['start']) * .8)]
ims = []
for i, t in enumerate(ts):
    p = os.path.join(os.path.dirname(out), f"_f{i:02d}.png")
    subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", vid, "-frames:v", "1", p], check=True)
    ims.append(Image.open(p).convert("RGB").resize((240, 427))); os.remove(p)
rows = (len(ims) + cols - 1) // cols
sh = Image.new("RGB", (cols * 240, rows * 427))
for i, im in enumerate(ims): sh.paste(im, ((i % cols) * 240, (i // cols) * 427))
sh.save(out); print(out, len(ims))
