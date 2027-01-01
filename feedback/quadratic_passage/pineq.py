"""The passage inequality P^T Q_x P - mu Q_e >= m with axis h_x at both ends: weight (2,-2,1)(1-x) at the exit, the capped weight of two.py at the entry; gamma_e, gamma_x given. Smallest eigenvalue in units of mu*gamma_e, maximized over mu; also threshold sin^2(h_x,P^T h_x) and ceiling cos^2(h_x, image of h_x under the rest). Times -1, 0.75 exact.
usage: pineq.py m names"""
import sys; argv=sys.argv; sys.argv=['two.py','-1','.75','-2:-90','50']; from two import *; m=int(argv[1])
qe=(2.,-2.,1.,10.)
for nm in argv[2:]:
    R=Run(nm,48); b=R.b; tf=R.tf; P=step(b,tf-1,tf+.75); L=step(b,tf+.75-b.H,tf-1); fe,fx=b.f((tf-1)/b.H),b.f((tf+.75)/b.H); Fe,Fx=Fr(R,0,qe,f=fe),Fr(R,0,(2.,-2.,1.),f=fx); q,T=data(R,Fe,m); S1=Fx.pr(Fx.r[:,None]*(P@T)); a=S1.T@Fx.u; c=q.T@Fe.u; Sg=S1.T@S1; l=a/np.linalg.norm(a); v=Fe.pr(Fe.r*(L@(fx['hx']))); v/=np.linalg.norm(v); o=[]
    for ge,gx in ((.1,.4),(.15,.4),(.2,.4)):
        g=lambda lm:np.linalg.eigvalsh((np.outer(a,a)-gx*Sg)/np.exp(lm)-np.outer(c,c)+ge*np.eye(len(c)))[0]/ge; lm=np.linspace(np.log(Sg.trace())-12,np.log(Sg.trace())+2,120); w=np.array([g(x) for x in lm]); ok=lm[w>0]; o.append('gamma_e %.2f: %.3f, log-width of mu %.2f'%(ge,w.max(),ok.max()-ok.min() if len(ok) else 0))
    print(nm,'H %.2f threshold %.3f ceiling %.3f | smallest eigenvalue/(mu gamma_e), gamma_x 0.4:'%(R.H,1-(l@c)**2/(c@c),(v@Fe.u)**2),'; '.join(o),flush=True)
