"""Lower bound of the L^p distance of psi=h(0) to the closure of the extinct perturbations, |l(h)|/|l|_{p'} (l = left eigenvector of the top rate), and central bump at 8 phases.
usage dist.py NAME m [ne k]. Control K13: top rate = shift, its density leaves L^{p'} for p<=2, so the bound must tend to 0 with the grid."""
from ids import *
nm,m=sys.argv[1],int(sys.argv[2]); b=load(nm,m,tuple(map(int,sys.argv[3:]))); H,E,hs,sg,nx,x,s,q,a=(b[k] for k in('H','E','hs','sg','nx','x','s','q','a')); dt=H/m; mean=s.eC@s.A; kap=b['kap']
P=np.eye(nx)
for e in E: P=e@P
w,V=np.linalg.eig((sg*P).T); k=np.argmax(abs(w)); l=V[:,k].real; h=hs[0]-hs[0,0]; print('==',nm,'nx',nx,'top rate %.4f'%(np.log(abs(w[k]))/H),'l(1)/|l| %.0e'%(abs(l.sum())/abs(l).sum()))
if (mean>0).all():
    for p in(2.,1.5,1.25):
        pp=p/(p-1); d=l/mean; c=np.linspace(h.min(),h.max(),2001); nh=min((mean@abs(h-u)**p)**(1/p) for u in c); print('  p=%.2f essential rate kappa+(1-kappa)/p = %.4f ; relative distance >= %.4f'%(p,kap+(1-kap)/p,abs(l@h)/(mean@abs(d)**pp)**(1/pp)/nh))
psi=np.exp(-(x/.15)**2); print('  central bump: phase: q(0); U/U(0) at t=.1,.25,.5,1')
for j0 in range(0,m,m//8):
    d=psi-psi[0]; A=0.; v=[]
    for i in range(int(1.01/dt)+1):
        j=(j0+i)%m; g=sg**((j0+i)//m); v.append((i*dt,q[j]@d*g*np.exp(-A))); d=E[j]@d; A+=dt*(1+(a[j]+a[j+1])/2)
    v=np.array(v); print('   %.3f: %+.4f ; '%(j0/m,v[0,1])+' '.join('%.3f'%(np.interp(u,v[:,0],v[:,1])/v[0,1]) for u in(.1,.25,.5,1.)))
