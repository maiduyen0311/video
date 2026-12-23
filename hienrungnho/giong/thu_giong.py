import sys, time, numpy as np, soundfile as sf
from vieneu import Vieneu
v = Vieneu(); sr = v.sample_rate
text = "Hồi nhỏ, có một thứ mà tụi mình mong còn hơn Tết... đó là cúp điện."
for ref in sys.argv[1:]:
    emb, codes = v.encode_reference(ref)
    variants = {"clone": codes, "tudo": None,
                "thucdoan": v._preset_voices[v.resolve_voice_name("Thục Đoan")]["codes"],
                "myduyen": v._preset_voices[v.resolve_voice_name("Mỹ Duyên")]["codes"]}
    for name, c in variants.items():
        t = time.time()
        a = np.asarray(v.infer(text, voice={"speaker_emb": emb, "codes": c}, temperature=0.7,
                               silence_p=0.06, use_ref_codes=c is not None), dtype=np.float32).ravel()
        out = f"thu/{ref[:-4]}_{name}.wav"
        sf.write(out, a / max(1e-6, np.abs(a).max()) * 0.9, sr, subtype="PCM_16")
        print(out, f"{len(a)/sr:.1f}s audio, {time.time()-t:.1f}s gen", flush=True)
