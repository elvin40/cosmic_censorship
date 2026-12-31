"""Q1 and Q2 numbers on the field, and Q3: sign of the leading right/left eigenvector in the variable tau=delta theta, and positivity of the half-period map.
usage: cone_test.py NAME M NE K EPS. A cone C={tau>=0} that is mapped into sg*C by the half-period map S (or by a power of S) needs right eigenvector tau_R>=0 and left density l_tau>=0."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../amplitude_branch'); from common import *
nm=sys.argv[1]; m,ne,k=map(int,sys.argv[2:5]); s=BG(nm,m,ne,k,float(sys.argv[5])); H=s.H; n=s.m; x=s.x; nx=s.nx
fr=np.fft.fftfreq(n,1/n); fr[n//2]=0; dt=lambda F:np.fft.ifft(2j*np.pi/H*fr[:,None]*np.fft.fft(F.reshape(n,-1),axis=0),axis=0).real.reshape(F.shape)
f=s.th[:n,-1]**2-s.z[:n]**2; print(nm,sys.argv[2:],'nx',nx,'H %.4f kappa %.4f'%(H,s.kap),'| f on C [%.4f,%.4f], fraction f<0 %.3f'%(f.min(),f.max(),(f<0).mean()),rss(),flush=True)
# Q1: variation of the energy, two-sided and one-sided, against 2int(1-x)tau^2 and against P0; relative variation of the full form P1
from scipy.linalg import eigh
Bt=dt(s.B[:n]); v=s.B[:n]-x; j=x<.999; w1=(Bt[:,j]/(1-x[j])); print('Q1 min (B-x)/(1-x) %.3f | B_t/(1-x) in [%.3f,%.3f], times H: %.2f'%((v[:,j]/(1-x[j])).min(),w1.min(),w1.max(),H*abs(w1).max()),end=' ')
if (v[:,j]>0).all(): r=Bt[:,j]/v[:,j]; print('| B_t/(B-x) in [%.3f,%.3f], cH %.2f, H<sup+> %.2f'%(r.min(),r.max(),H*abs(r).max(),H*np.maximum(r.max(1),0).mean()),end='')
print(flush=True)
E,M=s.maps(1.); w,V=np.linalg.eig(M); o=np.argsort(-abs(w)); w,V=w[o],V[:,o]; print('rates',fmt(w[:7],H)); U=np.linalg.inv(V)
sg=np.sign(w[0].real); T=s.Th; Ti=np.linalg.pinv(T)                                 # tau=T psi ; constants removed
# quadrature weights on nodes so that densities are comparable
W=s.w@s.V; ch=np.linspace(0,n,9).astype(int)[:-1]; P=np.eye(nx); r=V[:,0].real; l=U[0].real; L=[None]*(n+1); R=[r]; L[n]=l
for e in E: R.append(e@R[-1])
for i in range(n-1,-1,-1): L[i]=L[i+1]@E[i]
g=1/x[1:]                                                                        # psi(x)=psibar+tau, psibar(x)=psibar(0)+int_0^x tau/s ds : l(psi)=int l_tau tau dx
print('Q3 phase | a_C theta_C | right: neg/pos L1 of tau | left: neg/pos L1 of density of l on tau | left density without x>0.98 | half-period map: median, max over bumps of neg/pos')
ev=lambda c,F: F
# bumps in tau: narrow Gaussians; psi from tau by psibar'=tau/x
xx=s.xq; ww=s.w; c0=np.linspace(.04,.96,24)
def psi_of_tau(t):                                                               # nodes -> psi with psibar(0)=0
    tb=t.copy(); q=np.zeros(nx); q[1:]=t[1:]/x[1:]; 
    # solve x psibar'=tau, i.e. (I-A)psi=tau with psi mean 0 by least squares on nodes
    return np.linalg.lstsq(np.vstack([T,s.mean[None]]),np.r_[t,0],rcond=None)[0]
Bmp=np.array([psi_of_tau(x*np.exp(-((x-c)/.03)**2)) for c in c0]).T; chkT=T@Bmp; print('   bump fit error %.1e'%abs(chkT-np.array([x*np.exp(-((x-c)/.03)**2) for c in c0]).T).max())
np1=lambda t:(lambda q:(np.sum(ww*np.maximum(-q,0)),np.sum(ww*np.maximum(q,0))))(s.V@t); ratio=lambda t:min(np1(t)[0]/max(np1(t)[1],1e-300),np1(t)[1]/max(np1(t)[0],1e-300))
Out=[]
for i in ch:
    lb=L[i]@Bmp; lb=lb*np.sign(lb.sum()); th=s.th[i]; st=np.sign(th[np.argmin(abs(x-.5))]); Q=np.eye(nx)
    for jx in range(n): Q=(E[(i+jx)%n])@Q
    Y=sg*T@(Q@Bmp); rr=[np1(Y[:,q])[0]/np1(Y[:,q])[1] for q in range(len(c0))]
    print('  %.3f | %.2f %+.2f | %.3f | %.3f | %.3f | %.3g %.3g'%(i/n,s.a[i],th[-1],ratio(T@R[i]),-lb[lb<0].sum()/lb[lb>0].sum(),-lb[:20][lb[:20]<0].sum()/lb[:20][lb[:20]>0].sum(),np.median(rr),max(rr)),'| signs of l on bumps:',''.join('+' if q>0 else '-' for q in lb),flush=True)
print(rss())
