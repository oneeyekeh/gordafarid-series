"""rhythm.py AUDIO[:WORDS] ... : pace of our own episodes from the final sound: words/s, silences, gaps between speakers.
Words come from the caption list (exact script); silences from the voice-only parts are measured on the finished mix, 20 ms steps."""
import sys,subprocess,re,numpy as np
def rms(f):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout,np.float32)
    n=341; return np.array([10*np.log10((x[i:i+n]**2).mean()+1e-9) for i in range(0,len(x)-n,n)]),n/16000
def stats(db,dt,name,words=None):
    top=np.percentile(db,90); on=db>top-20; S=[];i=0
    while i<len(on):
        j=i
        while j<len(on) and on[j]==on[i]: j+=1
        S.append((on[i],(j-i)*dt)); i=j
    # drop trailing/leading silence, short dips inside words are under .12 s
    if S and not S[0][0]: S=S[1:]
    if S and not S[-1][0]: S=S[:-1]
    gaps=np.array([d for o,d in S if not o and d>=.12]); tot=sum(d for _,d in S)
    runs=[];r=0
    for o,d in S:
        if not o and d>=.2: runs.append(r); r=0
        else: r+=d
    runs.append(r); runs=np.array(runs)
    # syllable-like peaks = pace without a transcript
    e=np.convolve(10**(db/20),np.ones(3)/3,'same'); pk=[k for k in range(2,len(e)-2) if e[k]==e[k-2:k+3].max() and e[k]>.25*np.percentile(e,95)]
    print(f"{name:18} {tot:6.1f}s  silent {100*gaps.sum()/tot:4.0f}%  gaps/10s {10*len(gaps)/tot:4.1f}  median gap {np.median(gaps) if len(gaps) else 0:.2f}  long(>.35s)/10s {10*(gaps>.35).sum()/tot:4.1f}  >.7s/10s {10*(gaps>.7).sum()/tot:4.1f}  talk run median {np.median(runs):.1f}s max {runs.max():.1f}s  beats/s {len(pk)/tot:.1f}"+(f"  words/s {words/tot:.2f}" if words else ''))
if __name__=='__main__':
    for f in sys.argv[1:]:
        f,_,w=f.partition(':'); db,dt=rms(f); stats(db,dt,f,int(w) if w else None)
