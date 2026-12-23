import sys, glob
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
for f in sorted(glob.glob(sys.argv[1])):
    segs, _ = m.transcribe(f, language="vi")
    print(f, "|", " ".join(s.text.strip() for s in segs))
