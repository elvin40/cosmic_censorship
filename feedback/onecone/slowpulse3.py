"""Second discretization for slowpulse minimizers: h on [0,1] from theta, h=theta+int theta dr/r; allorder/onecone.py. Also all profiles of localv/prof.json."""
import sys,json,numpy as np
sys.path.insert(0,'../allorder')
from onecone import rate
def setG(x,h,G):
    a,b=0.,1.
    while rate(x,b*h,1.,1.)[2]<G: b*=2
    for _ in range(60):
        m=(a+b)/2
        if rate(x,m*h,1.,1.)[2]>G: b=m
        else: a=m
    return rate(x,b*h,1.,1.)
def hh(t,th):
    x=t/(1+t);f=th/(t*(1+t));ph=np.r_[0,np.cumsum((f[1:]*t[1:]+f[:-1]*t[:-1])/2*np.diff(np.log(t)))];h=th+ph;return np.r_[0,x,1.],np.r_[0,h,h[-1]]-h[-1]
for l in open('slowpulse.jsonl'):
    d=json.loads(l)
    if d['kind'] not in('opt','hop') or d['A']>700: continue
    r=[]
    for n in(8000,32000):
        t=np.geomspace(d['eps']*1e-2,10**(d['hi']+3),n);th=np.interp(np.log10(t),np.linspace(d['lo'],d['hi'],len(d['y'])),d['y'])*t**2/(t**2+d['eps']**2);q=setG(*hh(t,th),d['Gset']);r.append(q[0]/(q[1]*q[2]))
    print(d['kind'],'eps',d['eps'],'G',d['Gset'],'box',d['lo'],d['hi'],'core %.4f second code %.4f %.4f A %.4g'%(d['refined'],*r,q[5]),flush=True)
LK=np.r_[np.linspace(-9,-5,5),np.linspace(-4.5,0,16)]
from scipy.interpolate import PchipInterpolator as PI
lo=1e9
for p in json.load(open('../localv/prof.json')):
    n=20;z=np.array(p['z']);T=np.r_[p['x'],p['m']*np.tanh(z[:n])];C=np.r_[p['x'],z[n:]]
    for c in(None,0,.03,-.03,.1,-.1,1,-1):
        t=np.geomspace(p['eps']*1e-2,1e6,12000);x=t/(1+t);l=np.log(x);sl=lambda K:np.where(l>LK[0],PI(LK,K)(np.clip(l,LK[0],0)),p['x']*x*x/(x*x+p['eps']**2))
        th=sl(C) if c is None else sl(T)+c*sl(C);X,h=hh(t,th);own=rate(X,h,1.,1.);A=own[5]
        if own[5]<700: lo=min(lo,own[0]/(own[1]*own[2])) if own[2]<=1 else lo
        q=setG(X,h,1.) ;v=q[0]/(q[1]*q[2])
        print('prof x %.1f'%p['x'],'dir' if c is None else 'theta%+g chi'%c,'own G %.3g A %.3g ratio %.4g | at G=1 A %.3g ratio %.4g'%(own[2],own[5],own[0]/(own[1]*own[2]),q[5],v),flush=True)
