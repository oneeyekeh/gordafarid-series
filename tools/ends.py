"""ends.py EPISODE : for every spoken piece, is the voice still sounding where it is cut? (level just before the cut against the piece's own level; and what comes right after in the take)"""
import sys,importlib,subprocess,numpy as np
sys.path[:0]=['episodes','tools']; E=importlib.import_module(sys.argv[1])
def lv(f,a,b):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,a)),'-t',str(b-a),'-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout,np.float32); return 20*np.log10(np.sqrt((x**2).mean())+1e-6) if len(x) else -99
for f,a,b,t,_ in E.VO:
    m=lv(f,a,b); i=lv(f,a,a+.04)-m; o=lv(f,b-.06,b)-m; n=lv(f,b,b+.06)-m
    print(f"{t:6.2f}s {f[6:]:9} {a:6.2f}-{b:6.2f}  start {i:5.0f}  end {o:5.0f}  after {n:5.0f}  {'CUT OFF' if o>-9 and n>-15 else ''}{' CLIPPED START' if i>-6 else ''}")
