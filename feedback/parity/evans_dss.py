"""Real-axis sign of E(z)=det M(z) (second/modes.py) for the echoing solutions, and the identity
E'(0) = H^2 det[[M(0),R_H],[l,0]]/(l.k),  k = d/dtau of the background (kernel of M(0)), R_H = derivative of the matching residual in the half period."""
import sys,time; sys.dont_write_bytecode=True; sys.path.insert(0,'../'+sys.argv[1])
import os; os.chdir('../'+sys.argv[1])
M3=sys.argv[1]=='third'
if M3: from modesm import *
else: from modes import *
sd=lambda M:np.linalg.slogdet(M)
f,K=sys.argv[2],int(sys.argv[3]); zs=[float(x) for x in sys.argv[4].split(',')]
if M3: s,u,t=mk_(f,K)
else: s,u=load(f)
if M3: pass
elif K!=s.K: s,u=mk_(f,K); t=Two(K,ln=s.ln,xm=s.xm); u,_,ok=t.newton(u,verb=False)
else: s=mk_(f,K)[0]
H=u[-1]; E=lambda z:square(s,mat(s,u,z)).real
print(f,'K',K,'P %.8f'%(2*H),flush=True)
k=np.r_[s.PO@s.D@s.Od@u[s.iA],s.PE@s.DE@s.Ev@u[s.iN],s.PO@s.D@s.Od@u[s.iB]]
M0=E(0.); print(' kernel test |M(0)k|/(|M(0)||k|) = %.1e'%(np.linalg.norm(M0@k)/np.linalg.norm(M0,2)/np.linalg.norm(k)),flush=True)
t=t if M3 else Two(K,ln=s.ln,xm=s.xm); J=t.jac(u)[1]*np.sqrt(s.nt); RH=square(s,J[:,-1].reshape(4,s.nt,1))[:,0]
l=k/np.linalg.norm(k); Jb=np.block([[M0,RH[:,None]],[l[None],np.zeros((1,1))]]); sb,lb=sd(Jb); pred=(sb,lb+2*np.log(H)-np.log(l@k))
d=2e-4; p,q=sd(E(d)),sd(E(-d)); c=pred[1]; num=(p[0]*np.exp(p[1]-c)-q[0]*np.exp(q[1]-c))/2/d
print(" E'(0): numerical/predicted = %.8f"%(num/sb),'sign E\'(0)',sb,flush=True)
A=float(np.mean(t.info(u)['a'])); print(' <a> %.6f, simple pole of E at 1+<a>'%A); sg=[(z,sd(E(z))[0]*np.sign(z-1-A)) for z in zs]; print(' signs of E(z)(z-1-<a>):',' '.join('%.2f:%+d'%x for x in sg),flush=True)
n=sum(x[1]!=y[1] for x,y in zip(sg,sg[1:])); print(' sign changes on this list',n,' (-1)^changes*sign(E at the right end) = sign E(0+):',(-1)**n*sg[-1][1]==-sb,flush=True)
