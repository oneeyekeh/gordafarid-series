"""syllables.py WAV a b : one line per vowel (syllable): time, length, loudness against the loudest syllable, F1/F2, nearest vowel. Shows swallowed endings (missing or very quiet) and wrong vowels at once."""
import sys,subprocess,numpy as np; sys.path.insert(0,'tools')
from formant import formants
f,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); V={'u':(340,850),'o':(500,1000),'â':(700,1150),'a':(850,1650),'e':(550,2100),'i':(330,2600)}
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout,np.float32)
h=80; e=np.array([20*np.log10(np.sqrt((x[i:i+320]**2).mean())+1e-6) for i in range(0,len(x)-320,h)]); e=np.convolve(e,np.ones(5)/5,'same'); top=e.max(); segs=[]
pk=[i for i in range(2,len(e)-2) if e[i]==e[max(0,i-8):i+9].max() and e[i]>top-24]
for i in pk:
    l=r=i
    while l>0 and e[l-1]>e[i]-5: l-=1
    while r<len(e)-1 and e[r+1]>e[i]-5: r+=1
    t0,t1=a+l*h/16000,a+r*h/16000+.02; F=formants(f,t0,max(t1,t0+.05))
    if not F: continue
    m=np.median([z[1:] for z in F],0); v=min(V,key=lambda n:abs(np.log(m[0]/V[n][0]))*1.3+abs(np.log(m[1]/V[n][1]))); print(f"  {t0:.2f}-{t1:.2f} {e[i]-top:5.0f} dB  {m[0]:.0f}/{m[1]:.0f}  {v}")
