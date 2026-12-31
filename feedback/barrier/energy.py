"""Energy E=1/2 int gamma Theta^2 dx, Theta=(1/x)int y d(delta h).
(1) identity for the test field: dE/dt = 1/2 int (1+m+d_t log gamma) gamma Theta^2 dx - gamma(1)^2-normalized boundary term 1/2 Y1^2, Y1=int gamma Theta dx/x.
(2) CE = mean of sup_x (1+m+d_t log gamma)/2. (3) full flow: mean of the largest and of the two largest eigenvalues of the symmetric part in this energy (Ritz values, polynomials of degree 1..n)."""
from cases import *; from scipy.linalg import eigh; from multiprocessing import Pool
def lgt(b,t,h=1e-3): return (np.log(b.co(t+h)['gam'])-np.log(b.co(t-h)['gam']))/2/h
def job(q):
    nm,d,X,ns=q
    b=make(nm,X,d)
    if not b.ok: return nm+' none'
    x,e,xi=b.x,b.e,b.G.xi; I=b.C[-1]; T=x[:,None]*b.E1; CE,R1,R2,err=[],[],[],0; nt=16; a=b.amean()
    from numpy.polynomial import legendre as Lg
    for k in range(nt):
        t=b.t0+(k+.5)*b.H/nt; A,B,M,c=b.L(t,parts=True); g=c['gam']; r=1+c['m']+lgt(b,t); CE.append(r.max()/2); w=I*g*e
        if k%4==0:
            W=np.exp(-(xi-1.)**2)-.7*np.exp(-2*(xi-2.2)**2); Th=T@W; dT=T@((A+B)@W); lhs=(w*Th*dT).sum()+.5*(w*lgt(b,t)*Th**2).sum(); Y=(I*g*(b.E1@W)*e).sum(); rhs=.5*(w*r*Th**2).sum()-.5*Y**2; err=max(err,abs(lhs-rhs)/abs(rhs))
        v1,v2=[],[]
        for n in ns:
            V=np.array([2*(1-x)*Lg.legval(2*x-1,Lg.legder(np.eye(j+1)[j])) for j in range(1,n+1)]).T; TV=T@V; LV=T@((A+B+M)@V); G=TV.T@(w[:,None]*TV); S=TV.T@(w[:,None]*LV); S=(S+S.T)/2+.5*TV.T@((w*lgt(b,t))[:,None]*TV); l=eigh(S,G,eigvals_only=True); v1.append(l[-1]); v2.append(l[-1]+l[-2])
        R1.append(v1); R2.append(v2)
    top=rates(b.map(.8*min(a/(1-a),1),(1.,))[0],b.H,1)[0][0].real
    return '%-14s d=%.3f <a>=%.4f top rate %.3f 1-<a> %.3f | identity error %.0e | CE=%.3f | full flow: largest eig mean %s, half the sum of two largest %s (degrees %s)'%(nm,d,a,top,1-a,err,np.mean(CE),np.round(np.mean(R1,0),3),np.round(np.mean(R2,0)/2,3),ns)
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap(job,[(n,d,12.,(6,10,14)) for n in ['path %g'%s for s in (.3,.5,.7,.8,.9,1.)]+ROUGH+CSS for d in (.04,.025)],1): print(r,flush=True)
