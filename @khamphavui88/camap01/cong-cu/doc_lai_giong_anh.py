import sys,json,re,difflib,numpy as np,soundfile as sf,librosa
from vieneu import Vieneu
from faster_whisper import WhisperModel
kieu,out=sys.argv[1:3]
v=Vieneu();sr=v.sample_rate;W=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=3);tmp=f"{out}/t_{kieu}.wav"
def emb(y,s): sf.write(tmp,y,s);e=np.asarray(v.encode_reference(tmp,denoise=False)[0]).ravel();return e/np.linalg.norm(e)
x,xs=sf.read("daiduong01/giong-thu/giong-thu-khai-khang.wav",dtype="float32")
D=np.mean([emb(x[k*9*xs:(k*9+9)*xs],xs) for k in range(3)],0);D/=np.linalg.norm(D)
if kieu=="goc":
    z=np.load("cong-cu/giong/khai_khang.npz");vo={"speaker_emb":z["emb"],"codes":z["codes"]}
else:
    iv=librosa.effects.split(x[:int(8.1*xs)],top_db=35);e=[b for a,b in iv if b<8*xs-2000][-1]
    f=f"{out}/ref_duyet.wav";sf.write(f,x[:e+int(.1*xs)],xs,subtype="PCM_16");print("mau duyet",round(e/xs,2));a,c=v.encode_reference(f,denoise=False);vo={"speaker_emb":a,"codes":c}
chu=lambda s:re.sub(r"[^\w ]"," ",s.lower()).split()
L=[l["text"] for l in json.load(open("camap01/giong-thu/_ban1/audio/timeline.json",encoding="utf8"))["lines"] if l["who"]=="A"]
DAN="Nó bơi chậm rãi trong làn nước xanh, nhìn hiền lành lắm."       # câu dẫn để máy vào đúng giọng, cắt bỏ sau
tong=[]
for i,t in enumerate(L):
    ngan=len(t.split())<22;best=(-9,)
    for k in range(4):
        y=np.asarray(v.infer((DAN+" " if ngan else "")+t,voice=vo,temperature=.6,silence_p=.25,use_ref_codes=True),dtype="float32").ravel()
        if ngan:
            q=librosa.effects.split(y,top_db=35,frame_length=1024,hop_length=256);w=len(DAN.split())/(len(DAN.split())+len(t.split()))*len(y)
            G=[(b2-a1,(a1+b2)//2) for (_,a1),(b2,_) in zip(q,q[1:]) if .6*w<a1<1.35*w]
            if not G: continue
            y=y[max(G)[1]:]
        n=np.where(abs(y)>.008)[0];y=y[max(0,n[0]-1500):n[-1]+3500]
        s=" ".join(z.text for z in W.transcribe(librosa.resample(y,orig_sr=sr,target_sr=16000),language="vi",beam_size=2)[0])
        d=difflib.SequenceMatcher(None,chu(t),chu(s)).ratio();g=float(emb(y,sr)@D);toc=len(t.split())/(len(y)/sr)
        diem=1.3*min(d,.95)+1.5*g-.12*max(0,toc-4.5)
        if diem>best[0]: best=(diem,d,g,toc,s,y)
    if len(best)<2: print(i,"KHONG CAT DUOC");continue
    sf.write(f"{out}/{kieu}_{i}.wav",best[5],sr,subtype="FLOAT");tong.append(best[1:4]);print(i,[round(b,2) for b in best[1:4]],best[4],flush=True)
print(kieu,"TB dung/giong/toc",np.mean(tong,0).round(3))
