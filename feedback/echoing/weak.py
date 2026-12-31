"""Weak echoing interiors. (1) 2Q[h,h]=1+O(eps^2) at every phase; (2) <h,S>_Q/Q[h,h]=2a(1+O(eps^2)); (3) growth of a smooth perturbation supported in x<0.9 against exp(2A)."""
import sys; from per import *; sys.path.insert(0,'../inequality'); from sim import Grid,EPS
def back(co,P,n,alt=True,e=1.,La=9.):
    c0=center(P,n,co,alt)*e; S=march(c0,P,L=8.); 
    if S is None: return None
    a=cone(S)['a'].mean(); return march(c0,P,L=min(La/a+10,400.)),a
if __name__=='__main__':
    for nm,co,P in (('one harmonic, P0',[(1,0)],P0),('harmonics 1,3, P0/2',[(.6,.2),(0,.3)],P0/2),('harmonics 1,3,5, 2P0',[(1,0),(.4,-.5),(.2,.1)],2*P0)):
        for e in (.4,.28,.2,.14):
            n=160 if e<.2 else 240; r=back(co,P,n,e=e)
            if r is None: print(nm,e,'no interior'); continue
            S,a=r; sl=[slice_(S,i,1e-250) for i in range(0,n,n//8)]; F=[fields(s) for s in sl]; Q=np.array([qform(s,s['h'],s['h']) for s in sl]); q1=np.array([qform(s,s['h'],f['S']) for s,f in zip(sl,F)]); aa=np.array([f['a'] for f in F])
            s=sl[0]; tm=min(3.2/a,220.); G=Grid(tm+20,.04 if tm<120 else .08); h=np.interp(G.xi,s['xi'],s['h']); from scipy.interpolate import CubicSpline; h=CubicSpline(s['xi'],s['h'])(np.minimum(G.xi,s['xi'][-1])); eta=G.cum(np.where((G.xi>.2)&(G.xi<2.2),np.exp(-1/np.maximum(1e-9,(G.xi-.2)*(2.2-G.xi))),0))
            H=P/2; dt=H/int(np.ceil(H/(.6*G.d))); k=int(round(H/dt)); nt=int(tm/H); L=G.run(h+1j*EPS*eta,nt*H,dt=dt,store=k); A=np.array([l[1].real for l in L]); W=np.array([abs((G.D@l[2]).imag[:200]).max()/EPS for l in L]); b=nt//2
            # response functional: Adot(t) itself (imag part of A) grows like e^{2A}
            Ad=np.array([l[1].imag/EPS for l in L]); fit=lambda y:np.polyfit(A[b:],np.log(abs(y[b:])),1)[0]
            print('%-22s eps %.2f <a> %.5f | (2Q-1)/<a>: %.2f..%.2f | a1/(2a): %.3f..%.3f, mean a1/2<a> %.4f | exponent of A: dA %.3f, sup w %.3f (A up to %.2f)'%(nm,e,a,min(2*Q-1)/a,max(2*Q-1)/a,min(q1/Q/2/aa),max(q1/Q/2/aa),(q1/Q).mean()/2/aa.mean(),fit(Ad),fit(W),A[-1]),flush=True)
