"""Uniform forms. Airy variable eta=kappa(omega(X)-delta); phi(T,eta)=sum_n exp(-(a_n-a_1)T) Ai(eta-a_n)Ai'(-a_1)/Ai'(-a_n): solution of phi_T=phi''-(eta)phi with a point source at the wall, phi->leading mode for T->inf.
R0=S_R phi(T_R,eta)/Ai(eta-a_1), L0=S_L phi(T_L,eta)/Ai(eta-a_1); T_R, T_L = int kappa^2 lambda''/2 ds from the exit of the passage, to the entry of the next one (offsets OR, OL in intrinsic time)."""
from slow import *; from pa_local import Loc,airy,lame; from scipy.special import ai_zeros,airy as Airy
AN=-ai_zeros(80)[0]; APN=Airy(-AN)[1]
OR=float(os.environ.get('OR',.5)); OL=float(os.environ.get('OL',1.)); MEM=int(os.environ.get('MEM',1))
def phi_ratio(T,eta):
    e=np.clip(eta,0.,None); n=80; M=Airy(e[:,None]-AN[None])[0]; l=Airy(e-AN[0])[0]
    num=(np.exp(-(AN-AN[0])*T)*APN[0]/APN)[None]*M; c=num.sum(1)
    r=np.maximum(np.where(e>1e-9,c/np.where(l==0,1,l),1.),0); o=np.argsort(e); q=r[o]; i=int(np.argmax(np.where(e[o]<6,q,-1))); q[i:]=np.minimum.accumulate(q[i:]); r[o]=q; return r,l      # the series cancels for large eta and small T; the exact ratio decreases there
class Forms:
    def __init__(f,hp,Lc,n=8):
        s=f.s=Slow(hp); f.hp=hp; c=np.maximum(-s.gp,.15/s.H); f.gp=-c; l2=6*(s.g/3)**1.5; kp=airy(s.g,f.gp)[1]; f.kp=kp; d=kp**2*l2/2; f.T=np.r_[0,np.cumsum((d[1:]+d[:-1])/2*np.diff(s.S))]; f.TR=f.T+OR*d[0]; f.TL=f.T[-1]-f.T+OL*d[-1]
        gap=(AN[1]-AN[0])*d; n=len(s.S); ds=np.gradient(s.S); I=f.T*(AN[1]-AN[0])                  # relaxation: d/ds c=-gap c+forcing, gap=(a_2-a_1) kappa^2 lambda''/2
        W=np.exp(-abs(I[:,None]-I[None]))*(gap*ds)[None]; lo=np.tril(W); up=np.triu(W); f.gR=lo@f.gp/lo.sum(1); f.gL=up@f.gp/up.sum(1); f.gap=gap
        if MEM==0: f.gR=f.gL=f.gp
        f.Lc=Lc; f.cache={}
    def at(f,k,X0=None):
        """(Lam, R1,L1 local forms; R2,L2 uniform forms) on the nodes of the solution; L as density in x; k = node index of the half period"""
        if X0 is None and k in f.cache: return f.cache[k]
        s=f.s; i=int(np.clip(k-s.k0,0,len(s.S)-1)); g=s.g[i]; Lc=f.Lc; b=f.hp.b; X=b.x/f.hp.F[k]['rc'] if X0 is None else X0; j=slice(0,len(Lc.X)-12); ip=lambda q:np.interp(np.log1p(X),np.log1p(Lc.X[j]),q[j]); q=[]
        for gp,T,kind in ((f.gR[i],f.TR[i],0),(f.gL[i],f.TL[i],1)):
            w,R,L=Lc.modes(g,gp); dl=ip(dens(Lc.b,dict(rc=Lc.rho),L)) if kind else ip(R); a,kp=airy(g,gp); delta=(a-w[0].real)/(gp*(-.5*np.sqrt(3)*g**-1.5)); raw=L if kind else R; q.append((dl,w[0].real,delta,kp,phi_ratio(T,kp*(.5*np.log1p(X*X)-delta))[0],raw))
        r,l=q[0][0],q[1][0]; l=np.where(X<.1,np.interp(.1,X,l)*X/.1,l); delta,kp=q[1][2:4]
        o=dict(Rraw=q[0][5],Lraw=q[1][5],g=g,Lam=q[1][1],LamR=q[0][1],delta=delta,kp=kp,R1=r,L1=l,R2=r*q[0][4],L2=l*q[1][4],i=i); f.cache.update({k:o} if X0 is None else {}); return o

if __name__=='__main__':
    # tables of the formulas on a grid in X at the 49 nodes tau=.75-H+kH/48 (for fdchain.py), in $CACHE
    Lc=Loc()
    for nm in sys.argv[1:]:
        h=Hp(nm,K); F=Forms(h,Lc); s=F.s; X=np.expm1(np.linspace(0,np.log1p(1.02/min(f['rc'] for f in h.F)),4000)); ks=[k for k in range(0,K+1,2) if s.k0+int(np.searchsorted(s.S,.8))<=k<=s.k1]; o=[F.at(k,X) for k in ks]
        np.savez(CA+'/form_%s.npz'%nm,X=X,k=np.array(ks)//2,L2=np.array([q['L2'] for q in o]),L1=np.array([q['L1'] for q in o]),R1=np.array([q['R1'] for q in o])); print(nm,ks)
