"""modes.py file z0,z0,...: growing modes; only |Im z|<=pi/H is independent. The time shift is 1-<a>."""
import sys; from full import *
s,h,H=load(sys.argv[1]+'.npz'); q=s.cone(h,H); print(sys.argv[1],'P',2*H,'1-<a>',1-q['am'],flush=True)
for z0 in [complex(c) if 'j' in c else float(c) for c in sys.argv[2].split(',')]:
    z,V=s.modes(h,H,z0);
    F=lambda v:np.abs(np.fft.fft(v.reshape(h.shape)*np.exp(-1j*np.pi*s.sg)[:,None],axis=0)).sum(1); saw=[(lambda f:f[s.nt//4:3*s.nt//4].sum()/f.sum())(F(V[:,i])) for i in range(len(z))]   # centered differences have spurious eigenvectors with alternating sign in time
    fm=lambda x:'%.5f'%x.real if abs(x.imag)<1e-6 else '%.4f%+.4fi'%(x.real,x.imag); ok=lambda x:abs(x.imag)<=np.pi/H*1.001
    print('z0',z0,'modes',[fm(x) for x,q in zip(z,saw) if ok(x) and q<.5],'| sawtooth, rejected',[fm(x) for x,q in zip(z,saw) if ok(x) and q>=.5],'| high-frequency fraction',['%.0e'%q for q in saw],flush=True)
    for i,x in enumerate(z):
        if abs(x.imag)<1e-6 and x.real>.3 and saw[i]<.5: np.save('mode_%s_%.4f'%(sys.argv[1],x.real),V[:,i].real.reshape(h.shape).astype(np.float32))
