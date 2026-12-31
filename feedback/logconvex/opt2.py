"""minimize 2c1c3/c2^2 in D=4: phi_v = v/(v^2+eps^2)^(1)*(linear spline in log v on nodes) + weak outer shell. eps=1. checkpoint: opt2.jsonl
argv: seed seconds nodes range_log"""
import sys,os,json,time;from direct import *;from scipy.optimize import minimize
B_,LV_=.01,8.
def dat(z,LR,N):
    b=B_;V=np.exp(LR+LV_);R=2*V;v,vp=grid2(R,N,1.);nd=np.linspace(0,LR,len(z))
    def p(v):
        r=np.sqrt(1+v*v);t=np.log(r);return np.interp(t,nd,z)/r*np.exp(-(v/np.exp(LR))**4)+b*np.max(abs(z))/V*np.exp(-((v/V-1)/.25)**2)
    X,W=leggauss(8);X=(X+1)/2;W=W/2;dv=np.diff(v);phi=np.concatenate([[0],np.cumsum((p(v[:-1,None]+dv[:,None]*X)*W).sum(1)*dv)]);return v,vp,phi+v*p(v)
def val(z,LR,N,full=0):
    v,vp,h=dat(z,LR,N);c=[q for q in series(v,vp,h/np.max(abs(h)))];c1,c2,c3,c4=c
    with np.errstate(all='ignore'):q=2*c1*c3/c2**2
    w=v[::2][:c1.shape[0]];ok=(w>.01)&(w<np.exp(LR));j=np.argmin(abs(v-1.3*np.exp(LR+LV_)));x=np.where(ok&np.isfinite(q[:,j]),q[:,j],9);k=x.argmin();return (x[k],w[k],v[j],[float(a[k,j]) for a in c]) if full else x[k]
if __name__=='__main__':
    sd,T,n,LR=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]);rng=np.random.default_rng(sd);t0=time.time()
    while time.time()-t0<T:
        d=rng.uniform(0,.4);z=np.exp(d*np.linspace(0,LR,n))*np.exp(.3*rng.normal(size=n));z/=np.abs(z).max();best=9
        for rep in range(6):
            r=minimize(lambda z:val(z,LR,241),z,method='Powell' if rep%2 else 'Nelder-Mead',options=dict(maxfev=1500));z=r.x/np.abs(r.x).max()
            if best-r.fun<1e-5:break
            best=r.fun
        o=[val(z,LR,N,1) for N in (481,961)];rec=dict(sd=sd,LR=LR,z=z.tolist(),f=r.fun,chk=[[float(a[0]),float(a[1])] for a in o]);open('opt2.jsonl','a').write(json.dumps(rec)+'\n');print(rec,flush=True)
