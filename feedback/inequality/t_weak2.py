"""Tuned weak backgrounds (amplitude chosen so that E(t_end)=1): sum rule 2int w0^2=1+O(eps^2), l(eta) and dA grow like e^{2A}(1+O(eps^2)).
Usage: t_weak2.py eps2 [phase of the modulation]"""
import sys
from t_weak import *
e2=float(sys.argv[1]); c=float(sys.argv[2]) if len(sys.argv)>2 else 0.; TT=1.6; e=np.sqrt(e2)
ka=1+.7*np.sin(4*ts+c); A0=ct(ka,ts,initial=0); f=np.sqrt(ka)*np.exp(-A0)
G=Grid(TT/e2+7/e2,.05); tau=G.xi*e2; F=lambda y:np.interp(tau,ts,y); h=G.cum(e*F(f)); al=1+1.5*e2
En=lambda h:(lambda w:2*G.cum(w*w)[-1])(G.D@h)
for tt in (.5,1.,TT,TT,TT):                               # Newton on the amplitude with growing horizon
    L=G.run(al*h+1j*EPS*h,tt/e2,store=10**9); E=En(L[-1][2]); s=(E.real-1)/(E.imag/EPS); al-=s
    if tt==TT and abs(s)<1e-9: break
h=al*h; w0=(G.D@h).real; out=[]
for n,g in (('bump at tau=.3',np.exp(-((ts-.3)/.12)**2)),('cos(3tau)e^-tau',np.cos(3*ts)*np.exp(-ts))):
    eta=G.cum(e*F(g)); L=G.run(h+1j*EPS*eta,TT/e2,store=max(1,int(.1/e2/.03))); A=np.array([l[1].real for l in L]); t=np.array([l[0] for l in L])*e2
    l=[(2*G.cum((G.D@q[2]).real*(G.D@q[2]).imag)[-1])/EPS for q in L]; R=np.log(np.array(l)/l[0])
    a=np.array([G.rhs(q[2])[1].real for q in L]); ww=G.D@L[-1][2]
    out.append('  %-16s A=%.3f  ln(l/l0)/(2A) = %.4f, (ratio-1)/eps^2 = %.2f | growth ln(l) pointwise vs 2A: max diff %.3f'%(n,A[-1],R[-1]/2/A[-1],(R[-1]/2/A[-1]-1)/e2,abs(R-2*A).max()))
print('eps^2=%.4f amplitude %.5f E(0)-1=%.4f, /eps^2 %.2f, E(end)-1=%.1e | a/eps^2 %.2f..%.2f'%(e2,al,En(h)-1,(En(h)-1)/e2,En(L[-1][2].real)-1,a.min()/e2,a.max()/e2)); print('\n'.join(out),flush=True)
