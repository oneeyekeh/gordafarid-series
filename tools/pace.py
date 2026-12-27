"""pace.py out/EPISODE.mp4:EPISODE ... : how fast each line is really spoken (syllables per second while the voice sounds). Syllables are counted from the written line.
Uses the cut's CAPS and its finished sound. Persian: every written long vowel (ا آ و ی) or hidden short vowel is one syllable; hand counts in SYL win."""
import sys,importlib,numpy as np,subprocess
sys.path[:0]=['episodes','tools']
from syl import count
from rhythm import rms
def main(n,mod):
    E=importlib.import_module(mod); f=n; db,dt=rms(f); out=[]
    top=np.percentile(db,90)
    for a,b,k,t in E.CAPS:
        if k=='a': continue
        i,j=int(a/dt),int(b/dt); on=(db[i:j]>top-22).sum()*dt; s=count(t); out.append((s/max(on,.1),k,t,round(b-a,2),s))
    return out
if __name__=='__main__':
    for x in sys.argv[1:]:
        f,m=x.split(':'); R=main(f,m); print(f'== {f} median {np.median([r[0] for r in R]):.1f} syll/s')
        for r in R: print(f'{r[0]:5.1f} {r[1]} {r[3]:5.2f}s {r[4]:3d} {r[2]}')
