"""gaps.py FILE : every silence of .12 s or more (start, length)"""
import sys,numpy as np; sys.path.insert(0,'tools'); from rhythm import rms
for f in sys.argv[1:]:
    db,dt=rms(f); on=db>np.percentile(db,90)-20; i=0; out=[]
    while i<len(on):
        j=i
        while j<len(on) and on[j]==on[i]: j+=1
        if not on[i] and (j-i)*dt>=.1: out.append(f'{i*dt:.2f}+{(j-i)*dt:.2f}')
        i=j
    print(f,' '.join(out))
