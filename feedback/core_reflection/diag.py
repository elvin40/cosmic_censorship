"""Element of the cone with the smallest q after H (narrow generators), profile N/m; and the range of q after H for step elements m=1/x (y<x<z), N=M m (x>z)."""
import halfmap as h; from halfmap import *
h.WD,h.NG=.05,130; key,d,M,kx=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); c=CN(key); s=c.s; i=c.ph(d); lam=step(-1.,1.5,12.); S,N,m=ops(c,i,lam); ix=c.ix; x=s.x[ix]; u=x>=kx*c.rc[i]; Q=c.map(i)
F=np.vstack([S[ix]/x[:,None],(M*m-N)[ix][u]]); F/=abs(F).max(1)[:,None]; yc=np.geomspace(.1*c.rc[i],1,h.NG); W=np.exp(-.5*(np.log(x[:,None]/yc[None])/h.WD)**2); P=np.linalg.pinv(np.vstack([F[:len(ix)],s.mean]),rcond=1e-6)[:,:len(ix)]@W
P/=abs(P).max(0); A=-F[len(ix):]@P; one=(s.mean@N)@P; q1=(s.mean@N)@Q@P
r=linprog(q1,A_ub=A,b_ub=np.zeros(len(A)),A_eq=one[None],b_eq=[1.],bounds=(0,None),method='highs'); print(r.status,'min q1/q (mode=1):',r.fun)
psi=P@r.x; print('support y',[(round(yc[j],4),round(r.x[j]/r.x.max(),3)) for j in np.where(r.x>1e-6*r.x.max())[0]]); print('N/m at',[(round(a,3),round(b,2)) for a,b in zip(x[u][::5],((N@psi)[ix]/(m@psi)[ix])[u][::5])])
