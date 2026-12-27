"""mix.py EPISODE : how far the music sits below the voice while people talk (dB)"""
import sys,importlib,subprocess,re
def lufs(f,a,b):
    r=subprocess.run(['ffmpeg','-hide_banner','-ss',str(a),'-t',str(b-a),'-i',f,'-af','apad=pad_dur=1,ebur128','-f','null','-'],stdin=subprocess.DEVNULL,capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
if __name__=='__main__':
    sys.path[:0]=['episodes','tools']; E=importlib.import_module(sys.argv[1])
    mf,parts=E.MUSIC; base=lufs(mf,0,30)
    for a,b,below,off in parts:
        loud=lufs(mf,off,off+b-a)-base
        print(f'music {a}-{b}s: average {below-loud:.1f} dB below the voice; loudest 3 s {below-max(lufs(mf,off+x,off+x+3)-base for x in range(0,int(b-a)-3,2)):.1f} dB below')
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex: V=list(ex.map(lambda c:lufs(f'out/{sys.argv[1]}.mp4',c[0],c[1]),E.CAPS))
    for v,c in zip(V,E.CAPS): print(f'{v:6.1f} LUFS  {c[3]}')
