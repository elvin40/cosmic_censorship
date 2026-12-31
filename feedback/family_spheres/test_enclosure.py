"""random boxes (width 0 .. 0.1, including corners): do the double values lie in the affine enclosures?"""
import lib, ctypes as ct, numpy as np
from lib import P, _p, ar
T=ct.CDLL('./sph_test.dylib'); T.enc.argtypes=[ct.c_int,ct.c_int,P,P,ct.c_int,P,P,ct.c_int,P]
rng=np.random.default_rng(2); cnt={}; wm=0
for t in range(200000):
    ch=int(rng.integers(1,3)); which=int(rng.integers(4)); mid=1 if which==3 else (0 if which==0 else int(rng.integers(2)));
    if which==2: ch=2
    hw=10**rng.uniform(-9,-1.2); lo=np.array([rng.uniform(0,3) if ch==1 else rng.uniform(0,.33),rng.uniform(0,.5) if mid else rng.uniform(.05,.9),rng.uniform(0,.9),rng.uniform(0,1.5),rng.uniform(0,3.1)]); w=hw*rng.uniform(0,1,5)
    bx=np.c_[lo,lo+w].ravel(); fr=np.where(rng.random(5)<.5,rng.integers(0,2,5),rng.random(5)).astype(float); y0=np.r_[rng.random(),rng.normal(size=5)]; y1=np.r_[rng.random(),rng.normal(size=5)]; o=np.zeros(1)
    r=T.enc(ch,mid,_p(ar(bx)),_p(ar(fr)),which,_p(ar(y0)),_p(ar(y1)),2,_p(o)); cnt[(which,r)]=cnt.get((which,r),0)+1
    if r!=2: wm=max(wm,o[0])
print('(evaluator,result): 1 inside, 0 outside, 2 undefined on box',cnt,'max |value-centre|/radius',wm)
