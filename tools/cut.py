"""cut.py EPISODE [sound] : reads episodes/EPISODE.py (SEGS, VO, CAPS, MUSIC), writes out/EPISODE.mp4. "sound" redoes only the sound.
SEGS: (file, in, out, speed, own_sound_gain_db or None)   VO: (file, in, out, at, extra_db)   CAPS: (start, end, speaker, text)
MUSIC: (file, [(from, to, db_below_voice)])   Voices are matched to one level first; the music is set against that level."""
import subprocess,sys,os,html,glob,importlib,re
from concurrent.futures import ThreadPoolExecutor
sys.path[:0]=["episodes","tools"]; os.makedirs("out",exist_ok=True); name=sys.argv[1]; E=importlib.import_module(name); W,H=1080,1920; VOICE=-17
def run(c,**k): return subprocess.run(c,stdin=subprocess.DEVNULL,capture_output=True,text=True,**k)
def lufs(f,a,b,fl=''):
    r=run(['ffmpeg','-hide_banner','-ss',str(a),'-t',str(b-a),'-i',f,'-af',fl+'apad=pad_dur=1,ebur128','-f','null','-']).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
tmp=f'out/caps-{name}'; os.makedirs(tmp,exist_ok=True)
srcs=[]
def idx(f):
    if f not in srcs: srcs.append(f)
    return srcs.index(f)
fc=[];v='';al=[];vo=[];T=0;starts=[];starts0=[]
def zoom(i):
    """E.ZOOM {shot: (how much, centre x, centre y)}: a closer look at the speaker, used where a wait was cut out"""
    if i not in getattr(E,'ZOOM',{}): return ''
    z,x,y=E.ZOOM[i]; w,h=round(W/z/2)*2,round(H/z/2)*2; return f",crop={w}:{h}:{min(max(0,int(W*x-w/2)),W-w)}:{min(max(0,int(H*y-h/2)),H-h)},scale={W}:{H}:flags=lanczos"
AF='aresample=48000,aformat=channel_layouts=stereo'
for i,(f,a,b,sp,g) in enumerate(E.SEGS):
    n=i; srcs.append((f,a,b)); d=(b-a)/sp; nf=round((T+d)*24)-round(T*24); starts.append(round(T,2)); starts0.append(T)
    fc.append(f"[{n}:v]setpts=(PTS-STARTPTS)/{sp},fps=24,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={nf},setpts=PTS-STARTPTS,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}{zoom(i)},setsar=1,format=yuv420p[v{i}]"); v+=f'[v{i}]'
    T+=d
T=round(T,3)
import numpy as np
SR=48000
def pcm(f,a,b,sp=1,hp=False):
    x=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-vn','-af',('highpass=f=90,' if hp else '')+f'atempo={sp}','-ac','2','-ar',str(SR),'-f','f32le','-'],stdin=subprocess.DEVNULL,capture_output=True).stdout
    return np.frombuffer(x,np.float32).reshape(-1,2).copy()
def mixdown():
    """every spoken line is brought to the same loudness (LEVEL, from level.py); music and scene sound sit under it"""
    N=int(T*SR); voice=np.zeros((N,2),np.float32); rest=np.zeros((N,2),np.float32); jobs=[]
    for (f,a,b,sp,g),t in zip(E.SEGS,starts0):
        if g is not None: jobs.append((voice if g==0 else rest,f,a,b,sp,t,None if g==0 else g,.04,.08,False))
    for f,a,b,t,x in E.VO: jobs.append((voice,f,a,b,1,t,('v',x),.03,.06,True))
    mf,parts=E.MUSIC; base=lufs(mf,0,30)
    for a,b,below,off in parts: jobs.append((rest,mf,off,off+b-a,1,a,VOICE-below-base,1,1.5,False))
    def one(j):
        bus,f,a,b,sp,t,g,fi,fo,hp=j; x=pcm(f,a,b,sp,hp)
        if g is None or isinstance(g,tuple): g=VOICE-lufs(f,a,b)+(g[1] if g else 0)
        n1,n2=int(fi*SR),int(fo*SR); x[:n1]*=np.linspace(0,1,n1)[:,None]; x[-n2:]*=np.linspace(1,0,n2)[:,None]
        return bus,int(t*SR),x*10**(g/20)
    with ThreadPoolExecutor(4) as ex: R=list(ex.map(one,jobs))
    for bus,p,x in R: x=x[:max(0,N-p)]; bus[p:p+len(x)]+=x
    env=np.zeros(N,np.float32)
    for a,b,g in getattr(E,'LEVEL',[]): env[max(0,int(a*SR)):int(b*SR)]=g
    k=int(.03*SR); env=np.convolve(env,np.ones(k)/k,'same')
    mix=voice*10**(env[:,None]/20)+rest
    p=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=3.4dB,alimiter=limit=0.84:level=false:attack=3:release=60','-c:a','aac','-b:a','192k',f'out/{name}.a.m4a'],input=mix.astype(np.float32).tobytes(),capture_output=True); return p.stderr.decode()[-300:]
