"""For each (variable, delta, kap, core weight p): the bounds of the leading mode of each solution, their common envelope loosened by q (relative width), and min of the left eigenvector ell over the envelope cone (LP), normalized: ell(mode with JN(1)=1)=1.
Cone: m Jf<=f<=M Jf (x>=x0), al*(x/x0)^p e<=f<=be*(x/x0)^p' e (x<x0; p'=min(p,1)*0), e=Jf(x0). f=tau or N. If the image cone is strictly inside, min ell>0 is necessary.  usage: keys var q"""
from imgN import *
import pickle
def prep(keys):
    fn=D+'/cases.pkl'; S=pickle.load(open(fn,'rb')) if os.path.exists(fn) else {}
    for k in keys:
        if k in S: continue
        c=CN(k); S[k]={'H':c.H,'X':c.X,'xs':c.xs,'d':{}}
        for d in DE:
            i=c.ph(d); c.setN(i); P=c.po[:,c.ix]*c.X; Q=c.map(i); w,V=np.linalg.eig(Q); a=w.real.argmax(); r=V[:,a].real; l=np.linalg.inv(V)[a].real; q=np.sign(c.s.mean@r); r*=q; l*=q; F={'tau':c.T,'N':c.Nop}; ev=c.ev; Xe=[kap*c.rc[i] for kap in KA]; E0=c.s.o.ev(np.minimum(Xe,1.))
            S[k]['d'][d]={'rc':c.rc[i],'lP':l@P,'lr':l@r,**{v:dict(f=(F[v]@P)[c.ix],j=(c.J@F[v]@P)[c.ix],one=c.s.mean@F[v]@P,one_r=c.s.mean@F[v]@r,fr=ev@F[v]@r,jr=ev@c.J@F[v]@r,e=E0@c.J@F[v]@P,er=E0@c.J@F[v]@r) for v in F}}
        pickle.dump(S,open(fn,'wb')); print('stored',k,flush=True)
    return S
DE=(.5,.6,.7,.8,.9,1.,1.1,1.2); KA=(1.4,1.6,1.8,2.,2.25,2.5,2.75)
def bounds(s,d,kj,v,p):
    q=s['d'][d]; z=q[v]; x0=KA[kj]*q['rc']; xs=s['xs']; o=xs>=x0; g_=np.sign(z['one_r']); e=g_*z['er'][kj]; rat=z['fr'][o]/z['jr'][o]; core=g_*z['fr'][~o]/e/(xs[~o]/x0)**p
    return np.array([rat.min(),rat.max(),core.min(),core.max()]) if e>0 and (g_*z['jr'][o]).min()>0 and x0<.95 else None
def minell(s,d,kj,v,p,K):
    q=s['d'][d]; z=q[v]; x0=KA[kj]*q['rc']; X=s['X']; o=X>=x0; f,j,e=z['f'],z['j'],z['e'][kj]; w=((X[~o]/x0)**p)[:,None]; m,M,al,be=K
    A=np.vstack([(f[o]-m*j[o])/X[o][:,None],(M*j[o]-f[o])/X[o][:,None],be*w*e-f[~o],f[~o]-al*w*e]); A/=abs(A).max(1)[:,None]
    r=linprog(q['lP']/q['lr']*z['one_r'],A_ub=-A,b_ub=np.zeros(len(A)),A_eq=z['one'][None],b_eq=[1.],bounds=(-1e6,1e6),method='highs'); return r.fun if r.status==0 else np.nan
def loosen(B,q): B=np.array(B); lo,hi=B[:,[0,2]].min(0),B[:,[1,3]].max(0); return (lo[0]*(1-q),hi[0]*(1+q),lo[1]-q*max(abs(lo[1]),.2),hi[1]*(1+q))
if __name__=='__main__':
    keys=sys.argv[1].split(','); q=float(sys.argv[2]); S=prep(keys); res=[]
    for v in ('tau','N'):
        for p in (0,1,2):
            for d in DE:
                for kj in range(len(KA)):
                    B=[bounds(S[k],d,kj,v,p) for k in keys]
                    if any(b is None for b in B): continue
                    K=loosen(B,q); g=[minell(S[k],d,kj,v,p,K) for k in keys]; res.append((min(g),v,p,d,KA[kj],K,g))
    res.sort(key=lambda t:-t[0] if t[0]==t[0] else 9)
    print('solutions',keys,'loosened by',q,'| cases with min ell>0: %d of %d'%(sum(t[0]>0 for t in res),len(res)))
    for t in res[:6]: print('  min ell %.3f var %s p %d delta %.1f kap %.2f K (%.3f %.3f %.3f %.3f) per solution'%(t[0],*t[1:5],*t[5]),np.round(t[6],3))
