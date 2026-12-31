"""Left eigenvector ell of the half-period map in three variables, as density per d log x, against X=x/rc: tau (delta theta), N=d(x m)/dx with m=delta log(1+a).
Exact identity 2 theta tau = N + a m, m = J N.  usage: keys deltas"""
from img import *
def dens(c,i,ell,var,sc,wd=.1):
    s=c.s; x=s.x; th=s.th[i]; a=s.G[i]/s.B[i]-1; o=[]
    for z in sc:
        b=np.exp(-(np.log(np.maximum(x,1e-12)/z)/wd)**2)
        if var=='N': b=(b+a*(c.J@b))*x/2/np.where(x>0,th/np.maximum(x,1e-12),1)/np.maximum(x,1e-12)**1 if False else np.where(x>0,(b+a*(c.J@b))/(2*np.where(x>0,th,1)),0)
        o.append(ell@(c.po@b))
    return np.array(o)
if __name__=='__main__':
    for key in sys.argv[1].split(','):
        c=C(key); X=np.array([.3,.5,.7,.85,1,1.15,1.3,1.5,1.75,2,2.4,3,4,6,9,14,25,50,100]); print('case',key,'H %.3f'%c.H); print('  X=x/rc     ',' '.join('%7g'%q for q in X))
        for d in map(float,sys.argv[2].split(',')):
            i=c.ph(d); Q=c.map(i); w,V=np.linalg.eig(Q); k=w.real.argmax(); U=np.linalg.inv(V)[k].real; r=V[:,k].real; e=np.sign(c.s.mean@r); r*=e; U*=e; sc=X*c.rc[i]; g=sc<.97; sc=sc[g]; thm=c.s.th[i][c.ix]
            m2=c.J@(c.T@r); from nodes import Rm; mm=Rm(c.s,i)@r; ev=c.s.o.ev(sc); print('  delta %.2f rc %.4f  theta one sign: %s'%(d,c.rc[i],(thm>0).all() or (thm<0).all()))
            for v in ('tau','N'): q=dens(c,i,U,v,sc)*np.sign(c.s.th[i][-1] if v=='N' else 1); print('    ell_%-4s '%v,' '.join('%7.0e'%z if abs(z)<.01*abs(q).max() else '%7.3f'%z for z in q/abs(q).max()))
            for v,f in (('tau',ev@c.T@r),('m*thC',ev@mm*np.sign(c.s.th[i][-1])),('theta',ev@c.s.th[i]*np.sign(c.s.th[i][-1])),('a',ev@(c.s.G[i])/(ev@c.s.B[i])-1)): print('    %-8s '%v,' '.join('%7.3f'%z for z in f/(1 if v in('theta','a') else abs(f).max())))
