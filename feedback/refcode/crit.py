"""Threshold phenomenology with ref. thr = parameter search with the indicator 'all rays arrive' (used only to place amplitudes, not as a verdict)."""
from ref import *;import sys
def arrive(v,vp,h):
    C,T,last=go(v,vp,h,jump=1e9)[2:5];return last>=len(v)-1 and np.max(C[:,8])<.05
def thr(v,vp,h,tol=1e-15):
    a=.3/np.ptp(h)
    if arrive(v,vp,a*h):
        while arrive(v,vp,a*h): a*=1.5
        lo,hi=a/1.5,a
    else:
        while not arrive(v,vp,a*h): a/=1.5
        lo,hi=a,a*1.5
    while hi-lo>tol*hi:
        m=(lo+hi)/2
        if m<=lo or m>=hi: break
        if arrive(v,vp,m*h): lo=m
        else: hi=m
    return lo
def cray(R,f,N=601,ex=.23,last=1e-8,core=.1):
    """critical ray = label with the largest K at arrival, followed to 1-s/s*=last with clustering. returns c and a function eps -> grid maker"""
    v,vp=lin(R,N);t=thr(v,vp,f(v),1e-6);c=None
    for q in 10.**-np.arange(2,1-np.log10(last),2):
        E=go(v,vp,t*(1-q)*f(v))[1];K=Klog(E,vp[::2])[0];j=int(np.argmax(K[:-2])) if c is None or 1 else 0;c=max(v[::2][j],1e-3*R)
        v,vp=clus(R,N,c,core*q**ex*c);t=thr(v,vp,f(v),1e-15)
    return c,lambda e:(lambda n:clus(R,n,c,core*e**ex*c))
if __name__=='__main__':
    from scipy.interpolate import CubicSpline as CS
    from scipy.optimize import least_squares
    F={'pulse':(4.5,lambda v:v*np.exp(-((v-1.2)/.35)**2)),'pair':(5.2,lambda v:np.exp(-((v-1)/.3)**2)-.55*np.exp(-((v-2.2)/.5)**2))}
    for n,(R,f) in F.items():
        c,G=cray(R,f)
        for N in (801,1601,3201):
            v,vp=G(1e-11)(N);t=thr(v,vp,f(v));A,E,C,T,l,_=go(v,vp,t*(1-1e-12)*f(v))
            x=np.arange(0,N,2);U=np.r_[0,np.cumsum((C[1:,0]+C[:-1,0])*2)];p=CS(x,C[:,1]);uu=CS(x,2*C[:,0]).antiderivative();e=p.derivative().roots(extrapolate=False);e=e[(e>4)&(e<N-5)];ue=uu(e);pe=p(e)
            # extrema with alternating sign of the known amplitude: keep swings > 0.3
            z=[0]
            for i in range(1,len(e)):
                if abs(pe[i]-pe[z[-1]])>.3: z.append(i)
            u=ue[z];print(n,N,'c %.6f thr %.12f'%(c,t),'n extrema',len(u),'values',np.round(pe[z],3))
            for a in range(1,4):
                w=u[a:a+5]
                if len(w)==5:
                    q=least_squares(lambda y:np.diff(-np.log(w[-1]+np.exp(y[0])-w))-y[1]/2,[np.log((w[-1]-w[-2])/4),3.4],xtol=1e-14,ftol=1e-14);print('   extrema %d-%d: period (2 x spacing) %.4f, rms %.1e'%(a,a+4,q.x[1],np.sqrt(2*q.cost/4)))
        # exponents
        o=[];b=[]
        for e in 10.**-np.arange(2,10.01,.25):
            v,vp=G(e)(1201);t=thr(v,vp,f(v));C=go(v,vp,t*(1-e)*f(v))[2];x=np.arange(0,1201,2);o.append((e,abs(CS(x,C[:,1])(x,1)/(2*C[:,0])).max()))
            r=one(v,vp,t*(1+e)*f(v));b.append((e,r[3][2] if r[0]==TRAP else np.nan))
        for lab,q,sg in (('max |dphi/dU| at center, dispersing',o,-1),('radius of the first trapped sphere on the grid',b,1)):
            q=np.array(q);q=q[np.isfinite(q[:,1])];L=np.log(q[:,0]);y=np.log(q[:,1]);W=2*np.pi/(3.4455/2/.374)
            for lo in (1e-10,1e-8):
                g=(q[:,0]>=lo*.99)&(q[:,0]<=1.01e-3);M=np.c_[L,L*0+1,np.cos(W*L),np.sin(W*L)][g];s=np.linalg.lstsq(M,y[g],rcond=None)[0];print(n,lab,'fit from %.0e to 1e-3, %d points: exponent %.4f'%(lo,g.sum(),sg*s[0]),flush=True)
        print('  trapped radii',[('%.0e'%a,'%.2e'%q) for a,q in b[::4]])
