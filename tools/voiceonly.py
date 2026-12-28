"""voiceonly.py EPISODE : the episode's voices alone (no music, no anime sound), for measuring rhythm -> out/vo-EPISODE.wav"""
import sys,importlib,subprocess,numpy as np
sys.path[:0]=['episodes','tools']; n=sys.argv[1]; E=importlib.import_module(n); SR=16000
T=max(t+(b-a) for f,a,b,t,x in E.VO)+.1; o=np.zeros(int(T*SR)+SR,np.float32)
for f,a,b,t,x in E.VO:
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout,np.float32)
    y=y*(.1/(np.sqrt(np.sort(y**2)[len(y)//2:].mean())+1e-9)) if x==0 else y   # every spoken piece at one loudness: takes differ by 10 dB and a quiet one looks "too fast" to say.py
    p=int(t*SR); o[p:p+len(y)]+=y
o=o[:int(T*SR)]; subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',f'out/vo-{n}.wav'],input=o.tobytes())
