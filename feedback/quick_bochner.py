"""Cheap test of the positive-measure form w/sigma = int e^{sigma l} dmu(l), mu >= 0 (sigma = s^2), with COMPLEX amplitude.
If true, y -> W(x+iy) (W = w/sigma, w = 1-lambda) is the Fourier transform of the positive measure e^{xl}dmu, so
 (1) |W(x+iy)| <= W(x), and (2) the matrix M_jk = W(x + i(y_j-y_k)) is positive semidefinite (Bochner).
Complex evolution of the Bondi system (same scheme as review_scan/dn.py, numpy complex). Labels: arrival (V,V) and interior (V/2, V)."""
import numpy as np, sys
def run(v, h0, want):
    N=len(v); h=h0.astype(complex).copy(); K=np.zeros(N,complex); out={}
    def rhs(h,K,i):
        lam=np.exp(-K[i:]); d=np.diff(v[i:]); dr=d*(lam[1:]+lam[:-1])/2; r=np.cumsum(dr)
        I=np.cumsum(dr*(h[i+1:]+h[i:-1])/2); t=np.r_[0,h[i+1:]-I/r]; q=np.r_[0,t[1:]**2/r]
        L=np.cumsum(dr*(q[1:]+q[:-1])/2); g=np.r_[1,np.exp(L)]; f=t*t*g
        Q=np.cumsum(dr*(f[1:]+f[:-1])/2); kd=np.exp(-K[i])*Q/r**2
        return kd, kd*t[1:]
    for i in range(N-1):
        if i in want: out[i]=K[N-1]
        k1,f1=rhs(h,K,i)
        if not np.all(np.isfinite(k1)): return None
        d=v[i+1]-v[i]; hp=h.copy(); Kp=K.copy(); hp[i+1:]+=d*f1; Kp[i+1:]+=d*k1
        if i+1<N-1:
            k2,f2=rhs(hp,Kp,i+1)
            if not np.all(np.isfinite(k2)): return None
            h[i+2:]+=d*(f1[1:]+f2)/2; K[i+2:]+=d*(k1[1:]+k2)/2
        h[i+1]+=d*f1[0]; K[i+1]+=d*k1[0]
    out[N-1]=K[N-1]; return out
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
P={'h=v':(1.,lambda v:v),'pulse':(3.,lambda v:G(v,1.,.35)),'two opposite':(4.,lambda v:G(v,1.,.3)-.7*G(v,2.,.25)),'packet':(4.,lambda v:np.sin(6*v)*G(v,1.5,.6))}
N=int(sys.argv[1]) if len(sys.argv)>1 else 241
for name,(R,f) in P.items():
    v=np.linspace(0,R,N); h=f(v); want={N//2}
    lo,hi=0.,40.
    for _ in range(40):                       # real threshold of this scheme
        m=(lo+hi)/2; o=run(v,m*h,want); ok=o is not None and abs(o[N-1])<12 and np.isfinite(o[N-1])
        lo,hi=(m,hi) if ok else (lo,m)
    sig=lo*lo; print(name,'N',N,'threshold s* %.4f'%lo,flush=True)
    for fx in (.2,.5,.8):
        x=fx*sig; ys=np.linspace(0,3*sig,31); W={lab:[] for lab in ('arrival','interior')}; bad=0
        for y in np.r_[-ys[:0:-1],ys]:
            s=np.sqrt(complex(x,y)); o=run(v,s*h,want)
            if o is None: bad+=1; W['arrival'].append(np.nan); W['interior'].append(np.nan); continue
            W['arrival'].append((1-np.exp(-o[N-1]))/complex(x,y)); W['interior'].append((1-np.exp(-o[N//2]))/complex(x,y))
        for lab in W:
            w=np.array(W[lab]); n=len(ys); c=n-1                       # w index c+m <-> y = m*dy
            if not np.all(np.isfinite(w)): print('  x=%.1f s*^2 %-8s: %d runs not regular'%(fx,lab,bad)); continue
            ratio=np.abs(w).max()/w[c].real
            M=np.array([[w[c+j-k] for k in range(n//2+1)] for j in range(n//2+1)]); herm=np.abs(M-M.conj().T).max()
            ev=np.linalg.eigvalsh((M+M.conj().T)/2)
            print('  x=%.1f s*^2 %-8s: W(x)=%.4f  max|W(x+iy)|/W(x)=%.6f  Bochner min eig/trace=%.2e  (hermitian defect %.1e)'%(fx,lab,w[c].real,ratio,ev.min()/ev.sum(),herm),flush=True)
