"""Change of the argument (units of pi) of d_p and d_N at C over one half period at height e, from the Fourier continuation of a_C, theta_C, kappa_C as functions of t. Coefficients are kept up to the first k at which the envelope falls below tol; two values of tol. usage: winding.py names"""
from bg import *
for nm in sys.argv[1:]:
    b=Bg(nm); th,G,B=b.o.fields(b.X); n=b.nt; k=np.fft.fftfreq(2*n,1/(2*n)); f=[(G[:,-1]-1,1),(th[:,-1],b.sg),((B*th*b.o.xi)@b.o.I[-1],b.sg)]
    for tol in (1e-6,1e-8):
        r=[]
        for e in (.02,.1,.2,.3,.4,.5):
            v=[]
            for y,sg in f: cc=np.fft.fft(np.r_[y,sg*y])/(2*n); kk=np.arange(n); en=np.maximum.accumulate(abs(cc[:n])[::-1])[::-1]; K=kk[en<tol*en.max()].min(); m=abs(k)<=K; v.append(np.exp(1j*np.pi*np.outer(np.linspace(0,1,8001)+1j*e/b.H,k[m]))@cc[m])
            a,t,kp=v; r.append((e,)+tuple(round(float((lambda w:(w[-1]-w[0])/np.pi)(np.unwrap(np.angle(d)))),2) for d in ((1+a)*t*t-a,(1+a)*(2*t*t+kp**2)-2*a-1)))
        print(nm,'tol %.0e'%tol,r,flush=True)
