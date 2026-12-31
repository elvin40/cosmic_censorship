"""Both inequalities on the data P, Q of LOCALV.md, lines through zero: (a) data itself scaled, (b) its direction scaled; actual amplitude, then 0.3..0.999 of threshold; geometric last cells; two grids."""
import sys;sys.path.insert(1,'../localv');from lab import *
from gauss import pieces
P=dict(x=.9,B=1.,s=.22,db=-35.,eps=6e-27,A=1.7e-5,c=.0067);Q=dict(P,db=-87.,eps=4e-59)
for nm,p in (('P',P),('Q',Q)):
    for w in ('data','direction'):
        for N in (801,1601):
            v=grid(N,p['eps'],((p['c'],.003),),1e-5);_,_,ha,hb=pieces(v,p);h=p['x']*ha+p['B']*hb*(1 if w=='data' else p['db']);s=thr(v,h,32)
            for x in ((1/s,) if w=='data' else ())+(.3,.99,.999):
                n,R,pk,J,L=run(v,x*s*h)
                if n<len(v): print(nm,w,N,x,'not regular');continue
                K,k,T=R;q=K>1e-6;g=(k-K-T)[q]/(K*(K+T))[q];c=(k-np.expm1(K)-T)[q]/(K*np.expm1(K))[q]
                print('%s %-9s %4d s/s* %.3f L0 %.3g sup mu %.3f max K %.3g | arrival: gap/(K(K+T)) %.4f strong %.4f | all labels: J %.4f (y=%.1e v=%.2g) Jstrong %.4f min gap/(sum) %.2e'%(nm,w,len(v),x,L[-1],pk,K.max(),g.min(),c.min(),J[0],J[1],J[2],J[3],J[6]),flush=True)
