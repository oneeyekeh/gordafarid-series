"""trailer1_music.py : keeps 40 s of the full track, joined on bar lines, and writes music40.wav."""
import subprocess,numpy as np
SR=48000
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
x=rd('mB.mp3'); O=.42-.03
S=[(0,20),(32,48),(56,59.55)]   # bars kept, seconds from the first beat; each join is on a bar line
out=np.zeros((int(41*SR),2),np.float32); t=0; f=int(.012*SR)
for a,b in S:
    s=x[int((O+a)*SR):int((O+b)*SR)+f].copy(); r=np.linspace(0,1,f)[:,None]
    if t: s[:f]*=r
    s[-f:]*=r[::-1]; i=int(t*SR); out[i:i+len(s)]+=s; t+=b-a
print('length',t)
out[int(39.0*SR):int(40*SR)]*=np.linspace(1,0,SR)[:,None]**1.5; out=out[:40*SR]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','music40.wav'],input=out.tobytes())
