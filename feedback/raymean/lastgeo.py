"""Item 3: the datum of adv3 with unstable values at the last ray. Grid geometric toward the last ray: 1-v = exp(-tau), so every cone sees the same relative resolution, down to 1-v=del. Threshold found on each grid."""
import adv,json,sys;from core import *
def geo(n,dl):
    """n rays per e-fold of 1-v, cut at dl; first part uniform with the same step"""
    m=int(round(n*np.log(1/dl)));v=1-np.exp(-np.linspace(0,np.log(1/dl),m+1));return np.r_[v,1.]
D=[json.loads(l) for l in open('adv3.jsonl')];d=[d for d in D if d['b']=='log1' and d['x']==.999][0];c=np.array(d['c'])
def dat(v,b='log1',c=c): g=adv.basis(b,v)@c;return g-g[0]
if __name__=='__main__':
    for n,dl in ((40,1e-3),(80,1e-3),(40,1e-5),(80,1e-5),(120,1e-5),(80,1e-7)):
        v=geo(n,dl);g=dat(v);s=thr(v,g,42)
        for e in (1e-2,1e-3,1e-4,1e-5):
            N,R,pk=run(v,(1-e)*s*g,.9999)
            if N<len(v): print(n,dl,e,'not regular');continue
            K,k,T=R[:,-1];print('n/efold %d cut %.0e rays %d 1-s/s* %.0e s* %.7f | K %.4f kap/2 %.5g e^K-1 %.5g T %.4g kap(1-s/s*) %.3f | kap/2-K-T %.4g kap/2-(e^K-1)-T %.4g max2m/r %.3f'%(n,dl,len(v),e,s,K,k/2,np.expm1(K),T,k*e,k/2-K-T,k/2-np.expm1(K)-T,pk),flush=True)
