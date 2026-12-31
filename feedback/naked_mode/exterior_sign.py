"""Sign of theta = r phi_r (outgoing) where the smooth exterior becomes trapped, relative to its mean on the past cone.
Uses rising/ext.py unchanged. Run from rising/ after sourcing env.sh."""
import sys,json; sys.path.insert(0,'.'); sys.path.insert(1,'../refcode')
from ext import *
def css(k,P=1.0986): u=np.zeros(18);u[-2]=k;u[-1]=np.log(P);return u
cases=[('K=1/3',css(3**-.5)),('K_1',css(0.5761319757**.5))]
for f in sys.argv[1:]:
    o=[z for z in json.load(open(f)) if 'u' in z][-1]; cases.append((f,np.array(o['u'])))
for name,u in cases:
    K=(len(u)-2)//2
    for nt,e0,n1 in ((4*K+(16 if K<16 else 0),.01,12),(4*K+(16 if K<16 else 0),.005,14)):
        nt+=nt%2
        try:
            s=G(K,nt,False); w,L=ext(s,u,e0,rtol=1e-9,n1=n1); y=L[-1][1]; th=y[0]-y[1]; mu=1-y[3]/y[2]; i=mu.argmax(); h,ph,g,b,q,P=cone_series(s,u); t0=h[0]-ph[0]
            print(name,'nt',nt,'eta0',e0,w,'| theta on C: mean %.3f range [%.3f,%.3f] | at the largest mu: mu %.4f theta %.3f r/r_C %.4f | theta there over all phases [%.3f,%.3f]'%(t0.mean(),t0.min(),t0.max(),mu[i],th[i],np.exp(y[4][i]),th.min(),th.max()),flush=True)
        except Exception as e: print(name,nt,e0,'error',e,flush=True)
