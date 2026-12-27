"""The older cutter, kept only because episode 1 was made with it. From the repo root: python3 episodes/ep1/cut.py ep1-fa
Condo take keeps its own sound; flashback shots play low under lines lifted from the same take."""
import subprocess,sys,json,os,html,glob
from edl import EDL
name=sys.argv[1]; e=EDL[name]
W,H=1080,1920
tmp=f'out/caps-{name}'; os.makedirs(tmp,exist_ok=True)
for f in glob.glob(tmp+'/*'): os.remove(f)
srcs=[]
def idx(f):
    if f not in srcs: srcs.append(f)
    return srcs.index(f)
fc=[];T=0;maps=[];vl='';al=[]
for i,(f,a,b,kind) in enumerate(e['segs']):
    n=idx(f); d=b-a
    grade=e.get('grade',{}).get(i,'')
    fc.append(f"[{n}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=24,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1{','+grade if grade else ''},format=yuv420p[v{i}]")
    vl+=f'[v{i}]'
    g=1.0 if kind=='condo' else e.get('amb',0.45)
    if not(kind=='condo' and e.get('bed')): fc.append(f"[{n}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume={g},afade=t=in:d=0.03,afade=t=out:st={d-0.05}:d=0.05,adelay={int(T*1000)}:all=1[a{i}]"); (kind=='condo' and e.get('bed')) or al.append(f'[a{i}]')
    if kind=='condo': maps.append((a,b,T))
    T+=d
for j,(f,a,b,t) in enumerate(e['vo']):
    n=idx(f); d=b-a
    fc.append(f"[{n}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume={e.get('vogain',1.15)},afade=t=in:d=0.02,afade=t=out:st={d-0.04}:d=0.04,adelay={int(t*1000)}:all=1[o{j}]"); al.append(f'[o{j}]')
    maps.insert(0,(a,b,t))
if e.get('bed'):   # one unbroken talk track; pictures are cut on top of it
    f,a,b=e['bed']; n=idx(f); fc.append(f"[{n}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,asplit=2[bed][key]"); al.insert(0,'[bed]'); maps=[(a,b,0)]
    if e.get('music'):
        n=idx(e['music']); fc.append(f"[{n}:a]atrim=0:{T},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-24,aresample=48000,volume={e.get('mgain',1)},afade=t=out:st={T-1.2}:d=1.2[mu0];[mu0][key]sidechaincompress=threshold=0.03:ratio=3:attack=15:release=350[mu]"); al.append('[mu]')
    else: fc.append('[key]anullsink')
def at(s):
    for a,b,t in maps:
        if a-0.02<=s<=b+0.02: return t+s-a
    raise SystemExit(f'cue {s} not in the cut')
fc.append(f"{vl}concat=n={len(e['segs'])}:v=1:a=0[vc]")
fc.append(f"{''.join(al)}amix=inputs={len(al)}:normalize=0:duration=longest,atrim=0:{T},loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
rtl=e.get('rtl'); col={'g':'#FF9A5C','m':'#FF8FB1','s':'#8CC8FF','a':'#FFFFFF'}
chrome=os.environ.get('CHROME') or sorted(glob.glob(os.path.expanduser('~/.cache/hyperframes/chrome/chrome-headless-shell/*/*/chrome-headless-shell')))[-1]
cues=[(at(a),k,t) for a,b,k,t in e['caps']]; ends=[at(a)+(b-a) for a,b,k,t in e['caps']]
last='vc'; inputs=[]
for i,(s,k,t) in enumerate(cues):
    en=max(ends[i]+0.12,s+0.5)
    if i+1<len(cues): en=min(en,cues[i+1][0])
    p=f'{tmp}/{i:02d}'
    open(p+'.html','w',encoding='utf-8').write(f"""<!doctype html><meta charset=utf-8><style>@font-face{{font-family:V;src:url(file://{os.path.abspath('fonts/Vazirmatn.ttf')});font-weight:100 900}}
html,body{{margin:0;background:transparent}}div{{position:absolute;left:90px;right:90px;top:1290px;height:230px;display:flex;align-items:center;justify-content:center;text-align:center;font:800 {72 if rtl else 70}px/1.22 V;color:{col[k]};direction:{'rtl' if rtl else 'ltr'};text-wrap:balance;-webkit-text-stroke:14px #14110f;paint-order:stroke fill;text-shadow:0 4px 14px rgba(0,0,0,.45)}}</style><div><span>{html.escape(t)}</span></div>""")
    subprocess.run([chrome,'--headless','--no-sandbox','--allow-file-access-from-files','--hide-scrollbars','--default-background-color=00000000',f'--window-size={W},{H}','--virtual-time-budget=800',f'--screenshot={os.path.abspath(p)}.png','file://'+os.path.abspath(p)+'.html'],check=True,stdin=subprocess.DEVNULL,stderr=subprocess.DEVNULL,stdout=subprocess.DEVNULL)
    n=len(srcs)+i; inputs+=['-i',p+'.png']
    fc.append(f"[{last}][{n}:v]overlay=0:0:enable='between(t,{s:.3f},{en-0.001:.3f})'[c{i}]"); last=f'c{i}'
cmd=['ffmpeg','-v','error','-y']
for f in srcs: cmd+=['-i',f]
out=f'out/{name}.mp4'
cmd+=inputs+['-filter_complex',';'.join(fc),'-map',f'[{last}]','-map','[aout]','-t',f'{T:.3f}','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out]
subprocess.run(cmd,check=True,stdin=subprocess.DEVNULL)
print(out,round(T,2),'s')
