"""Can the zero of theta be passed on a path in complex time so that the diagonal kernel d=(1+a)theta^2-a of the linearized flow stays in a sector |arg d|<alpha<pi?  Exact transition k^2=1/3, z=tanh(2q/sqrt3):
theta=-(sqrt3 z+1)/(sqrt3+z), mu=(1+z^2)/4, a=mu/(1-mu).  Path from z=-1 to z=1.  Bottleneck path on a grid of the Riemann sphere (Dijkstra with max)."""
import numpy as np,heapq
r3=3**.5; th=lambda z:-(r3*z+1)/(r3+z); a=lambda z:(1+z*z)/(3-z*z); d=lambda z:(1+a(z))*th(z)**2-a(z)
z=np.linspace(-.9,.9,7); e=1e-6; zs=2/r3*(1-z*z)/(1+z/r3)                          # dz/dlog r on an outgoing cone, from r=e^(-xi)cosh(2q/sqrt3)^(1/2)
print('check of (1+a)_s/(1+a)=theta^2-a:',abs((a(z+e)-a(z-e))/(2*e)*zs/(1+a(z))-(th(z)**2-a(z))).max())
print('zeros of d (z):',np.round(np.roots(np.polysub(4*np.poly1d([r3,1])**2,np.poly1d([1,0,1])*np.poly1d([1,r3])**2)),4),'values on [-1,1]: min %.3f'%d(np.linspace(-1,1,2001)).min())
def bott(N,R,lim=np.inf):
    x=np.linspace(-R,R,2*N+1); y=np.linspace(0,R,N+1); Z=x[None]+1j*y[:,None]
    with np.errstate(all='ignore'): A=np.abs(np.angle(d(Z))); A[~np.isfinite(A)]=np.pi
    A[np.abs(Z)>lim]=np.pi
    s=(0,int(np.argmin(abs(x+1)))); t=(0,int(np.argmin(abs(x-1)))); B=np.full(A.shape,np.inf); B[s]=A[s]; h=[(A[s],s)]; prev={}
    while h:
        b,p=heapq.heappop(h)
        if p==t: break
        if b>B[p]: continue
        for di in(-1,0,1):
            for dj in(-1,0,1):
                q=(p[0]+di,p[1]+dj)
                if (di or dj) and 0<=q[0]<A.shape[0] and 0<=q[1]<A.shape[1]:
                    c=max(b,A[q])
                    if c<B[q]: B[q]=c; prev[q]=p; heapq.heappush(h,(c,q))
    P=[t]
    while P[-1]!=s: P.append(prev[P[-1]])
    P=np.array([Z[p] for p in P[::-1]]); return b,P
for N,R,l in ((300,3.,9),(600,3.,9),(1000,3.,9),(600,12.,99),(600,3.,2.6),(600,3.,2.4),(600,3.,2.2),(600,3.,2.),(600,3.,1.6)):
    b,P=bott(N,R,l); y=np.arctanh(P[1:-1]+1e-12j); print('largest Im of 2q/sqrt3 on the path: %.2f pi/2;'%(y.imag.max()/np.pi*2),'grid %d, |z| up to %.1f: smallest possible max|arg d| = %.3f pi; path through'%(N,min(R,l),b/np.pi),np.round(P[::max(1,len(P)//8)],2))
