"""Check of the transport of a jump (Theorem A): g_w has delta theta = (1+tanh((x-y0)/w))/2. Difference of the images for w and 2w near the ray, S(sg S_H g_w)-S(sg S_H g_2w), minimum, against the formula -2|theta(x1)| x1 A^2 e^{-H}/(2w)(1-1/2), A = exp int aB/x dt.
Then w_c: the width at which the narrow part of an allowed jump (delta theta jump = .3 m_C) exceeds S of the image of psi0 (from atoms.log)."""
from atoms import *
for nm in sys.argv[1].split(','):
    c=get(nm,ne=80) if nm!='s4B' else get(nm,ne=70); s=c.s; i=c.ph(.65); xs=xstar(c,i); y0=xs+.6*(1-xs); X,A=ray(c,i,y0); x1=X[-1]; e0=np.sign(s.th[i][-1]); po=np.linalg.pinv(np.vstack([s.Th,s.mean[None]]))[:,:s.nx]; ws=(.02,.01,.005); G=np.c_[tuple(po@(.5*(1+np.tanh((s.x-y0)/w))-.5*(1+np.tanh(-y0/w))) for w in ws)]; T=s.Th@G; print(nm,'nx',s.nx,'jump representation error',abs(T-np.c_[tuple(.5*(1+np.tanh((s.x-y0)/w)) for w in ws)]).max())
    U=G
    for j in range(i,i+c.n): U=c.step(j%c.n)@U
    U=c.sg0*U if c.sg0<0 else U; xx=np.linspace(max(.02,x1-.15),min(1,x1+.15),3001); ev=s.o.ev(xx); th=ev@s.th[i]; p=ev@(s.o.D@U); S=2*e0*(th*xx)[:,None]*p
    t1=(s.o.ev(np.array([x1]))@s.th[i])[0]
    for k in (0,1): d=S[:,k+1]-S[:,k]; f=c.sg0*2*abs(t1)*x1*np.exp(2*A-c.H)*.5*(1/ws[k+1]-1/ws[k]); a=abs(d).argmax(); print('   w %.3f minus w %.3f: extremum %.4e at x %.3f, formula %.4e at %.3f'%(ws[k+1],ws[k],d[a],xx[a],f,x1),flush=True)
