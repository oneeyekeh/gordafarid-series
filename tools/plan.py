"""plan.py : turns an episode's plan into the shots, voices and captions that cut.py needs. Used by every episode from episode 4 on.
PARTS: (take, start, end, pauses, anime, lines), all in take time.
  pauses [(time inside a silence, seconds added; negative = shorter wait)]   more than .2 s shorter becomes a cut, less is a small speed-up
  anime  [(from, to, file, in, out[, 0 = mute])]   laid over the talk; a pause may fall inside it
  lines  [(from, to, who, text)]
CLOSE: {(take, time): (zoom, centre x, centre y)}   a closer look at whoever speaks, from that shot until the next cut
END: (file, in, seconds, speed, text), or None for a plain selfie with no end card"""
import os
def src(n): return f'takes/{n}.mov' if os.path.exists(f'takes/{n}.mov') else f'takes/{n}.mp4'
def hd(n): return f'takes/{n}-1080.mp4' if os.path.exists(f'takes/{n}-1080.mp4') else src(n)
def build(PARTS,CLOSE,END):
    SEGS=[];VO=[];CAPS=[];ZOOM={};T=0
    now=lambda:sum((q[2]-q[1])/q[3] for q in SEGS)
    for take,s,e,gaps,cover,lines in PARTS:
        T0=T; at=lambda t,after=True:T0+t-s+sum(g for x,g in gaps if (x<t or (after and x==t)))
        c=s
        for x,g in gaps+[(e,0)]: VO.append((src(take),c,x,round(at(c),3),0 if any(p<x and q>c for p,q,*_ in lines) else -14)); c=x   # a stretch with no words (a chair, a step) stays quiet
        def kit(a,b):
            c=a; z=CLOSE.get((take,a))
            def put(p,q,sp):
                if q-p<.02: return
                if z: ZOOM[len(SEGS)]=z
                SEGS.append((hd(take),round(p,3),round(q,3),sp,None))
            for x,g in gaps:
                if a<x<b:
                    if g<-.2: put(c,x+g/2,1); c=x-g/2; z=CLOSE.get((take,x)); continue
                    h=.07 if g>0 else .2; put(c,x-h,1); put(x-h,x+h,2*h/(2*h+g)); c=x+h
            put(c,b,1)
        cur=s
        for a,b,f,i,o,*mute in cover:
            if a-cur>.02: kit(cur,a)
            SEGS.append((f,i,o,(o-i)/(at(b)-now()),None if mute else -17)); cur=b
        if e-cur>.02: kit(cur,e)
        for a,b,k,w in lines: CAPS.append((round(at(a),2),round(at(b,False),2),k,w))
        T=at(e)
    if END:
        f,i,d,sp,text=END; SEGS.append((f,i,i+d*sp,sp,-17)); CAPS.append((round(T+.05,2),round(T+d-.1,2),'a',text)); T+=d
    assert abs(T-now())<.03,(T,now())
    return SEGS,VO,CAPS,ZOOM,T
