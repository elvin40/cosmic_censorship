"""Control: threshold scalar solution from its approximate central field (PATHCERT 1.2, scaled by 0 -> fac), then release of all pins. R_ab=2 dphi dphi."""
from core import *
import sys
AK={1:-4276,3:1305,5:-515,7:200,9:-74}; BK={1:-17882,3:2147,5:-417,7:68,9:2}
def cpin(om0,s,ks=(1,3,5,7,9),wt=3.,noise=None):
    def ex(S,u,der):
        n=S.B.n; L=(-1.)**np.arange(n+1); c,om=S.split(u); r=[wt*(om-om0)]; E=[np.zeros(S.N)]; E[0][-1]=wt
        for m in range(1,S.M+1):
            for i in (0,1):
                j=2*m-1+i
                if m%2: 
                    t=s*1e-4*(AK.get(m,0) if i==0 else -BK.get(m,0)) if m in ks else 0.; o=4*(n+1)
                    if noise is not None: t*=1+noise[m//2,i]
                else: t=0.; o=0
                r.append(wt*(c[j,o:o+n+1]@L-t)); e=np.zeros(S.N); e[j*S.B.N+o:j*S.B.N+o+n+1]=wt*L; E.append(e)
        return np.array(r),np.array(E) if der else None
    return ex
if __name__=='__main__':
    om=119513/65536; S=Solver(Sph(16),M=13,parity=True,over=8); T=Solver(Sph(20),M=19,parity=True,over=8); V=Solver(Sph(26),M=25,parity=True,over=8)
    f=lambda th,Y:np.stack([diagcone([1,1,1],[1.3]*3)(th,Y)[:,k,l] for k,l in PAIR]+[0*Y[:,0]],1); 
    rng=np.random.default_rng(0)
    for nz in [float(x) for x in sys.argv[1:]]:
        u=S.fit(f,om)
        w=om*(1+nz*rng.normal()/2); no=nz*rng.normal(size=(9,2))
        for s in (.3,.6,.8,.9,1.): u,H=S.newton(u,it=20,ex=cpin(w,s,noise=no)); m=S.merit(u); print('%.1f %.1e/%.1e'%(s,H[-1],m),end=' ')
        u,H=S.newton(u,it=60,stall=14); print('| release m %.2e om %.5f'%(H[-1],u[-1]),flush=True)
        for Q in (T,V):
            if u[-1]<1 or H[-1]>.05: break
            u,H=Q.newton(lift(S if Q is T else T,Q,u),it=40,stall=12); print('   level M=%d n=%d m %.2e fine %.2e om %.6f (1.823630) Delta %.6f'%(Q.M,Q.B.n,H[-1],Q.fine(u),u[-1],2*np.pi/u[-1]),flush=True)
        if nz==0: np.save('runs/chop_ok.npy',u)
