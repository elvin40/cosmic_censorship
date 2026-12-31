"""Task 2 fits. P, kappa and rho on the ray and cone of the largest ratio, N=401,801,1601; kappa and P by Richardson from 801,1601. Same (k) lines as top.py. fit.log"""
from data import *
from multiprocessing import get_context
def job(z):
    k,eps,V,N=z;c,ex=centre(k,eps);v=grid(k,N,c,eps,ex);h=L[k][1](v+1e-300);h=h*thr(v,h,1e-15)*(1-eps);C,K,kap,A,_=d(v,h,h);j=int(np.searchsorted(v,V));return float(A[0,j]),float(A[2,j]),float(A[2,j]-A[3,j]),float(np.nanmax(K))
if __name__=='__main__':
    E=[1e-2,1e-3,1e-4,1e-5,1e-6,1e-7,1e-8,1e-9]
    for k,V in (('ker_0.05_1_1.5',2.2),('dbl3_-0.001',11.),('far_9_0.4_0.1',10.),('inner',1.6)):
        with get_context('fork').Pool(8) as p: r=np.array(p.map(job,[(k,e,V,N) for e in E for N in (401,801,1601)],chunksize=1)).reshape(len(E),3,4)
        P=(4*r[:,2,1]-r[:,1,1])/3;q=(4*r[:,2,2]-r[:,1,2])/3;x=-np.log10(E);print(k,'ray',V)
        for i,e in enumerate(E): print('  eps %.0e rho'%e,' '.join('%.5f'%t for t in r[i,:,0]),'P %.4g kappa %.4g 1-kappa/P %.6f Kmax %.3f'%(P[i],q[i],1-q[i]/P[i],r[i,2,3]))
        print('  slope of log P: %.3f; of log kappa: %.3f; of log(1-rho): %.3f; d log(1-rho)/d Kmax: %.2f (eps<=1e-5)'%(np.polyfit(x[3:],np.log10(P[3:]),1)[0],np.polyfit(x[3:],np.log10(q[3:]),1)[0],np.polyfit(x[3:],np.log10(q/P)[3:],1)[0],np.polyfit(r[3:,2,3],np.log(q/P)[3:],1)[0]),flush=True)