fc.append(f"{v}concat=n={len(E.SEGS)}:v=1:a=0[vc]")
col={'g':'#FF9A5C','m':'#FF8FB1','s':'#8CC8FF','a':'#FFFFFF'}
chrome=os.environ.get('CHROME') or sorted(glob.glob(os.path.expanduser('~/.cache/hyperframes/chrome/chrome-headless-shell/*/*/chrome-headless-shell')))[-1]
def cap(i):
    s,e,k,t=E.CAPS[i]; p=f'{tmp}/{i:02d}'
    h=(f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:V;src:url(file://{os.path.abspath('fonts/Vazirmatn.ttf')});font-weight:100 900}}
html,body{{margin:0;background:transparent}}div{{position:absolute;left:90px;right:90px;top:{getattr(E,'CAPTOP',1290)}px;height:230px;display:flex;align-items:center;justify-content:center;text-align:center;font:800 70px/1.25 V;color:{col[k]};direction:{getattr(E,'DIR','rtl')};text-wrap:balance;-webkit-text-stroke:14px #14110f;paint-order:stroke fill;text-shadow:0 4px 14px rgba(0,0,0,.45)}}</style><div><span>{html.escape(t)}</span></div>""")
    if os.path.exists(p+'.png') and os.path.exists(p+'.html') and open(p+'.html',encoding='utf-8').read()==h: return   # unchanged caption: reuse
    open(p+'.html','w',encoding='utf-8').write(h)
    run([chrome,'--headless','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--default-background-color=00000000',f'--user-data-dir=/tmp/chr-{os.getpid()}-{i}',f'--window-size={W},{H}','--virtual-time-budget=800',f'--screenshot={os.path.abspath(p)}.png','file://'+os.path.abspath(p)+'.html'],check=True)
with ThreadPoolExecutor(4) as ex: list(ex.map(cap,range(len(E.CAPS))))
last='vc'; inp=[]
for i,(s,e,k,t) in enumerate(E.CAPS):
    en=e+.1
    if i+1<len(E.CAPS): en=min(en,E.CAPS[i+1][0])
    inp+=['-i',f'{tmp}/{i:02d}.png']; fc.append(f"[{len(srcs)+i}:v]crop=1080:340:0:1235[k{i}];[{last}][k{i}]overlay=0:1235:enable='between(t,{s:.3f},{en-.001:.3f})'[c{i}]"); last=f'c{i}'
# sound and picture render at the same time; "cut.py NAME sound" redoes only the sound
def go(maps,opts,out,parts):
    c=['ffmpeg','-v','error','-y']
    for f,a,b in srcs: c+=['-ss',str(a),'-t',str(b-a),'-i',f]
    r=run(c+(inp if out.endswith('.v.mp4') else [])+['-filter_complex',';'.join(parts),'-map',maps,'-t',str(T)]+opts+[out]); return r.stderr[-600:]
only='sound' in sys.argv[2:]
with ThreadPoolExecutor(2) as ex:
    j=[ex.submit(mixdown)]
    if not only: j.append(ex.submit(go,f'[{last}]',['-c:v','h264_videotoolbox','-b:v','11M','-maxrate','16M','-bufsize','22M','-profile:v','high','-pix_fmt','yuv420p'],f'out/{name}.v.mp4',fc))
    print(''.join(x.result() for x in j))
r=run(['ffmpeg','-v','error','-y','-i',f'out/{name}.v.mp4','-i',f'out/{name}.a.m4a','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',f'out/{name}.mp4'])
print(r.stderr[-300:],name,T,'s; shots start at',starts)
