"""Independent spectrum at K=1/3. Exact background from the flat homogeneous metric, 60-digit Chebyshev
collocation (mpmath) of the linearized Bondi flow, unknown psi=delta h, modulo nothing. Variable y=R/|eta0| on the
outgoing cone; r=y sqrt(1-y), proper time to O = 2/3, past cone y=1/2. Domain [0,Y], Y in (1/2,2/3)."""
import sys, mpmath as mp
mp.mp.dps=60
s3=mp.sqrt(3)
def run(N,Y):
    n=N+1; s=[mp.cos(mp.pi*(N-i)/N) for i in range(n)]; y=[Y*(1+t)/2 for t in s]; y[0]=mp.mpf(0)
    V=mp.matrix(n,n);dV=mp.matrix(n,n);IV=mp.matrix(n,n)
    # monomial basis y^j: at 60 digits conditioning is harmless for N<=40
    for i in range(n):
        for j in range(n):
            V[i,j]=y[i]**j if j else mp.mpf(1)
            dV[i,j]=j*y[i]**(j-1) if j>1 else mp.mpf(j)
    Vi=V**-1; D=dV*Vi
    # quadrature: antiderivative from 0 of arbitrary smooth function sampled on nodes
    for i in range(n):
        for j in range(n): IV[i,j]=y[i]**(j+1)/(j+1)
    I=IV*Vi
    c=mp.mpf(3)/2                                  # x=r/(2/3)
    x=[c*t*mp.sqrt(1-t) for t in y]; xp=[c*(2-3*t)/(2*mp.sqrt(1-t)) for t in y]
    th=[-s3*t/(2-3*t) for t in y]                  # r dphi/dr, phi=(sqrt3/2)log(1-y)
    # dg/g = th^2 dx/x ; dx/x=(2-3y)/(2y(1-y)) dy -> log g = int 3y/(2(1-y)(2-3y)) dy
    g=[mp.exp(mp.mpf(3)/2*(mp.log(1-t)-mp.log(1-mp.mpf(3)/2*t)*mp.mpf(2)/3)) for t in y]
    dl=lambda t: 3*t/(2*(1-t)*(2-3*t))
    assert abs(mp.diff(lambda t: mp.mpf(3)/2*(mp.log(1-t)-mp.log(1-mp.mpf(3)/2*t)*mp.mpf(2)/3),mp.mpf('.3'))-dl(mp.mpf('.3')))<1e-20
    Gi=I*mp.matrix([g[i]*xp[i] for i in range(n)]); gb=[mp.mpf(1)]+[Gi[i]/x[i] for i in range(1,n)]
    phi=[s3/2*mp.log(1-t) for t in y]; H=mp.matrix([phi[i]+th[i] for i in range(n)]); Hy=D*H; Hx=[Hy[i]/xp[i] for i in range(n)]
    # background check: -(x-gb/2)H_x+(g-gb)th/(2x) = const
    res=[-(x[i]-gb[i]/2)*Hx[i]+((g[i]-gb[i])*th[i]/(2*x[i]) if i else 0) for i in range(n)]
    J=mp.matrix(n,n)
    for k in range(n):
        e=mp.matrix(n,1); e[k]=1; ex=[e[i]*xp[i] for i in range(n)]
        m=I*mp.matrix(ex); mean=[e[0]]+[m[i]/x[i] for i in range(1,n)]; dth=[e[i]-mean[i] for i in range(n)]
        # dlogg_y = 2 th dth xp/x ; at y=0 the integrand is 0 (th,dth=O(y))
        q=[mp.mpf(0)]+[2*th[i]*dth[i]*xp[i]/x[i] for i in range(1,n)]
        lg=I*mp.matrix(q); dg=[g[i]*lg[i] for i in range(n)]
        M=I*mp.matrix([dg[i]*xp[i] for i in range(n)]); dgb=[mp.mpf(0)]+[M[i]/x[i] for i in range(1,n)]
        de=D*e
        for i in range(n):
            v=-(x[i]-gb[i]/2)*de[i]/xp[i]+dgb[i]/2*Hx[i]
            if i: v+=((dg[i]-dgb[i])*th[i]+(g[i]-gb[i])*dth[i])/(2*x[i])
            J[i,k]=v
    ev=mp.eig(J,left=False,right=False); ev=sorted(ev,key=lambda z:-mp.re(z))
    ic=min(range(n),key=lambda i:abs(y[i]-mp.mpf(1)/2))
    a=lambda i:g[i]/gb[i]-1
    print('N',N,'Y',Y,'bg residual',mp.nstr(max(res)-min(res),3),'k^2=',mp.nstr(res[0]**2,12),'a at y=%.4f: %s'%(y[ic],mp.nstr(a(ic),6)))
    print('  ',[mp.nstr(z,9) for z in ev[:8]],flush=True)
if __name__=='__main__':
    for N in (20,30,40): run(N,mp.mpf('0.5'))
    run(40,mp.mpf('0.53'))
