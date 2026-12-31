"""Multipliers of the branch solutions (branch.py) over one geometric period, full spherical linearization in the co-rotating frame.
bstab.py FILE nx,.. steps idx,..   ; background resampled in x; B_t dh_t + B_h dh = 0 from res()"""
import branch as B; from normal import *
z=np.load(sys.argv[1]); U=z['u']; nxs=[int(a) for a in sys.argv[2].split(',')]; m=int(sys.argv[3]); ids=[int(a) for a in sys.argv[4].split(',')]
nt,nx0=map(int,sys.argv[1].replace('.npz','').split('_')[-2:]); s=B.P(nt,nx0); k=np.fft.fftfreq(nt,1/nt); k[abs(k)==nt/2]=0
for i in ids:
    a,b,om,al,ka=s.split(U[i]); H=1/om; c0=np.fft.fft(a+1j*b,axis=0)/nt; r=[]
    for nx in nxs:
        o=dss.X(nx); B.A0=o.A(1.); c=c0@dss.X(nx0).ev(o.x).T; om_=2j*np.pi*k+1j*al
        def L(t):
            e=np.exp(om_*t/H)[None]; h=(e@c); ht=(e*om_/H)@c; X=[np.repeat(q,nx,0)+0j for q in (h.real,h.imag,ht.real,ht.imag)]; M=[]
            for v in range(4):
                w=list(X); w[v]=w[v]+1e-30j*np.eye(nx); q=B.res(o,*w,ka); M.append(np.vstack([q[0].imag.T,q[1].imag.T])/1e-30)
            return -np.linalg.solve(np.hstack(M[2:]),np.hstack(M[:2]))
        M=np.eye(2*nx); dt=H/m; g=np.sqrt(3)/6
        for j in range(m):
            L1,L2=L((j+.5-g)*dt),L((j+.5+g)*dt); M=expm(dt/2*(L1+L2)+np.sqrt(3)/12*dt*dt*(L2@L1-L1@L2))@M
        R=np.kron(np.array([[np.cos(al),np.sin(al)],[-np.sin(al),np.cos(al)]]),np.eye(nx)); w,rt=spec(R@M,H); r.append((w,rt))
    com=[(x,y) for x,y in zip(*r[0]) if abs(r[1][0]-x).min()<4e-3*(1+abs(x)) and y>-1.2]
    print('point %d eps %.3f kappa %.7f H %.5f | rates common to nx %s:'%(i,z['e'][i],ka,H,nxs),' '.join('%+.4f(%.3f)'%(y,abs(np.angle(x))/np.pi) for x,y in com),flush=True)
