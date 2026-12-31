"""Path s*phi_c: maximum principles, a-priori bounds, cone position, monotonicity of mu in s. Args: n (nodes per P0).
beta = phi - zeta, zeta = dphi/dt along ingoing rays (t=-log r); on a ray V fixed. l=V-U."""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode=True
os.chdir(os.path.join(HERE,'../echoing')); sys.path[:0]=['.','../echoing2']
import numpy as np
from path import thr
from rates import center_of
from per import *
NN=int(sys.argv[1]) if len(sys.argv)>1 else 480
def fams():
    U=lambda P,n:np.arange(n)*P/n
    F=[('threshold',P0,thr(NN))]
    for sd in (4,7,11,20,22,35): P,c=center_of(sd,NN); F.append(('seed%d'%sd,P,c))
    n=2*NN; F.append(('cos 4P0',4*P0,1.8*np.cos(2*np.pi*U(4*P0,n)/(4*P0)))); F.append(('cos P0/2',P0/2,1.0*np.cos(2*np.pi*U(P0/2,NN)/(P0/2))))
    return F
def run(a):
    nm,P,c,ss,L=a; out=[]; prev=None
    for s in ss:
        S=march(s*c,P,L=L,mumax=.999)
        if S is None: out.append((nm,s,None)); prev=None; continue
        mu=1-S['gb']/S['g']; aa=mu/(1-mu); th=S['h']-S['ph']; M=np.ptp(s*c)/2; mid=(s*c.max()+s*c.min())/2
        # beta: phi_U|_V at fixed ray label: ray index i+d const -> phi(d-1,i+1)-phi(d+1,i-1); beta=d_U(r phi)/d_U r with r=R e^-U
        R,ph=S['R'],S['ph']; D=S['D']; n=S['n']; rp,rm=np.roll(R[:-2],-1,1)*np.exp(-D),np.roll(R[2:],1,1)*np.exp(D); pp,pm=np.roll(ph[:-2],-1,1),np.roll(ph[2:],1,1)
        be=(rp*pp-rm*pm)/(rp-rm); RC=R[-1]; x=R/RC; t=np.arange(n)*D-np.log(RC); am=np.trapezoid(np.r_[aa[-1],aa[-1][:1]],np.r_[t,t[0]+P])/P
        xs=np.linspace(.02,1,99); mux=np.array([np.interp(xs,x[:,i],mu[:,i]) for i in range(n)]).T
        d=dict(M=M,supmu=mu.max(),bnd=4*M*M/(1+4*M*M),a=am,hr=abs(S['h']-mid).max()/M,br=abs(be[1:]-mid).max()/M,supth2=(th**2).max(),supa=aa.max(),RC=(RC.min(),RC.max()))
        if prev is not None:
            q=mux-prev[0]; ql=mu-prev[1]; k=np.unravel_index(q.argmin(),q.shape); kl=np.unravel_index(ql.argmin(),ql.shape); d.update(dx=(q.min(),xs[k[0]],k[1]*D,prev[0][k]),dl=(ql.min(),kl[0]*D,kl[1]*D),fx=(q<-1e-4).mean(),fl=(ql[:int(8/D)]<-1e-4).mean())
        prev=(mux,mu); out.append((nm,s,d))
    return out
if __name__=='__main__':
    from multiprocessing import Pool
    ss=[.1,.2,.3,.4,.5,.6,.7,.8,.9,1.]
    with Pool(8) as p:
        for o in p.imap(run,[(*f,ss,40.) for f in fams()]):
            for nm,s,d in o:
                if d is None: print(nm,s,'march stopped',flush=True); continue
                print('%-9s s %.1f M %.3f supmu %.4f bound %.4f <a> %.4f M^2 %.3f |h|/M %.5f |beta|/M %.5f sup a/sup th^2 %.3f RC %.3f %.3f'%(nm,s,d['M'],d['supmu'],d['bnd'],d['a'],d['M']**2,d['hr'],d['br'],d['supa']/d['supth2'],*d['RC']),end='')
                if 'dx' in d: print(' | fixed(U,x): min dmu %.4f at x %.2f U %.2f (mu %.3f) frac %.3f | fixed(U,V): min %.4f at l %.2f U %.2f frac %.3f'%(*d['dx'],d['fx'],*d['dl'],d['fl']),end='')
                print(flush=True)
