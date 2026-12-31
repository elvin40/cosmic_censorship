"""Frozen-geometry flow L0, back-reaction B=L-L0, homotopy L0+eps*B, and pump strength (coefficients = time mean + del*(oscillation)) for echoing scalar solutions.
usage pump.py NAME STEPS [ne k].  NAME as in review_return_map/sweep.py, or K13.  Backgrounds and full generator from no_mode/lib.py; L0 is built here.
Signs: 'raw' multiplier = flow over the basic time H without the sign change; phi itself has raw multiplier -1 (alternating) or +1 (drift, modulo constants)."""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','2'); sys.dont_write_bytecode=True
import numpy as np, resource, json; from scipy.linalg import expm
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../no_mode']; import lib
nm,m=sys.argv[1],int(sys.argv[2]); el=tuple(map(int,sys.argv[3:5])); tag='_'.join(sys.argv[1:])
d=lib.load(nm,m,el); s,H,ts,hs,sg=d['s'],d['H'],d['ts'],d['hs'],d['sg']; nx=s.nx; x=s.x; I=np.eye(nx); dt=H/m; xi=np.r_[0,1/x[1:]]
DR=s.D if hasattr(s,'D') else s.o.D; DL=getattr(s,'DL',DR); Th=I-s.A
def coef(h): _,G,B=s.fields(h); return B-x,(G-B)*xi
def L0of(v,c): return np.where((v>=0)[:,None],v[:,None]*DR,v[:,None]*DL)+c[:,None]*Th
V,C=coef(hs); L0=np.array([L0of(v,c) for v,c in zip(V,C)]); L=d['L']; Bk=L-L0
print(nm,el,'nx',nx,'H %.5f kappa %.4f 1-kappa %.4f'%(H,d['kap'],1-d['kap']),'check L0 h = F(h): %.1e'%abs(np.einsum('ijk,ik->ij',L0,hs)-d['f0']).max(),'B h = D: %.1e'%abs(np.einsum('ijk,ik->ij',Bk,hs)-d['D']).max(),flush=True)
# step maps by the Magnus midpoint-free form on the node grid: two Gauss points obtained by cubic interpolation of the generators in t
g=np.sqrt(3)/6
def gauss(A):                                                  # A (m+1,nx,nx) -> values at the two Gauss points of each step; geometry is H-periodic
    P=np.concatenate([A[-3:-1],A,A[1:3]]); o=[]
    for c in (.5-g,.5+g):
        w=[np.prod([(c-b)/(a-b) for b in range(-2,4) if b!=a]) for a in range(-2,4)]; o.append(sum(w[k]*P[k:k+m] for k in range(6)))
    return o
A0=gauss(L0); A1=gauss(Bk)
def per(f):
    M=I.copy(); E=[]
    for i in range(m):
        a,b=f(i); e=expm(dt/2*(a+b)+np.sqrt(3)/12*dt*dt*(b@a-a@b)); E.append(e); M=e@M
        if not np.isfinite(M).all(): raise SystemExit('overflow')
    return E,M
def spec(M):
    # constants are divided out: the constant vector is an exact eigenvector with raw multiplier 1; act on psi-psi(0)
    Q=(M-M[0])[1:,1:]; w,R=np.linalg.eig(Q); o=np.argsort(-abs(w)); w,R=w[o],R[:,o]; U=np.linalg.inv(R); return w,R,U
fmt=lambda w,n=8:' '.join('%+.4f(%s)'%(np.log(abs(z))/H,('-' if z.real<0 else '+') if abs(z.imag)<1e-7*abs(z) else '%.2fpi'%(np.angle(z)/np.pi)) for z in w[:n])
def hbranch(w,R,U,E,eps):
    """eigenvalue whose eigenvector overlaps h most (at eps=0 exact), and identity lam=eps<l(D)>/<l(h)>"""
    return
