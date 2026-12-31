"""Assembly for the growing mode of solution 1. args: Z B Zs Bs (maxima of the column runs, main and constraint system; Z includes theta)"""
import sys,json
import numpy as np, flint
import common
from common import Norm,SH
from flint import arb
flint.ctx.prec=300; Z,B,Zs,Bs=map(float,sys.argv[1:5]); z=np.load('data/mode1.npz'); s=float(z['s']); mu=float(z['mu']); d,dmu=float(z['dist']),float(z['dmu']); assert s==SH and Z<1 and Zs<1; r=json.load(open('r0_cfgm.json')); up=1+1e-9
def consts(cfg):
    c=json.load(open(cfg)); N=Norm(c['k1'],c['k2'],c['g']); assert c['k1']<=65/64 and c['k2']<=1.25
    cm=0
    for k in range(4): w=np.zeros((4,1,1)); w[k]=1; cm=max(cm,N.mult(w))
    e=lambda d,dmu:(N.K2(mu)*cm*d+dmu*(N.KD(mu)+N.K2(mu)*N.gam()))*up; return N.K2(mu),e(d,dmu),e(r['d0'],r['dmu0'])       # |(O+s)^-1|, bound of T_true-T
K2,b,b0=consts('cfgm.json'); be=B/(1-Z)*up; Y=be*(r['r0']+b0*r['h'])*up; R=2*Y; assert Y+be*(b*R+K2*R*R/4)<=R*(1-1e-9) and be*(b+K2*R)<1
print('K2 %.5g  background error b %.3e b0 %.3e  |h| %.6g  r0 %.4e  beta %.5g  Y %.3e  radius R %.3e'%(K2,b,b0,r['h'],r['r0'],be,Y,R))
common.SHARP=True; K2s,bs,_=consts('cfgs.json'); bes=Bs/(1-Zs)*up; q=bes*(bs+K2s*R); print('constraint system: beta %.5g, perturbation %.3e < 1'%(bes,q)); assert q<1
S=arb(10)**-80; K=arb('17227262011139106749857559727881918622210'+'3458805781088634788403570540271455648855')*S+arb(0,1)*S; m=arb('1683070789634499695101349790428574207210'+'0199080892966476395293134873313662587505')*S+arb(0,1)*S
sb=arb(s)+arb(0,R); L=2*arb.pi()*sb; mult=L.exp(); pr=lambda x:'%s +- %s'%(x.mid().str(16,radius=False),x.rad().str(3,radius=False)); print('s',pr(sb),'\nmultiplier z',pr(mult),'\nrate',pr(L/K),'\ngamma=1/rate',pr(K/L),'\nkappa z = exp(2 pi (s-mu))',(L-2*arb.pi()*m).exp().str(12),' largest gauge multiplier exp(2 pi mu)',(2*arb.pi()*m).exp().str(12)); assert (L-2*arb.pi()*m)>0
print('|h_true - h| <= %.3e with Re(w4)_{1,0}=1, so h_true is not 0'%R)
