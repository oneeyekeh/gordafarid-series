"""formant.py file t0 t1 : tongue position of the vowel between t0 and t1 (F1,F2 in Hz). Persian o is about F1 450-600, F2 800-1200; short a is about F1 750-1000, F2 1400-1900."""
import sys,subprocess,numpy as np
def formants(f,a,b):
    sr=10000; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout,np.float32)
    n=int(.025*sr); out=[]; pk=max((np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,50)),default=0)
    for i in range(0,len(x)-n,50):
        w=x[i:i+n]; e=np.sqrt((w**2).mean())
        if e<.35*pk: continue
        w=np.append(w[0],w[1:]-.97*w[:-1])*np.hamming(n); p=11
        r=np.array([w[:n-k]@w[k:] for k in range(p+1)]); R=np.array([[r[abs(i-j)] for j in range(p)] for i in range(p)])
        c=np.linalg.solve(R+1e-9*r[0]*np.eye(p),r[1:]); z=np.roots(np.append(1,-c)); z=z[z.imag>0.01]
        fr=np.angle(z)*sr/2/np.pi; bw=-np.log(abs(z))*sr/np.pi; fr=sorted(q for q,k in zip(fr,bw) if q>200 and k<500)
        if len(fr)>1: out.append((round(a+i/sr,2),int(fr[0]),int(fr[1])))
    return out
if __name__=='__main__':
    o=formants(sys.argv[1],float(sys.argv[2]),float(sys.argv[3])); print('median F1 %d F2 %d'%tuple(np.median([q[1:] for q in o],0)), o)
