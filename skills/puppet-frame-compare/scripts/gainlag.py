"""How one part follows another: gain, lag, fit, overshoot, rise time.
python gainlag.py TRACK.json LEAD PART [PART ...]
TRACK = {"t":[seconds...], "nose":[px...], "collar":[px...]}   one axis per name, frames without a score left out in all lists.
Same call for the clip and for the puppet, then compare the two print-outs. Needs numpy.
Positive lag = the part is late. Trust it only when fit is .9 or more and the move holds at least one turn back."""
import json,sys
import numpy as np
if len(sys.argv)<4:sys.exit(__doc__)
J=json.load(open(sys.argv[1],encoding='utf-8'));t=np.array(J['t'],float);dt=np.median(np.diff(t))/8;T=np.arange(t[0],t[-1],dt)
g=lambda n:np.interp(T,t,np.array(J[n],float))
def shape(n):
    y=g(n);a,b=y[:8].mean(),y[-8:].mean();d=b-a;w=np.ptp(y)
    if abs(d)<.3*w:return f'{n}: comes back to its start, travel {w:.1f}'
    q=(y-a)/d;i,j=np.argmax(q>=.1),np.argmax(q>=.9);late=np.nonzero(abs(q-1)>.05)[0]
    return f'{n}: travel {d:.1f}, 10-90 % in {T[j]-T[i]:.2f} s, overshoot {max(0,q.max()-1)*100:.0f} %, within 5 % after {T[min(late[-1]+1,len(T)-1)]-T[i]:.2f} s'
L=g(sys.argv[2]);print(shape(sys.argv[2]));M=int(min(.6,(T[-1]-T[0])/3)/dt)
for p in sys.argv[3:]:
    y=g(p);best=None
    for s in range(-M,M+1):
        a,b=(L[:len(L)-s],y[s:]) if s>=0 else (L[-s:],y[:s])
        a,b=a-a.mean(),b-b.mean();r=float((a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-12))
        if best is None or r>best[0]:best=(r,s*dt,float((a*b).sum()/((a*a).sum()+1e-12)))
    print(shape(p));print(f'  follows {sys.argv[2]}: gain {best[2]:.2f}, lag {best[1]:+.3f} s, fit {best[0]:.2f}'+('' if best[0]>=.9 else '   WEAK: do not quote'))
