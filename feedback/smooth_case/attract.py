"""Data that collapse: does the interior at the first singular point tend to homogeneous collapse (k^2=1/3)?
k_eff=y^2/y', y=d phi_c/du, equals k for phi_c=-k log(u*-u)+c. The outer ray is moved in when mu there exceeds 0.9 (interior of an ingoing ray is autonomous)."""
import sys; sys.path[:0]=['..']
from evo import *
from multiprocessing import Pool
TOL=float(sys.argv[1]) if len(sys.argv)>1 else 1e-6; NN=int(sys.argv[2]) if len(sys.argv)>2 else 96; CF=float(sys.argv[3]) if len(sys.argv)>3 else 12.
def run(q):
    name,h,R,N=q; o=Ops(N); L=[]; u=0.;n=0;R0=R; seen=0
    while n<400000:
        b,g,gb=o.geo(h); mu=1-gb/g
        for _ in range(60):
            c=abs(o.C@h)
            if mu.max()<.9 and not c[-6:].max()>TOL*c.max(): break
            h=o.ev(h,o.x*.97); R*=.97; b,g,gb=o.geo(h); mu=1-gb/g
        seen=max(seen,mu.max())
        if not np.isfinite(mu.max()): return name,9,L
        if seen>.3 and mu.max()<.02 or u>50: return name,-1,L
        if n%10==0:
            k,_=o.rhs(h); e=1e-30; k2=(o.B@k)*0
            f=lambda z:o.rhs(z)[0]/R; d=f(h+1j*e*f(h)).imag/e-f(h)*o.rhs(h)[1]/R; y=f(h)[0]; L.append((u,R,y,y*y/d[0],*( (mu*(1-0*mu))[[N//4,N//2]] ), b[0]))
        if R<R0*1e-7 : return name,1,L
        dt=min(CF/N**2,1.2/N/gb[-1]); h,R,du=step(o,h,R,dt);u+=du;n+=1
    return name,0,L
if __name__=='__main__':
    N=NN;o=Ops(N);J=[]
    for w,R0,ps in ((.35,3.,None),(.6,3.5,None)):
        ps=float(np.load(f'../crit_200_{w}_{R0}.npz')['a'])
        for f in (1.001,1.01,1.1,1.5): J.append((f'gauss w={w} p/p*={f}',gauss(R0*o.x,ps*f,w=w),R0,N))
    rng=np.random.default_rng(1)
    for i in range(6):
        c=rng.normal(size=5)/np.arange(1,6)**1.0; x=o.x; ph=sum(c[j]*np.cos((j+1)*np.pi*x)for j in range(5)); hh=ph-x*sum(c[j]*(j+1)*np.pi*np.sin((j+1)*np.pi*x) for j in range(5))
        for A in (.6,1.2): J.append((f'random {i} A={A}',A*hh,1.,N))
    with Pool(9) as P:
        for name,out,L in P.imap(run,J,1):
            L=np.array(L); y=L[:,2]; print(f'{name:24s} outcome {out:+d}', 'k_eff at growth of |d_u phi_c| by 10^(2,3,4,5):',[round(float(abs(L[i,3])),4) for i in [np.argmax(abs(y)>=abs(y[0]+1e-9)*0+10**p) for p in (2,3,4,5)] if i>0],'final %.5f'%abs(L[-1,3]),'sign changes of d_u phi_c',int((np.diff(np.sign(y))!=0).sum()),flush=True)
    print('1/sqrt3 =',3**-.5)
