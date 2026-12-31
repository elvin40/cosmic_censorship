"""(1) sup|d_t P0|/P0 on the field (= sup|B_t|/(B-x)) and in the stored finite-dimensional examples; (2) closed Hamiltonian system of the examples: relative Maslov index at sigma=+-1 between eps=0 and 1, against the number of growing modes"""
import sys,os,glob; D0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D0+'/../amplitude_branch'); from common import *
for nm,m,ne,k,ep in (('s1el',200,7,12,.05),('s2a',200,10,12,.03),('s3a',300,14,10,.025)):
    s=BG(nm,m,ne,k,ep); n=s.m; f=np.fft.fftfreq(n,1/n); f[n//2]=0; Bt=np.fft.ifft(2j*np.pi/s.H*f[:,None]*np.fft.fft(s.B[:n],axis=0),axis=0).real; v=s.B[:n]-s.x; ok=s.x<.999
    print(nm,'min (B-x)/(1-x) %.3f'%(v[:,ok]/(1-s.x[ok])).min(),' sup |B_t|/|B-x| %.3g'%(abs(Bt[:,ok]/v[:,ok])).max(),' sup |B_t|/(1-x) %.3g'%(abs(Bt[:,ok])/(1-s.x[ok])).max(),flush=True)
import model4 as M; from scipy.linalg import eigh; from scipy.integrate import solve_ivp
Om=np.zeros((4,4)); Om[0,1]=1; Om[1,0]=-1; Om[2,3]=1; Om[3,2]=-1; e0=np.array([1,-1.,0,0])
for fn in sorted(glob.glob(D0+'/model4*_ex*.npz')):
    z=np.load(fn); N=len(z['P0']); assert N==M.N; P0=z['P0']; dP=M.d(P0); rt=max(abs(eigh(dP[i],P0[i],eigvals_only=True)).max() for i in range(N)); f0,f1=M.interp(P0),M.interp(z['b'])
    F=lambda t,e:np.outer(e0,e0)+np.pad(f0(t)+e*f1(t),((1,0),(1,0)))
    # omega(u',v)=F(v,u): u'^T Om = F u -> u' = Om F u  (Om^T=-Om, Om^2=-1: Om^T u' = F u -> u' = Om F u)
    def Psi(e): return solve_ivp(lambda t,X:(Om@F(t,e)@X.reshape(4,4)).ravel(),(0,M.H),np.eye(4).ravel(),rtol=1e-8,atol=1e-10,method='DOP853').y[:,-1].reshape(4,4)
    # Krein-angle count: eigenvalues of the unitary Cayley-type matrix W(e) of the Lagrangian graph; crossings of ker(Psi-sigma) counted by the spectral flow of the unitary
    I=np.eye(4); Jc=1j*Om; w,V=np.linalg.eigh(Jc); Vp=V[:,w>0]; Vm=V[:,w<0]
    def U(e,sg):                                                       # graph Lagrangian of Psi vs diagonal(sigma): unitary from positive to negative parts of (-iOm)+(iOm) on C^8
        P=sg*Psi(e); A=np.block([[Vp.conj().T@P],[Vm.conj().T@I]]); Bm=np.block([[Vm.conj().T@P],[Vp.conj().T@I]]); A0=np.block([[Vp.conj().T],[Vm.conj().T]]); B0=np.block([[Vm.conj().T],[Vp.conj().T]]); return (Bm@np.linalg.inv(A))@np.linalg.inv(B0@np.linalg.inv(A0))
    out=[]
    for sg in (1,-1):
        es=np.linspace(0,1,401); last=None; fl=0.; nul=0
        for e in es:
            u=U(e,sg); th=np.sort(np.angle(np.linalg.eigvals(u)))
            if last is not None:
                import itertools; best=None
                for sh in range(4):
                    q=np.roll(th,sh); dd=(q-last+np.pi)%(2*np.pi)-np.pi; c=abs(dd).sum()
                    if best is None or c<best[0]: best=(c,q,dd)
                a,b=last,last+best[2]; fl+=sum((np.floor(b/(2*np.pi)-1e-9)-np.floor(a/(2*np.pi)-1e-9))); mono=(best[2].min(),best[2].max()); nul=[min(nul[0],mono[0]),max(nul[1],mono[1])] if nul else list(mono); last=best[1]
            else: last=th
        out.append((sg,int(fl),['%.1e'%x for x in nul]))
    ng=[int(sum(np.log(abs(M.rates(dict(P0=P0,b=z['b']),e)[0]))/M.H>1)) for e in (0,.5,1.)]
    print(os.path.basename(fn),'sup|dP0|/P0 %.3g'%rt,'| spectral flow (sigma, count, range of angle steps):',out,'| rates>1 at eps 0,.5,1:',ng,flush=True)
