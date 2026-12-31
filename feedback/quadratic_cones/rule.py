"""One rule for all solutions: weight w=x^-2 (X^2/(1+X^2))^2 (1-x), axis h_x, one c2, one time tau after the minimum of rho_c. Prints W(tau,c2); W uses mu above the bound exp(2 int sup_x j) for rough data. usage: rule.py name m"""
from fixed import *
nm,m=sys.argv[1],int(sys.argv[2]); q=(2,-2,1,1,0.); b=Bg(nm); Bs=splines(b,m); n=b.n; i0=int(np.argmin(b.rc[:n])); TA=(-.5,0.,.25,.5,.75,1.,1.5); CS=(.1,.15,.2,.25,.3,.4,.5)
ii=[int(round((i0+t/b.H*n)))%n for t in TA]; g3=np.sqrt(3)/6; od=sorted(set(ii)); st=lambda i:(lambda A1,A2:expm(b.dt/2*(A1+A2)+np.sqrt(3)/12*b.dt**2*(A2@A1-A1@A2)))(*(b.Lp(b.f(((i%n)+.5+c)/n)) for c in (-g3,g3)))
SG=[]
for a,c in zip(od,od[1:]+[od[0]+n]):
    P=np.eye(b.N)
    for i in range(a,c): P=st(i)@P
    SG.append(P)
J=[]
for i in range(0,n,2):
    f=b.f(i/n); w,wt,wx=weight(b,f,q); z=w>0; B,a,Wd=(f[k][1:] for k in ('B','a','W')); J.append((1.5*a*Wd-.5+.5*(wt-(B-b.x[1:])*wx))[z].max())
rough=np.mean(J)*b.H; lm=np.linspace(2*rough,2*3.4*b.H+.5,220)
for t,i in zip(TA,ii):
    k0=od.index(i); S=np.eye(b.N)
    for r in range(len(od)): S=SG[(k0+r)%len(od)]@S
    f=b.f(i/n); r,Q0,S1,Sg,ax=setup(b,S,Bs,f,q); u=ax(f['hx']); W=[width(None,Sg,S1.T@u,Q0.T@u,[c],lm) for c in CS]; print(nm,'H %.2f tau %+.2f'%(b.H,t),'W for c2 in',CS,':',' '.join('%5.2f'%x[0] if x[0]>=0 else '  -  ' for x in W),'| rate>= ',' '.join('%.2f'%(x[1]/b.H) for x in W),flush=True)
