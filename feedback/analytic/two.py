"""Two thresholds on one line: inner pulse (centre 1) and far shell (centre 5), outer ratio q chosen so that the shell collapses first. s_out = end of dispersal on [0,R]; b = end of dispersal on [0,Rin].
At s=b(1-eps): cone on which the inner region is critical, max mu there on rays v>Rin, and the cone on which the first trapped sphere (mu>=.995) forms."""
import numpy as np,ser,ev_lines as EL,dn,numba as nb
G=EL.G
rhs=dn.rhs
@nb.njit(error_model='numpy')
def prof(v,h0,jin,stop):
    """max mu over rays >=jin on each cone y<=stop; first cone with mu>=.995 anywhere"""
    N=len(v);h=h0.copy();K=np.zeros(N);o=np.zeros(3);a=np.zeros(N);b=np.zeros(N);c=np.zeros(N);e=np.zeros(N);m=np.full(N,np.nan)
    for i in range(stop):
        rhs(v,h,K,i,N,a,b,o)
        if not o[0]<.995: return m,i
        lam=np.exp(-K);r=0.;I=0.;mm=0.;L=0.;J=0.;qp=0.;gp=1.
        for j in range(i+1,N):
            d=v[j]-v[j-1];dr=d*(lam[j]+lam[j-1])/2;r+=dr;I+=dr*(h[j]+h[j-1])/2;t=h[j]-I/r;q=t*t/r;L+=dr*(q+qp)/2;g=np.exp(L);J+=dr*(g+gp)/2
            if j>=jin: mm=max(mm,1-J/r/g)
            qp=q;gp=g
        m[i]=mm;d=v[i+1]-v[i];rhs(v,h+d*b,K+d*a,i+1,N,c,e,o)
        if not np.isfinite(o[0]): return m,i
        for j in range(i+1,N): h[j]+=d*(b[j]+e[j])/2;K[j]+=d*(a[j]+c[j])/2
    return m,stop
for N in (1200,2400):
    R,Ri=6.5,2.9;v=np.linspace(0,R,N);hi=G(v+1e-300,1,.3);ho=G(v+1e-300,5,.4);ti=EL.thr(v[v<=Ri],hi[v<=Ri]);to=EL.thr(v,ho)
    for q in (1.03,1.08,1.2):
        h=ti*hi+q*to*ho;g=v<=Ri;b=EL.thr(v[g],h[g],1e-10);s=EL.thr(v,h,1e-8);a=dn.run(v[g],b*h[g]);V=v[g][np.nanargmax(a[2])];stop=int(np.searchsorted(v,V))
        m,i=prof(v,h*b*(1-1e-4),int(g.sum()),N-2);print('N %d q %.2f: s_out %.5f, b %.5f, inner critical ray V %.3f; at s=b(1-1e-4): max mu on rays v>%.1f over cones y<=V: %.3f; first mu>=.995 on cone y=%.3f'%(N,q,s,b,V,Ri,np.nanmax(m[:stop+1]),v[i]),flush=True)
