"""say.py AUDIO:SCRIPT ... : the pronunciation guardrail (voices only: a raw take, or out/vo-EPISODE.wav from voiceonly.py; never the mix with music).
SCRIPT = a text file with the exact lines, or an episode name (its captions are used).
The sound is cut at its own silences into parts of about 5 s. Each part is heard in Persian (are these the words?) and twice in Tajik (which vowels?).
Then every written word is laid against what was heard: a word FAILS when its sounds are far off in both hearings. Pace = syllables a second while the voice sounds.
Episode 3: version 9 passes, the rejected versions 7 and 8 fail. Episode 2 was approved by ear before this check existed and still gets a few flags (see guides/persian.md)."""
import sys,os,re,importlib,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor as TP
sys.path[:0]=['episodes','tools']
from syl import L,words,count
from rhythm import rms
from hear import tg,sub,hear,norm,lev
# words the director has corrected: one wrong vowel is enough to fail. {word: (what a Tajik listener writes when it is right, and when it is wrong)}
WATCH={'غول':(r'[ғгқх][уӯ]л\b',r'\b(?:\w*та)?[ғгқ]ол\b'),'سهراب':(r'со[ҳх]',r'са[ҳх]р'),'دزدی':(r'до[зс]д',r'ду[зс]д')}
FAILWORD=.5; MAXPACE=7.5
def script(s):
    if os.path.exists(s): t=open(s,encoding='utf-8').read()
    else: t=' '.join(c[3] for c in importlib.import_module(s).CAPS if c[2]!='a')
    return words(t)
def parts(f):
    db,dt=rms(f); on=db>np.percentile(db,90)-20; idx=np.where(on)[0]; a=idx[0]; e=idx[-1]+1; g=[];i=a
    while i<e:
        j=i
        while j<e and not on[j]: j+=1
        if j-i>=4: g.append(((i+j)/2*dt,(j-i)*dt))
        i=max(j,i+1)
    out=[];s=max(0,a*dt-.05);end=e*dt+.08
    while end-s>6.2:
        c=[x for x in g if s+3<x[0]<s+6.2] or [x for x in g if x[0]>s+2][:1]
        if not c: break
        lone=lambda q:any(0<q[0]-o[0]<.75 for o in g)   # a cut here would leave one tiny word alone at the end, where Whisper drops it
        x=max(c,key=lambda q:q[1]-(.15 if lone(q) else 0))[0]; out.append((s,x)); s=x
    return out+[(s,end)],db,dt
def align(exp,got):
    """exp: list of words (sounds); got: heard string. Returns cost per word and what was heard for it."""
    X=[(c,w) for w,s in enumerate(exp) for c in s]; y=got; n,m=len(X),len(y); weak='hy'; c=lambda k:.3 if k in weak else 1
    D=np.zeros((n+1,m+1)); B=np.zeros((n+1,m+1),int)
    for i in range(1,n+1): D[i,0]=D[i-1,0]+c(X[i-1][0]); B[i,0]=1
    for j in range(1,m+1): D[0,j]=D[0,j-1]+(0 if y[j-1]==' ' else c(y[j-1])); B[0,j]=2
    for i in range(1,n+1):
        for j in range(1,m+1):
            o=(D[i-1,j-1]+(sub(X[i-1][0],y[j-1]) if y[j-1]!=' ' else 9),D[i-1,j]+c(X[i-1][0]),D[i,j-1]+(0 if y[j-1]==' ' else c(y[j-1])))
            B[i,j]=int(np.argmin(o)); D[i,j]=min(o)
    cost=np.zeros(len(exp)); h=['']*len(exp); i,j=n,m
    while i or j:
        b=B[i,j]
        if b==0: w=X[i-1][1]; cost[w]+=sub(X[i-1][0],y[j-1]); h[w]=y[j-1]+h[w]; i-=1;j-=1
        elif b==1: w=X[i-1][1]; cost[w]+=c(X[i-1][0]); i-=1
        else:
            w=X[min(i,n-1)][1] if i<n and i>0 and X[i-1][1]==X[min(i,n-1)][1] else (X[i-1][1] if i else 0)
            if y[j-1]!=' ': cost[w]+=.7*c(y[j-1]); h[w]=y[j-1]+h[w]
            j-=1
    return np.array([cost[k]/max(2,len(exp[k])) for k in range(len(exp))]),h
