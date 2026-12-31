"""(1) check of dF/dt = 2F-2(y'-y)^2+(d_tF); (2) signature of the second variation of the mass at C: M2=2 int B tau^2 dx - Var_G(Gamma) (positive directions = strain energy), eigenvalues relative to 2 int B tau^2; (3) values on the exact solutions h_t, V."""
from gen import *
for nm in ('1f','2','3','5','32','k13'):
    b=Bg(nm); o=b.o; r=[]; N=[]; lo=[]
    for s in (.13,.37,.71):
        f=b.f(s); L=o.rhs(f['h'][None],True)[1][0]; e=2e-4; dt=e*b.H
        for psi in (np.cos(2*b.x),b.x**2,np.sin(5*b.x)):
            L1=L@psi; Lp=(o.rhs(b.f(s+1e-3)['h'][None],True)[1][0]-o.rhs(b.f(s-1e-3)['h'][None],True)[1][0])/(2e-3*b.H); L2=Lp@psi+L@L1
            F=lambda t,u:Fm(b,t,u[:,None])[0,0]; pp,pm=psi+dt*L1+dt*dt/2*L2,psi-dt*L1+dt*dt/2*L2; lhs=(F(s+e,pp)-F(s-e,pm))/(2*dt); y=o.A[-1]@psi; y1=o.A[-1]@L1; dF=(F(s+e,psi)-F(s-e,psi))/(2*dt); rhs=2*F(s,psi)-2*(y1-y)**2+dF; r.append(abs(lhs-rhs)/(abs(rhs)+abs(dF)))
    Y=sp(b,30); T=Y[:,1:]-Y[:,1:].mean(0)
    for k in range(24):
        f=b.f(k/24); g=b.Q; tau=T-o.A@T; Ga=o.I@((2*f['th']*b.xi)[:,None]*tau); Gd=f['B']*(1+f['a']); c=(g*Gd)@Ga; P=2*tau.T@((g*f['B'])[:,None]*tau); Va=Ga.T@((g*Gd)[:,None]*Ga)-np.outer(c,c)/(g@Gd); w,U=np.linalg.eigh(P); z=w>1e-8*w[-1]; R=U[:,z]/np.sqrt(w[z]); ev=np.linalg.eigvalsh(R.T@(P-Va)@R); N.append(int((ev<0).sum())); lo.append(ev[0])
    print(nm,'law: max relative defect %.1e'%max(r),'| second variation of -log(1-2m/r) at C: negative directions',N,'smallest relative eigenvalue %.3f..%.3f'%(min(lo),max(lo)),flush=True)
