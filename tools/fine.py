"""fine.py FILE a b : loudness every 5 ms, to place a cut in a true gap"""
import sys,subprocess,numpy as np
f,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout,np.float32)
print(' '.join(f'{i*.005:.3f}:{10*np.log10((x[i*80:i*80+80]**2).mean()+1e-9):.0f}' for i in range(int(a/.005),int(b/.005))))
