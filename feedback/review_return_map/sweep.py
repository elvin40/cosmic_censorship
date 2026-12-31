"""Test of (M) and of the kernel version on further solutions. usage sweep.py NAME STEPS
Prints: leading multipliers of the map over the basic time; range of f=theta^2-zeta^2 with residual of theta'=a theta+zeta; amplitude response q over 4 basic times, 8 phases;
kernel test: sign of the response at t of the defect D(s) inserted at s<=t."""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','2'); sys.dont_write_bytecode=True
import numpy as np, resource; from scipy.linalg import expm; from scipy.interpolate import make_interp_spline as mis
R=os.path.dirname(os.path.abspath(__file__))+'/..'; sys.path[:0]=[R+'/third',R+'/ladder']; import dss,full
nm,m=sys.argv[1],int(sys.argv[2]); ep=1e-30
class P:                                                   # polynomial grid on [0,1]
    def __init__(s,o): s.o=o; s.x=o.x; s.nx=o.nx; s.eC=np.eye(o.nx)[-1]; s.A=o.Am
    def rhs(s,h,jac=False): return dss.rhs(s.o,h,jac)
    def fields(s,h): b,g,gb=dss.geo(s.o,h); return h-h@s.A.T,g/gb[:,-1:],gb/gb[:,-1:]
if nm=='s1el':                                             # solution 1 on elements, to test the pair at 0.32
    nt,nx=48,64; u=np.load(R+'/r1_cert/sol_s1_48_64.npz')['u']; H=.5/u[-1]; o=dss.X(nx); s=full.S(nt,int(sys.argv[3]),int(sys.argv[4]),.05,X1=1.); h=u[:-1].reshape(nt,nx)@o.ev(s.x).T; t=np.arange(nt)/nt*H; sg,c0=-1.,0.
elif nm in('s2r','s2a','s3a','s4r','s4a','s5t','s5e'): s,h,H=full.load(R+'/ladder/%s.npz'%nm); t=s.t(H); sg,c0=-1.,0.
elif nm=='s51_b' or 1:
    z=np.load(R+'/return_map/s51_b.npz' if nm=='s51_b' else R+('/stable_naked/sol/%s.npz' if nm[0]=='d' else '/index/sol/last_%s.npz')%nm); H=float(z['P']); nt=len(z['h'])
    if 'ne' in z.files: s=full.S(nt,int(z['ne']),int(z['k']),.04,W=z['W'],X1=1.04); t=s.t(H)
    else:
        s=P(dss.X(len(z['x']))); k=np.fft.fftfreq(nt,1/nt); w=np.fft.fft(z['W'])/nt; k0=k.copy(); k0[0]=1; g=w/(2j*np.pi*k0); g[0]=0; t=H*(np.arange(nt)/nt+np.real(np.fft.ifft(g)*nt)-np.real(g.sum()))
    d_=abs(s.x-z['x']).max(); assert d_<1e-9,('grid',d_)
    c0=float(z['kap'])*H; h=z['h']+float(z['kap'])*t[:,None]; sg=1.
hf=mis(np.r_[t-H,t,t+H,2*H],np.vstack([sg*(h-c0),h,sg*h+c0,(h[:1]+2*c0 if sg>0 else h[:1])]),k=9,axis=0); dh=hf.derivative(); nx=s.nx; dt=H/m; r3=np.sqrt(3)/6
ts=np.arange(m+1)*dt; hs=hf(ts); res=max(abs(dh(q)[None]-s.rhs(hf(q)[None])).max() for q in ts[::max(1,m//24)])
E=[]; M=np.eye(nx)
for i in range(m): L=s.rhs(hf(ts[i]+np.array([.5-r3,.5+r3])*dt),True)[1]; e=expm(dt/2*(L[0]+L[1])+np.sqrt(3)/12*dt*dt*(L[1]@L[0]-L[0]@L[1])); E.append(e); M=e@M
w=np.linalg.eigvals(sg*M); w=w[np.argsort(-abs(w))]
fld=lambda d:np.array([(lambda th,G,B:(G@s.eC-1,th@s.eC))(*s.fields(d))]); th,G,B=s.fields(hs); a=G@s.eC-1; thC=th@s.eC; ph=(hs-th)@s.eC; ze=-mis(ts,ph,k=7).derivative()(ts); f=thC**2-ze**2; r1=mis(ts,thC,k=7).derivative()(ts)-a*thC-ze; j=f.argmin(); kap=np.trapezoid(a,ts)/H
print(nm,'nx',nx,'H %.4f kappa %.4f residual %.1e'%(H,kap,res),'rates(arg/pi):',' '.join('%.4f(%.2f)'%(np.log(abs(z))/H,np.angle(z)/np.pi) for z in w[:8]),flush=True)
print('  f=theta^2-zeta^2 in [%.4f,%.4f]; at the minimum theta %.4f zeta %.4f, residual of theta eq. there %.1e (max %.1e); min|theta| %.3f'%(f.min(),f.max(),thC[j],ze[j],r1[j],abs(r1).max(),abs(thC).min()))
def nz(d,S):
    c=max(1.,abs(d).max()/1e3); return d/c,S*c
def q(i,d): G=s.fields((hs[i]+1j*ep*d)[None])[1][0]@s.eC; return G.imag/ep/G.real
out=[]
for j0 in range(0,m,m//8):
    d=hs[j0]-hs[j0,0]; v=[]; S=1.
    for i in range(4*m+1):
        k=(j0+i)%m; sgn=sg**((j0+i)//m); v.append(S*q(k,sgn*d)); d,S=nz(E[k]@d,S)
    out.append((j0/m,v[0],min(v),sum(a_*b_<0 for a_,b_ in zip(v,v[1:]))))
print('  amplitude: phase:q(0),min q,sign changes  ',' '.join('%.2f:%.2f,%.2f,%d'%o for o in out),flush=True)
neg=[];tot=0
for j0 in range(0,m,m//32):
    ps=hs[j0]-hs[j0,0]; f0,J=s.rhs(hs[j0:j0+1],True); d=J[0]@hs[j0]-f0[0]; v=[]; S=1.
    for i in range(3*m+1):
        k=(j0+i)%m; sgn=sg**((j0+i)//m); v.append(S*q(k,sgn*d)); d,S=nz(E[k]@d,S)
    v=np.array(v); tot+=1; n=(v<0); neg.append((j0/m,v[0],n.mean(),v[-1]>0)); wst=0 if j0==0 else wst; wst=min(wst,v.min())
neg=np.array(neg); print('  kernel: insertion phases %d; immediate response in [%.3f,%.3f]; phases with a negative later response %d (largest share of times %.2f); final sign positive for %d'%(tot,neg[:,1].min(),neg[:,1].max(),(neg[:,2]>0).sum(),neg[:,2].max(),neg[:,3].sum()),'most negative value %.3f'%wst)
print('  rss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20,flush=True)