def ident(k,w,U,E,eps):
    if abs(w[k].imag)>1e-7*abs(w[k]): return np.nan,np.nan,np.nan
    lam=np.log(abs(w[k]))/H; l=np.zeros((m+1,nx)); u=U[k].real/np.linalg.norm(U[k]); l[m,1:]=u; l[m,0]=-u.sum()
    for i in range(m-1,-1,-1): l[i]=l[i+1]@E[i]
    l=l*np.exp(-lam*(H-ts))[:,None]*1.; Al=(l*hs).sum(1); Bl=(l*d['D']).sum(1); mA=np.trapezoid(Al,ts)/H; S=np.abs(l).sum(1).max()*abs(hs-hs[:,:1]).max()
    return eps*np.trapezoid(Bl,ts)/H/mA,(Al/mA).min(),(Bl/mA).min(),mA/S
out={'name':tag,'H':H,'kap':d['kap'],'eps':[]}
h0=(hs[0]-hs[0,0])[1:]
Es,M=per(lambda i:(A0[0][i],A0[1][i])); w,R,U=spec(M); k=int(np.argmin(abs(w-sg))); sep=sorted(abs(w-w[k]))[1]
r=R[:,k]/np.linalg.norm(R[:,k]); print(' FROZEN rates(sign of raw multiplier):',fmt(w,10)); print('  multiplier of phi: %.8f (expected %+.0f), |S h -(%+.0f) h|/|h| %.1e, distance to the next multiplier %.4f, cos(eigenvector,h) %.8f, |l||r|/|l.r| %.2e'%(w[k].real,sg,sg,abs((M-M[0])[1:,1:]@h0-sg*h0).max()/abs(h0).max(),sep,abs(r@h0)/np.linalg.norm(h0),np.linalg.norm(U[k])*np.linalg.norm(R[:,k])))
# algebraic multiplicity near sg: singular values of S-sg and of (S-sg)^2
Q=(M-M[0])[1:,1:]-sg*np.eye(nx-1); print('  eigenvalues within 0.3 of phi multiplier:',int((abs(w-sg)<.3).sum()))
c1=ident(k,w,U,Es,1.); print('  FIRST-ORDER slope dlam/deps at 0 = <l0(D)>/<l0(h)> = %.4f; min l0(h)/mean %.3f, min l0(D)/mean l0(h) %.3f; normalized pairing %.1e'%c1,flush=True); out['frozen']=[[z.real,z.imag] for z in w[:12]]; out['slope']=float(c1[0])
prev=w[k]; pr=R[:,k]; ss=np.r_[.02,np.arange(.05,1.001,.05)]
for e in ss:
    Es,M=per(lambda i:(A0[0][i]+e*A1[0][i],A0[1][i]+e*A1[1][i])); w,R,U=spec(M); ov=abs(np.conj(R[:,:14]).T@pr)/np.linalg.norm(pr)/np.linalg.norm(R[:,:14],axis=0); dl=abs(np.log(abs(w[:14]))-np.log(abs(prev)))/H
    k=int(np.argmax(ov-.6*dl)); prev,pr=w[k],R[:,k]; c=ident(k,w,U,Es,e); out['eps'].append([float(e),[[z.real,z.imag] for z in w[:12]],k])
    print(' eps %.2f'%e,fmt(w,7),'| branch of phi: no. %d rate %.4f overlap %.3f; identity B %.4f, min l(h) %.2f, min l(D) %.2f'%(k+1,np.log(abs(w[k]))/H,ov[k],c[0],c[1],c[2]),flush=True)
    json.dump(out,open(D+'/%s.json'%tag,'w'))
# pump strength
Vm,Cm=np.trapezoid(V,ts,axis=0)/H,np.trapezoid(C,ts,axis=0)/H
for q in (0.,.25,.5,.75,1.,1.1):
    Lq=np.array([L0of(Vm+q*(v-Vm),Cm+q*(c-Cm)) for v,c in zip(V,C)]); Aq=gauss(Lq); _,M=per(lambda i:(Aq[0][i],Aq[1][i])); w,_,_=spec(M); print(' pump %.2f'%q,fmt(w,6),flush=True)
    if q==0: z=np.linalg.eigvals(((L0of(Vm,Cm)-L0of(Vm,Cm)[0])[1:,1:])); z=z[np.argsort(-z.real)]; print('   mean geometry, generator eigenvalues:',np.round(z[:6],4),'pi/H = %.4f'%(np.pi/H))
print('rss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20)
