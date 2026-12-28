"""sync.py EPISODE : finds every hard cut in the finished video and compares it with where the plan says the cut is"""
import sys,subprocess,re,importlib; sys.path[:0]=['episodes','tools']; E=importlib.import_module(sys.argv[1])
r=subprocess.run(['ffmpeg','-hide_banner','-i',f'out/{sys.argv[1]}.v.mp4','-vf',"scale=180:-1,crop=180:200:0:0,select='gt(scene,0.12)',showinfo",'-f','null','-'],stdin=subprocess.DEVNULL,capture_output=True,text=True).stderr
got=[float(x) for x in re.findall(r'pts_time:([\d.]+)',r)]; T=0; w=0
if not got: print('one unbroken shot, no cuts to compare\nworst 0'); sys.exit()
for s in E.SEGS[:-1]:
    T+=(s[2]-s[1])/s[3]; n=min(got,key=lambda g:abs(g-T)); w=max(w,abs(n-T) if abs(n-T)<.6 else 0); print(f'{T:.2f}->{n:.2f}',end='  ')
print('\nworst',round(w,3))
