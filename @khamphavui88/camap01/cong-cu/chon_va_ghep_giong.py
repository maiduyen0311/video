import sys,json,re,difflib,numpy as np,soundfile as sf,librosa,tempfile
from vieneu import Vieneu
from faster_whisper import WhisperModel
out=sys.argv[1];v=Vieneu();W=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=4);tmp=tempfile.mktemp(suffix=".wav")
def emb(y,s): sf.write(tmp,y,s);e=np.asarray(v.encode_reference(tmp,denoise=False)[0]).ravel();return e/np.linalg.norm(e)
chu=lambda s:re.sub(r"[^\w ]"," ",s.lower()).split()
x,xs=sf.read("daiduong01/giong-thu/giong-thu-khai-khang.wav",dtype="float32")
D=np.mean([emb(x[k*9*xs:(k*9+9)*xs],xs) for k in range(3)],0);D/=np.linalg.norm(D)
B="camap01/giong-thu/_ban1/audio/";L=json.load(open(B+"timeline.json",encoding="utf8"))["lines"];b,sr=sf.read(B+"_thu8-dai.wav",dtype="float32")
def nghi_dai(y,them=.13):      # chỉ nới quãng im lặng có sẵn giữa câu, không đụng vào tiếng
    q=librosa.effects.split(y,top_db=33,frame_length=1024,hop_length=256);P=[];p=0
    for (_,a1),(b2,_) in zip(q,q[1:]):
        if b2-a1>.11*sr: c=(a1+b2)//2;P+=[y[p:c],np.zeros(int(them*sr),"float32")];p=c
    return np.concatenate(P+[y[p:]])
def can(y): return y*min(.20/np.sqrt((y[abs(y)>.02]**2).mean()),.95/abs(y).max())
P=[np.zeros(int(.4*sr),"float32")];anh=[];i=0;xau=[]
for n,l in enumerate(L):
    y0=b[int(l["t0"]*sr):int(l["t1"]*sr)]
    if l["who"]=="A":
        best=(-9,)
        for k in ("ban1","goc","duyet"):
            if k=="ban1": y=y0
            else:
                y,s0=sf.read(f"{out}/{k}_{i}.wav",dtype="float32");y=librosa.resample(y,orig_sr=s0,target_sr=sr)
            s=" ".join(z.text for z in W.transcribe(librosa.resample(y,orig_sr=sr,target_sr=16000),language="vi",beam_size=2)[0])
            d=difflib.SequenceMatcher(None,chu(l["text"]),chu(s)).ratio();g=float(emb(y,sr)@D);t=len(l["text"].split())/(len(y)/sr);diem=1.3*min(d,.95)+1.5*g-.12*max(0,t-4.5);xau.append((i,k,round(d,2),round(g,2),round(t,2)))
            if diem>best[0]: best=(diem,k,y)
        print(i,best[1],[a[1:] for a in xau if a[0]==i],flush=True);y=nghi_dai(best[2]);anh+=[y,np.zeros(int(.5*sr),"float32")];i+=1
    else: y=y0
    y=can(y);y[:300]*=np.linspace(0,1,300);y[-600:]*=np.linspace(1,0,600);P+=[y,np.zeros(int(.36*sr),"float32")]
a=np.concatenate(P);sf.write("camap01/giong-thu/hai-anh-em-ban-3.wav",a,sr,subtype="PCM_16")
A=np.concatenate(anh);print("ban3",round(len(a)/sr,1),"s; giong anh ca bai",round(float(emb(A,sr)@D),3))
r=librosa.resample(x[:int(14*xs)],orig_sr=xs,target_sr=sr) if xs!=sr else x[:14*xs]
sf.write("camap01/giong-thu/so-sanh-giong-anh.wav",np.concatenate([can(r),np.zeros(sr,"float32"),can(A)]),sr,subtype="PCM_16")