def test(f,s,quiet=False):
    W=script(s); E=[L.get(w,'?') for w in W]; miss=[w for w in W if w not in L]; assert not miss,('add to syl.py',miss)
    P,db,dt=parts(f); tag=re.sub(r'\W','_',f); os.makedirs('out/m',exist_ok=True)
    def listen(Q):
        J=[]
        for a,b in Q:
            for v,sp in ((0,1),(1,.88)):
                w=f'out/m/{tag}-{a:.2f}-{v}.wav'; subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-to',f'{b:.3f}','-i',f,'-af',f'atempo={sp},adelay=250,apad=pad_dur=1','-ar','16000','-ac','1',w],stdin=subprocess.DEVNULL); J.append((w,'tg'))
            J.append((J[-2][0],'fa'))
        with TP(2) as x: H=list(x.map(lambda j:hear(*j),J))
        return [H[i:i+3] for i in range(0,len(H),3)]
    H=dict(zip(P,listen(P)))
    # Whisper sometimes skips most of a part. If the Tajik hearing is under half as long as the Persian one, hear that part again in two halves.
    def half(a,b):
        i,j=int((a+1)/dt),int((b-1)/dt); q=np.convolve(db[i:j],np.ones(11)/11,'same'); m=(i+int(np.argmin(q)))*dt; return [(a,m),(m,b)]
    for q in [q for q in P if q[1]-q[0]>3 and max(len(tg(x)) for x in H[q][:2])<.8*len(norm(H[q][2]))]:
        n=half(*q); H.update(zip(n,listen(n))); k=P.index(q); P[k:k+1]=n
    t1,t2,fa=[[H[q][i] for q in P] for i in range(3)]
    r=[align(E,' '.join(tg(x) for x in t)) for t in (t1,t2)]
    cost=np.minimum(r[0][0],r[1][0]); best=[r[0][1][k] if r[0][0][k]<=r[1][0][k] else r[1][1][k] for k in range(len(W))]
    bad=[(W[k],E[k],best[k],round(cost[k],2)) for k in range(len(W)) if cost[k]>=FAILWORD]
    allt=[' '.join(t).lower() for t in (t1,t2)]
    for w,(good,wrong) in WATCH.items():
        if w not in W: continue
        n=W.count(w); g=[len(re.findall(good,x)) for x in allt]; x=[len(re.findall(wrong,x))-(W.count('قول') if w=='غول' else 0) for x in allt]   # قول (promise) is rightly said with o
        if max(x)>0 or max(g)<n: bad.append((w,L[w],'wrong vowel' if max(x) else 'not clear',1.0))
    wd=lev(norm(' '.join(W)),norm(' '.join(fa)))/len(norm(' '.join(W)))
    # pace per part: syllables heard (fa words are unreliable, use the vowels heard) over voiced time
    top=np.percentile(db,90); pc=[]
    for (a,b),x in zip(P,t1): on=(db[int(a/dt):int(b/dt)]>top-22).sum()*dt; pc.append(len(re.findall('[aAeiou]',tg(x)))/max(.1,on))
    ok=not bad and wd<=.05 and max(pc)<=MAXPACE
    print(f"{'PASS' if ok else 'FAIL'} {f}  words off {wd:.0%}  sound off {cost.mean():.2f}  bad words {len(bad)}/{len(W)}  pace max {max(pc):.1f} median {np.median(pc):.1f}")
    for b in bad: print(f'     {b[0]}  want {b[1]}  heard {b[2] or "(nothing)"}  {b[3]}')
    if not quiet:
        for (a,b),x,y,z,p in zip(P,fa,t1,t2,pc): print(f'   {a:5.2f}-{b:5.2f} pace {p:.1f}{" TOO FAST" if p>MAXPACE else ""}  {x}\n        {y}\n        {z}')
if __name__=='__main__':
    for x in sys.argv[1:]: f,_,s=x.partition(':'); test(f,s)
