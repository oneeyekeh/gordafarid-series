"""level.py EPISODE : measure each caption's line in the first cut, write LEVEL gains so all lines match (-14.5), then cut again."""
import sys,importlib,re,subprocess
sys.path[:0]=['episodes','tools']; n=sys.argv[1]; p=f'episodes/{n}.py'; E=importlib.import_module(n); from mix import lufs
L=[(s-.05,round((E.CAPS[i+1][0] if i+1<len(E.CAPS) and E.CAPS[i+1][0]-e<.25 else e+.1)-.051,3),round(max(-4,min(6,-14.5-lufs(f'out/{n}.mp4',s,e))),2)) for i,(s,e,k,t) in enumerate(E.CAPS) if k!='a']
s=open(p,encoding='utf-8').read(); s=re.sub(r'\nLEVEL=.*','',s); open(p,'w',encoding='utf-8').write(s.rstrip()+'\nLEVEL='+repr(L)+'\n'); print(L)
