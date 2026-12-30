"""trailer1.py : cuts the 40 s series trailer. Run it in the folder that holds the clips. Each row: (length on screen, file, in, out, sound effects dB). Every length sits on the 120 bpm grid of music40.wav."""
import subprocess,os,sys,numpy as np
A,B,C,D,E,F=[f't{c}.mp4' for c in 'ABCDEF']
if not os.path.exists(F): F=None
N1,N2,N3,N4,N5,N6,N7,END,FP='n1.mp4','n2.mp4','n3.mp4','n4.mp4','n5.mp4','n6.mp4','n7.mp4','tEnd.mp4','tFp.mp4'
if not os.path.exists(N7): N7=B
R=[(1.5,A,.5,2.0,-4),(1.5,N1,0,1.5,-99),(1,A,6.45,7.7,-2),(1,A,7.88,9.2,-4),(1.5,FP,.75,3.6,-6),(1.5,N2,1.3,3.95,-8),
 # drop
 (1.5,B,.6,2.33,-12),(1,B,2.55,3.7,-12),(1,N7,2.1,3.95,-10) if N7!=B else (1,B,4.6,5.7,-10),(1,B,5.84,6.6,-10),(.5,N3,.1,.75,-14),(.5,B,10.2,10.7,-14),(1,B,12.95,14.7,-10),
 (1,C,.45,1.8,-12),(1,C,2.1,3.3,-14),(.5,C,5.4,6.2,-14),(.5,N4,.55,1.05,-10),(1,C,8.9,10.2,-9),(.5,C,10.9,11.5,-12),(1,C,13.0,14.9,-10),
 # flute
 (1.5,D,.6,2.1,-18),(1.5,D,2.6,4.8,-18),(1,D,5.1,6.6,-18),
 # last part
 (1,D,7.4,8.9,-9),(.5,D,9.0,9.5,-9),(.5,D,10.55,11.1,-12),(1,D,12.0,12.95,-12),(1,D,13.5,14.95,-12),
 (1.5,E,.8,3.5,-8),(1.5,N6,.3,2.7,-12),(1,N5,0,1.0,-99),(1,E,8.9,10.4,-10),(.5,E,11.45,12.0,-12),(.5,E,10.7,11.3,-10),(.5,E,12.2,12.75,-12),(.5,N3,1.4,2.0,-14),
 (.25,C,3.4,3.65,-14),(.25,B,10.9,11.15,-14),(.25,C,14.6,14.85,-14),(.25,N5,1.05,1.3,-99),
 (4,END,0,4.0,-99)]
T=sum(r[0] for r in R); assert abs(T-40)<1e-6,T
FPS=24; W,H=1080,1920; inp=[];fc=[]
for i,(d,f,a,b,g) in enumerate(R):
    lo,hi=min(a,b),max(a,b); inp+=['-ss',f'{lo:.3f}','-t',f'{hi-lo+.1:.3f}','-i',f]; n=round(d*FPS)
    rev='trim=0:%.3f,reverse,'%(hi-lo) if b<a else ''
    fc.append(f"[{i}:v]{rev}setpts=(PTS-STARTPTS)*{d/(hi-lo):.5f},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},tpad=stop_mode=clone:stop_duration=1,trim=end_frame={n},setpts=N/{FPS}/TB,format=yuv420p,setsar=1[v{i}]")
N=len(R); inp+=['-loop','1','-t','4','-r',str(FPS),'-i','title.png']
fc.append(''.join(f'[v{i}]' for i in range(N))+f"concat=n={N}:v=1:a=0[c]")
fc.append(f"[{N}:v]format=rgba,scale=850:-1,fade=in:st=0:d=0.5:alpha=1,setpts=PTS+36.25/TB[t]")
fc.append(f"[c][t]overlay=121:-30:enable='gte(t,36.25)':eof_action=repeat,fade=in:st=0:d=0.35,fade=out:st=39.35:d=0.65[v]")
def audio():
    SR=48000; m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','music40.wav','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy(); t=0
    tt=np.arange(len(m))/SR; m*=(10**(np.interp(tt,[0,7.4,7.95,8,19.98,20.02,23.6,23.95,24],[8,8,5,0,0,5.5,5.5,4,0])/20))[:,None].astype(np.float32)
    for d,f,a,b,g in R:
        if g>-60:
            s=abs(b-a)/d; at=f'atempo={min(2,s):.4f}'
            x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-af',at,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)[:int(d*SR)].copy()
            k=min(len(x)//2,int(.02*SR)); r=np.linspace(0,1,k)[:,None]; x[:k]*=r; x[-k:]*=r[::-1]; i=int(t*SR); x=x[:len(m)-i]; m[i:i+len(x)]+=x*10**(g/20)
        t+=d
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=1.2dB,alimiter=limit=0.84:level=false','-c:a','aac','-b:a','256k','a.m4a'],input=m.tobytes())
audio()
r=subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map','[v]','-c:v','h264_videotoolbox','-b:v','12M','-r',str(FPS),'-t','40','v.mp4'],capture_output=True,text=True); print(r.stderr[-600:])
subprocess.run(['ffmpeg','-v','error','-y','-i','v.mp4','-i','a.m4a','-c','copy','-movflags','+faststart','trailer.mp4'])
# one picture per shot: first and last frame
t=0; S=[]
for d,*_ in R: S+=[round((t+.03)*FPS),round((t+d)*FPS)-2]; t+=d
S=sorted(set(S)); e='+'.join(f'eq(n\\,{x})' for x in S)
subprocess.run(['ffmpeg','-v','error','-y','-i','v.mp4','-vf',f"select='{e}',scale=150:-1,tile=14x6",'-frames:v','1','-fps_mode','vfr','sheet.jpg'])
