"""Size of the finite certificate: (a) scale-invariant first derivative Lambda=max|dh/dx| (x=r/r_C) and Taylor/derivative norms of the known solutions; (b) Newton radius of the collocation problem at solution 1; (c) count of boxes in the coefficients of the central field."""
from central import *
import dss, full
from bg import load
for nm in('s1','s2','s3','s4'):
    if nm=='s1': p,u=load('s1',48,64); h=u[:p.n].reshape(48,64); x=p.o.x; hx=h@p.o.D.T
    else: s,h,H=full.load(D+'/../ladder/'+{'s2':'s2r','s3':'s3a','s4':'s4a'}[nm]+'.npz'); x=s.x; hx=h@s.D.T
    print(nm,'Lambda = max|h_x| on x<=1: %.3g ; osc of phi_c %.3f'%(abs(hx[:,x<=1]).max(),2*abs(h[:,0]).max()))
p,u=load('s1',48,64); h=u[:p.n].reshape(48,64); g=h.copy(); r=[]
for m in range(1,17): g=g@p.o.D.T; r.append(abs(g).max())
c=h@p.o.Vi.T; e=abs(c).max(0); rho=np.exp(-np.polyfit(np.arange(5,40),np.log(e[5:40]),1)[0]); print('s1: Chebyshev decay factor per degree %.3f; max|d^m h/dx^m|, m=1..6:'%(1/rho),' '.join('%.2e'%a for a in r[:6]),' lower bound for m=16 from the coefficient of degree 16: %.1e'%(e[16]*2.**31*np.prod(np.arange(1.,17))))
# (b)
p,u=load('s1',40,48); F,J=p.F(u,True); A=np.linalg.inv(J); rng=np.random.default_rng(0); t=np.arange(p.nt)/p.nt; q=[]
for i in range(300):
    kx=rng.integers(0,8); kt=2*rng.integers(0,5)+1; d=np.outer(np.cos(np.pi*kt*t+rng.uniform(0,6.3)),np.cos(kx*np.arccos(np.clip(2*p.o.x-1,-1,1)))); d=np.r_[(d/abs(d).max()).ravel(),rng.uniform(-1,1)*u[p.n]*.3]; ep=1e-3
    D2=(p.F(u+ep*d)+p.F(u-ep*d)-2*F)/ep**2; q.append(abs(A@np.r_[D2,0]).max())
q=np.array(q); rad=1/(2*q.max()); print('||A||_inf %.3g ; max of |A D2F[d,d]| over 300 smooth unit directions %.3g, median %.3g ; Newton radius about 1/(2 max) = %.2e'%(abs(A).sum(1).max(),q.max(),np.median(q),rad))
# (c)
h0=h=u[:p.n].reshape(40,48)[:,0]; f=np.r_[h0,-h0]; C=2*abs(np.fft.fft(f))[1:40:2]/80; print('central field, amplitudes of harmonics 1,3,5,..:',' '.join('%.1e'%a for a in C[:12]))
for fac in(1,2,4):
    n=np.maximum(1,2*fac*C/rad); print('box count for |c_k| <= %d x (value at s1), box half-width = Newton radius: dimension %d (real), log10(number) = %.0f'%(fac,2*(n>1).sum(),2*np.log10(n).sum()))
    n=np.maximum(1,2*fac*C/.3); print('   same with boxes of half-width 0.3 (optimistic): dimension %d, log10 = %.0f'%(2*(n>1).sum(),2*np.log10(n).sum()))
