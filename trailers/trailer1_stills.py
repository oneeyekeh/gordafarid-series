"""stills.py : two close-ups made from corrected pictures (no generated video, no sound): n1 eyes in the dark, n5 fire lights in her eyes."""
import numpy as np,subprocess,sys
from PIL import Image,ImageFilter
W,H,FPS=1080,1920,24
def load(p): 
    im=Image.open(p).convert('RGB'); return im.resize((1088*2,1920*2),Image.LANCZOS)
def view(im,z,cx,cy):
    w=im.width/z*(W/1088); h=im.height/z; x=(im.width-w)*cx; y=(im.height-h)*cy
    return np.asarray(im.resize((W,H),Image.BICUBIC,box=(x,y,x+w,y+h))).astype(np.float32)
def specks(n,seed,up):
    r=np.random.default_rng(seed); return dict(x=r.uniform(0,W,n),y=r.uniform(0,H,n),s=r.uniform(1.5,4.5,n),vx=r.uniform(-25,25,n),vy=(-1 if up else 1)*r.uniform(20,90,n)*(4 if up else 1),p=r.uniform(0,6,n))
yy,xx=np.mgrid[-14:15,-14:15]
def dust(a,q,t,col,amp,mask=None):
    for i in range(len(q['x'])):
        x=int(q['x'][i]+q['vx'][i]*t+12*np.sin(2*t+q['p'][i]))%W; y=int(q['y'][i]+q['vy'][i]*t)%H
        if not(15<x<W-15 and 15<y<H-15): continue
        g=np.exp(-(xx**2+yy**2)/(2*q['s'][i]**2))*amp*(.6+.4*np.sin(5*t+q['p'][i]))
        if mask is not None: g=g*mask(y)
        a[y-14:y+15,x-14:x+15]+=g[...,None]*col
def make(out,sec,fn):
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','10','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for i in range(round(sec*FPS)): p.stdin.write(np.clip(fn(i/FPS),0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
ease=lambda u:u*u*(3-2*u)
if sys.argv[1]=='1':
    k=load('fix/k1.png'); q=specks(60,3,False)
    def f(t):
        u=t/1.6; a=view(k,1+.16*u,.5,.42); a*=.72+.42*ease(min(1,u*1.3))+.03*np.sin(11*t)
        dust(a,q,t,np.array([255,190,110]),.75,lambda y:1. if 560<y<960 else .25); return a
    make('n1.mp4',1.6,f)
else:
    k=load('fix/k5b.png'); kf=load('fix/k5f.png'); q=specks(45,5,True)
    def f(t):
        z=1+.45*ease(min(1,t/1.3)); m=ease(np.clip((t-.25)/.3,0,1)); sh=.004*np.sin(23*t)
        A=view(k,z,.5+sh,.40); B=view(kf,z,.5+sh,.40); a=A*(1-m)+B*m
        if m>0:
            d=np.clip((B-A).max(2)-45,0,255).astype(np.uint8); g=np.asarray(Image.fromarray(d).resize((W//4,H//4)).filter(ImageFilter.GaussianBlur(14)).resize((W,H),Image.BICUBIC)).astype(np.float32)
            a+=g[...,None]*np.array([1.5,.75,.2])*m*(1+.25*np.sin(19*t))
        dust(a,q,t,np.array([255,150,60]),.9*(.3+.7*m)); return a
    make('n5.mp4',1.4,f)
