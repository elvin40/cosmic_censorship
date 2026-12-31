from qform import *
for p in (.85,.9,.95,.98):
    for n,M in ((40,4),(40,8),(80,4),(80,8)):
        t=np.linspace(0,1,n+1);xs=1-np.exp(-t*8)*(1-t);xs[-1]=1.;xs=np.unique(np.r_[xs,p]);A,_=form(p,0,M,xs);e,U=sl.eigh(A[1:,1:],norm(xs)[1:,1:]);print(p,n,M,e[:2])
