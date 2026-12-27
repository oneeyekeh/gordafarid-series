"""Join the Persian takes into one tight talk track: python3 fa_master.py [take2.mp4 ending.mp4]"""
import subprocess,sys
PIECES=[(0,0,15.95),(0,16.1,21.45),(1,.72,2.14),(1,2.98,6.24),(1,6.66,8.62),(1,8.98,13.42),(1,13.98,16.95)]
def at(src,s):            # time in a take -> time in the master
    t=0
    for k,a,b in PIECES:
        if k==src and a-.05<=s<=b+.05: return round(t+min(max(s,a),b)-a,3)
        t+=b-a
    raise SystemExit(f'{src} {s} was cut out')
TOTAL=round(sum(b-a for _,a,b in PIECES),3)
if __name__=='__main__':
    f=sys.argv[1:3] or ['takes/fa2.mp4','takes/fa-e1.mp4']; fc=''; m=''
    for i,(k,a,b) in enumerate(PIECES):
        fc+=f"[{k}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=24,scale=1080:1920:flags=lanczos,setsar=1[v{i}];[{k}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,afade=t=out:st={b-a-.03:.3f}:d=0.03[a{i}];"; m+=f'[v{i}][a{i}]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f[0],'-i',f[1],'-filter_complex',fc+m+f'concat=n={len(PIECES)}:v=1:a=1[v][a]','-map','[v]','-map','[a]','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','takes/fa-master.mp4'],check=True,stdin=subprocess.DEVNULL); print('master',TOTAL)
