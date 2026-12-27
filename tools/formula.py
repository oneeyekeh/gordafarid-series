"""formula.py WAV WORDS.txt : rhythm of a comedy clip, phrase by phrase: start-end, words/s, pause after, loudness, pitch"""
import sys,re,subprocess,numpy as np
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout,np.float32); n=320
db=np.array([10*np.log10((x[i:i+n]**2).mean()+1e-9) for i in range(0,len(x)-n,n)]); top=np.percentile(db,90); on=db>top-20
S=[];i=0
while i<len(on):
    j=i
    while j<len(on) and on[j]==on[i]: j+=1
    S.append([on[i],i*.02,j*.02]); i=j
P=[];cur=None
for o,a,b in S:
    if o: cur=[cur[0],b] if cur else [a,b]
    elif b-a>=.15 and cur: P.append(cur+[b-a]); cur=None
if cur: P.append(cur+[0])
W=[(int(m[1])*60+float(m[2]),m[3].strip()) for l in open(sys.argv[2],encoding='utf-8') if (m:=re.match(r'\[00:(\d+):([\d.]+) --> [\d:.]+\]\s+(\S.*)',l))]
def pitch(a,b):
    p=[]
    for s in np.arange(a,b-.04,.02):
        w=x[int(s*16000):int(s*16000)+640]; w=w-w.mean(); r=np.correlate(w,w,'full')[639:]; k=45+r[45:200].argmax()
        if r[0]>1e-3 and r[k]>.5*r[0]: p.append(16000/k)
    return np.percentile(p,[10,50,90]) if len(p)>3 else [0,0,0]
allp=pitch(0,len(x)/16000)[1]
for a,b,g in P:
    w=[t for s,t in W if a-.12<=s<b-.05]; q=pitch(a,b); seg=db[int(a/.02):int(b/.02)]
    print(f"{a:5.2f}-{b:5.2f} {len(w)/(b-a):4.1f} w/s  pause {g:.2f}  {np.percentile(seg,80)-top:+3.0f} dB  pitch {q[1]:3.0f} ({12*np.log2(max(q[1],1)/allp):+4.1f}) range {12*np.log2(max(q[2],1)/max(q[0],1)):4.1f} st  {' '.join(w)}")
