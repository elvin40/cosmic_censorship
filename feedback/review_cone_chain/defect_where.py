"""Where is the return defect of psi* in the core, and does it converge? Columns: x/x_i and defect/(beta w0) there."""
from flow import *
for a in sys.argv[1:]:
    nm,n,N=a.split(':'); b=Bg(nm,int(n)); c=Cone(b,int(N),False); X1,P1=evolve(b,c.X,c.ps[:,None]); F=fields(b.at(2*b.n),X1,P1); t,m=F[4][:,0],F[5][:,0]; xe=c.xi[-1]; E=np.interp(xe,X1,m); q=X1<xe; d=(t[q]/E-b.sg0*c.rin(X1[q]))/(BETA*W0); X=X1[q]; k=[np.searchsorted(X,f*xe) for f in (0,.003,.01,.03,.1,.2,.3,.5,.7,.9)]; print(a,'xi %.4f %.4f'%(c.xi[0],xe),'smallest nodes',np.round(X[1:4],5),'| max %.4f at x/xi %.3f |'%(abs(d).max(),X[abs(d).argmax()]/xe),' '.join('%.3f:%.4f'%(X[i]/xe,d[i]) for i in k),flush=True)
