"""(a) check of the frame change: residual of the linearized equation at fixed central time u and fixed r for psi^u = psi+beta V (time derivative by differences of the stored trajectory, two time strides);
(b) one scale functional R_q for all solutions: min over phases of -DlogR_q(v) (v sup-normalized), of the same divided by the sup over x of the response dA/x^2-free normalization, and max over T of dlogR_q/dT (breathing, needed >= 0 somewhere).
(c) dA^u(x)>0 on which x-range at all phases. usage: common.py names"""
from order import *
QS=(.03,.05,.1,.15,.3,.45)
def frame(r,o,st):
    # u_t*(d/du at fixed r) = d/dt + x d/dx ; h,psi in units with gbar(0)=1
    h,A,x,Dx=r['hs'],r['A'],r['x'],r['Dx']; xi=np.r_[0,1/x[1:]]; ts=o['ts']; sg=np.sign(r['d'][0]@o['V'][0]) if 'V' in o else 1.
    th=h-h@A.T; g=np.exp(((th*th*xi)@A.T)*x); gb=g@A.T; gC=gb[:,-1:]; G=g/gC; B=gb/gC; hx=h@Dx.T; ht=(B-x)*hx+(G-B)*th*xi; V=ht+x*hx
    s=np.sign(np.trapezoid(ana_m(r),ts)); w=(s*r['d']+o['beta'][:,None]*V)*r['g'][:,None]; w=w-w[:,:1]*0; tw=w-w@A.T; Q=((2*th*tw*xi)@A.T)*x; dg=g*Q; db=dg@A.T
    F=B*(w@Dx.T)+(db/gC)*hx+((dg-db)/gC)*th*xi+(G-B)*tw*xi; i=np.arange(st,len(ts)-st,7); D=(w[i+st]-w[i-st])/(2*st*(ts[1]-ts[0]))+x*(w@Dx.T)[i]; R=D-F[i]; R=R-R[:,:1]; return np.median(abs(R).max(1)/abs(F[i]-F[i][:,:1]).max(1))
def ana_m(r):
    h,d,A,x=r['hs'],r['d'],r['A'],r['x']; xi=np.r_[0,1/x[1:]]; th=h-h@A.T; g=np.exp(((th*th*xi)@A.T)*x); tau=d-d@A.T; Q=((2*th*tau*xi)@A.T)*x; return (Q-((g*Q)@A.T)/(g@A.T))[:,-1]
if __name__=='__main__':
    for nm in sys.argv[1:]:
        r=load(nm); o=ana(r); L,a,x=o['L'],o['a'],o['x']; e=[frame(r,o,s) for s in (2,1)]; row=[]
        for q in QS:
            z=[[np.interp(q,L[i],f[i]) for f in (o['dAu'],o['dV'],a)] for i in range(o['n']+1)] if q<L[:,-1].min() else None
            if z is None: row.append('   -         '); continue
            z=np.array(z); y=-z[:,1]/z[:,2]*0; dl=-(z[:,1]/z[:,2]); row.append('%+.3f %+.2f'%((z[:,0]/z[:,2]).min(),dl.max()))   # E_tr=V/u_t*const: dlogR/dt = D log R(V) (time unit t)
        pos=(o['dAu'][:,1:]/x[1:]**2>0).all(0); xm=x[1:][~pos].max() if (~pos).any() else 0.
        print('%-9s frame residual (stride 2,1) %.1e %.1e | '%(nm,*e)+' | '.join(row)+' | dA>0 at all phases for x>%.4f'%xm,flush=True)
