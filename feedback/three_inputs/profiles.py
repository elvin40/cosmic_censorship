"""profiles on log x of theta, right eigenvector tau_R, density of the left eigenvector on tau (per dx/x). usage: NAME M NE K EPS"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../amplitude_branch'); from common import *
nm=sys.argv[1]; m,ne,k=map(int,sys.argv[2:5]); s=BG(nm,m,ne,k,float(sys.argv[5])); n=s.m; x=s.x; nx=s.nx; T=s.Th
E,M=s.maps(1.); w,V=np.linalg.eig(M); o=np.argsort(-abs(w)); V=V[:,o]; U=np.linalg.inv(V); R=[V[:,0].real]; L=[None]*(n+1); L[n]=U[0].real
for e in E: R.append(e@R[-1])
for i in range(n-1,-1,-1): L[i]=L[i+1]@E[i]
sc=np.geomspace(.02,.97,26); wd=.08; po=lambda t:np.linalg.lstsq(np.vstack([T,s.mean[None]]),np.r_[t,0],rcond=None)[0]
B=np.array([po(np.exp(-(np.log(np.maximum(x,1e-9)/c)/wd)**2)) for c in sc]).T; ev=s.o.ev(sc); print('x      ',' '.join('%5.2f'%q for q in sc))
for i in np.linspace(0,n,17).astype(int)[:-1]:
    l=L[i]@B; r=ev@T@R[i]; st=np.sign(l[abs(l).argmax()]); l*=st; r*=np.sign(r[abs(r).argmax()]); print('phase %.3f a_C %.2f'%(i/n,s.a[i]))
    for nme,q in (('theta',ev@s.th[i]),('a',ev@s.G[i]/(ev@s.B[i])-1),('B-x',ev@s.B[i]-sc),('right',r/abs(r).max()),('left',l/abs(l).max())): print('  %-5s'%nme,' '.join('%5.2f'%z if nme!='left' else '%5.0e'%z if 0<abs(z)<.005 else '%5.2f'%z for z in q))
