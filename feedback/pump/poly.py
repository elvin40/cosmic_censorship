"""Second discretization: background interpolated to ONE global Chebyshev polynomial in x on [0,1] (third/dss.py operators) instead of elements with upwind interfaces.
Frozen, full, and time-averaged full spectra; also the pump amplitude (periodic part of mu_C=2m/r on C). usage poly.py NAME STEPS NX [ne k]"""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','2'); sys.dont_write_bytecode=True
import numpy as np, resource; from scipy.linalg import expm
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../no_mode',D+'/../third']; import lib,dss
nm,m,nx=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); d=lib.load(nm,m,tuple(map(int,sys.argv[4:6]))); s,H,ts=d['s'],d['H'],d['ts']; mu=d['a']/(1+d['a'])
o=dss.X(nx); hs=d['hs']@(s.ev(o.x) if hasattr(s,'ev') else s.o.ev(o.x)).T; f,L=dss.rhs(o,hs,True); b,g,gb=dss.geo(o,hs); G=g/gb[:,-1:]; B=gb/gb[:,-1:]; xi=np.r_[0,1/o.x[1:]]; Th=np.eye(nx)-o.Am
L0=(B-o.x)[:,:,None]*o.D+((G-B)*xi)[:,:,None]*Th; q=np.sqrt(3)/6
def gauss(A):
    P=np.concatenate([A[-3:-1],A,A[1:3]]); return [sum(np.prod([(c-b)/(a-b) for b in range(-2,4) if b!=a])*P[a+2:a+2+m] for a in range(-2,4)) for c in (.5-q,.5+q)]
def mul(A):
    M=np.eye(nx); F=gauss(A)
    for i in range(m): a,b=F[0][i],F[1][i]; M=expm(H/m/2*(a+b)+np.sqrt(3)/12*(H/m)**2*(b@a-a@b))@M
    w=np.linalg.eigvals((M-M[0])[1:,1:]); w=w[np.argsort(-abs(w))]; return ' '.join('%+.4f(%s)'%(np.log(abs(z))/H,('-' if z.real<0 else '+') if abs(z.imag)<1e-7*abs(z) else '%.2fpi'%(np.angle(z)/np.pi)) for z in w[:9])
print(nm,'poly nx',nx,'m',m,'L0h-N %.0e'%abs(np.einsum('ijk,ik->ij',L0,hs)-f).max(),'| 2m/r on C: min %.4f max %.4f mean %.4f, relative amplitude (max-min)/(2 mean) %.4f'%(mu.min(),mu.max(),np.trapezoid(mu,ts)/H,np.ptp(mu)/2/(np.trapezoid(mu,ts)/H)))
print('  frozen:',mul(L0)); print('  full:  ',mul(L)); Z=np.linalg.eigvals(((lambda Q:Q-Q[0])(np.trapezoid(L,ts,axis=0)/H))[1:,1:]); print('  averaged full:',np.round(Z[np.argsort(-Z.real)][:7],4),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20,flush=True)
