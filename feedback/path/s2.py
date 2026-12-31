"""Large multiples s*phi_c: is the cone still at finite radius? Prints <a> on C, sup mu, range R_C and convergence of R in l. L=40."""
import sys; from s1 import *
def big(a):
    nm,P,c,s,L=a; S=march(s*c,P,L=L,mumax=.9999,dr=0.)
    if S is None: return nm,s,'march stopped'
    n=S['n']; mu=1-S['gb']/S['g']; aa=mu/(1-mu); RC=S['R'][-1]; t=np.arange(n)*S['D']-np.log(RC); am=np.trapezoid(np.r_[aa[-1],aa[-1][:1]],np.r_[t,t[0]+P])/P
    k=int(L/2/S['D']); return nm,'s %.2f M %.2f n %d supmu %.4f <a> %.4f RC %.4g..%.4g relative change of R over the last half of l %.1e  |h|/M %.5f'%(s,np.ptp(s*c)/2,n,mu.max(),am,RC.min(),RC.max(),abs(S['R'][k]/RC-1).max(),abs(S['h']).max()/abs(s*c).max())
if __name__=='__main__':
    from multiprocessing import Pool
    J=[]
    for n in (480,960):
        U=np.arange(n)/n; tri=2*abs(2*((U+.0)%1)-1)-1
        import s1; s1.NN=n; F=[('threshold',P0,thr(n))]
        for sd in (7,22): P,c=center_of(sd,n); F.append(('seed%d'%sd,P,c/abs(c).max()))
        F+=[('cosP0',P0,np.cos(2*np.pi*U)),('triP0',P0,tri),('tri3P0',3*P0,tri),('cosP0/2',P0/2,np.cos(2*np.pi*U))]
        J+=[(f[0],f[1],f[2],s,40.) for f in F for s in ((1.,1.2,1.5,2.) if f[0]=='threshold' else (1.,2.,3.,4.,6.))]
    with Pool(8) as p:
        for r in p.imap(big,J): print(*r,flush=True)
