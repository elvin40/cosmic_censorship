"""Echo period at the center in central proper time: extrema of phi(U) on the run closest to threshold (double precision), U* fitted, T=-log(U*-U), spacing = period/2."""
from lines import *
from scipy.optimize import brentq
for n in ('one pulse','two opposite'):
    R,f=B[n][:2];c,G_=cray(R,f)
    for N in (1601,3201):
        v,vp=G_(1e-14)(N);t=thr(v,vp,f(v));C=go(v,vp,t*f(v),jump=1e9)[2];x=np.arange(0,N,2);p=CS(x,C[:,1]);uu=CS(x,2*C[:,0]).antiderivative();e=p.derivative().roots(extrapolate=False);e=e[(e>4)&(e<N-5)];z=[0]
        for i in range(1,len(e)):
            if abs(p(e[i])-p(e[z[-1]]))>.3: z.append(i)
        u=uu(e[z]);print(n,N,'thr %.14f'%t,'extrema of phi at the center',np.round(p(e[z]),4),flush=True)
        for a in range(0,len(u)-3):        # three extrema give U* (equal spacing), the spacing is the half period
            w=u[a:a+3];q=(w[2]-w[1])/(w[1]-w[0])   # U*-U geometric: ratio q=exp(-period/2)
            print('   extrema %d-%d: period %.4f'%(a,a+2,-2*np.log(q)))
