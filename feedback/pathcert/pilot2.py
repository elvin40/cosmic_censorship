"""floating point pilot of the tail lemma: smallest l0 with a periodic barrier q; margins"""
from solve import *
M0=2.1826
def tail(s,p,extra=1.02,n=4000):
    f={k:p[k][0,-1] for k in ('R','Q','nu','K','ph')}; Nu=len(f['R']); u=np.arange(n)/n*P; ip=lambda y:np.interp(u,np.arange(Nu+1)*P/Nu,np.r_[y,y[0]]) if Nu>2000 else np.fft.irfft(np.fft.rfft(y),n)*n/Nu
    R,Q,nu,K,ph=[ip(f[k]) for k in ('R','Q','nu','K','ph')]; a0=R*K/nu; be=nu/R; S=Q/R*extra; h=P/n
    def A(q): Th=s*M0+abs(ph)+q*s*M0; return (1+a0)*np.exp(Th**2*q)-1
    q=np.full(n,S.mean()/(1-(a0*be).mean()))
    # stable direction is decreasing U: iterate q(U)=e^{-I}..., fixed point for the periodic solution with frozen A
    for it in range(200):
        a=A(q); c=be*(1-np.exp((a-1)*q))/q; I=np.r_[0,np.cumsum((c+np.roll(c,-1))/2*h)]; E=np.exp(-I)
        if I[-1]<=0: return None
        g=S*E[:-1]; J=np.r_[0,np.cumsum((g+np.r_[g[1:],S[0]*E[-1]])/2*h)]; q0=J[-1]/(1-E[-1]); qn=((q0-J)/E)[:-1]
        if not np.isfinite(qn).all() or qn.max()>1: return None
        if abs(qn-q).max()<1e-12: break
        q=qn
    a=A(q); return dict(q=(q.min(),q.max()),meanA=(a*be*np.exp(a*q)).mean(),mean_a0=(a0*be).mean(),Amax=a.max(),a0max=a0.max(),Rup=(R*np.exp(q)).max(),rate=I[-1]/P)
if __name__=='__main__':
    for s in (.45,.5,.6,.7,.8,.9,1.,1.05,1.1):
        o=solve(s,np.arange(0,12.01,.25),12,96); print('s',s)
        for l0 in (3,4,5,6,7,8,9,10,12):
            t=tail(s,o[round(l0/.25)-1]); print('   l0 %d'%l0, None if t is None else ' '.join(k+' '+str(np.round(v,4)) for k,v in t.items()))
