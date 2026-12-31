"""Continuation in w from w=1/3. Writes sweep.json, prints sweep.log."""
from fluid import *
def start(M):
    w=1/3; tau,_=cheb(M); s=from_center(w,8.5); us=np.exp(2*s.t[-1])
    x=.5*np.log(np.maximum(us*tau,np.exp(2*s.t[0]))); Y=s.sol(x); z=np.exp(x); u=z*z
    return background(w,M,np.r_[np.exp(Y[1])*z,np.tanh(Y[3])/z,np.exp(Y[2])/u,(np.exp(Y[0])-1)/u,us])[0]
def modes2(w,M,y):
    k=modes(w,M,y); k=k[(k.real>.5)&(abs(k)<30)]; return sorted(k,key=lambda c:-c.real)
def measure(w,M,y,dl=2e-3):
    m=M+1; us=y[-1]; tf=np.linspace(0,1,4001); n,v,q,b=[interp(t,M,tf) for t in y[:-1].reshape(4,m)]
    Am1=us*tf*b; zs=us**.5
    r=dict(w=w,D=q[0],zs=zs,V0=v[-1]*zs,sonic=Am1[-1],sup_in_sonic=Am1.max(),gauge_sonic=2-(1+Am1[-1])+(1-w)*us*q[-1])
    if w==1:  # sonic point = light cone; the exterior is not continued
        return dict(r,cone=Am1[-1],sup_in_cone=Am1.max(),x_cone=0.,sup_global=np.nan,Ainf=np.nan,V_end=np.nan,xV0=None,ident=0,status=0,xmax=0)
    s=outward(w,M,y,dl); x=np.linspace(s.t[0],s.t[-1],20001); Y=s.sol(x)
    # algebraic identity residual along the outward run
    A,N,o=np.exp(Y[:3]); V=np.tanh(Y[3]); c2=np.cosh(Y[3])**2; r['ident']=float(np.abs(1-A+2*o*c2*(1+w*V*V+(1+w)*N*V)).max())
    r['status']=s.status; r['xmax']=s.t[-1]-np.log(zs)
    if w<1:
        if not len(s.t_events[0]): print('no light cone',w,s.status,s.t[-1],s.message); return dict(r,x_cone=np.nan,cone=np.nan,sup_in_cone=np.nan,sup_global=np.nan,Ainf=np.nan,V_end=V[-1],xV0=None)
        xc=s.t_events[0][0]; r['x_cone']=xc-np.log(zs); r['cone']=float(np.expm1(s.sol(xc)[0]))
        r['sup_in_cone']=max(r['sup_in_sonic'],r['cone'],float((A[x<=xc]-1).max()))
    r['sup_global']=max(r['sup_in_cone'],float((A-1).max())); r['Ainf']=A[-1]-1; r['V_end']=V[-1]
    r['xV0']=(s.t_events[1][0]-np.log(zs)) if len(s.t_events[1]) else None
    return r
if __name__=='__main__':
    M=int(sys.argv[1]) if len(sys.argv)>1 else 64; y0=start(M); out={}
    down=[1/3,.3,.25,.2,.15,.1,.07,.05,.03,.02,.01,.003,.001,1e-4,1e-5]
    up=[.36,.4,.45,.5,.55,.6,.65,.7,.75,.8,.84,.87,.888,.92,.95,.97,.98,.99,.995,1.]
    for seq in (down,up):
        y=y0.copy(); wp=1/3
        for w in seq:
            ns=max(1,int(np.ceil(abs(w-wp)/.02)))
            for ww in np.linspace(wp,w,ns+1)[1:]: y,res,it=background(ww,M,y)
            wp=w
            if w==1/3: y,res,it=background(w,M,y)
            k=modes2(w,M,y); r=measure(w,M,y); r['res']=res; r['tail']=max(abs(C.chebfit(2*smap(cheb(M)[0])-1,t,M))[-3:].max()/abs(t).max() for t in y[:-1].reshape(4,M+1))
            r['modes']=[[c.real,c.imag] for c in k]; r['lam']=k[0].real; out[w]=r
            print(f"w={w:.5f} lam={r['lam']:.7f} g={1/r['lam']:.5f} modes={[complex(round(c.real,5),round(c.imag,5)) for c in k][:4]} D={r['D']:.5g} zs={r['zs']:.5g} V0={r['V0']:+.5f} | A-1: sonic {r['sonic']:.5f} insonic {r['sup_in_sonic']:.5f} cone {r['cone']:.5f} incone {r['sup_in_cone']:.5f} glob {r['sup_global']:.5f} inf {r['Ainf']:.5f} x_c={r['x_cone']:.3f} xV0={r['xV0']} | res {res:.0e} tail {r['tail']:.0e} id {r['ident']:.0e} st {r['status']} xmax {r['xmax']:.1f}",flush=True)
    json.dump(list(out.values()),open(f'sweep_{M}.json','w'),indent=1)
