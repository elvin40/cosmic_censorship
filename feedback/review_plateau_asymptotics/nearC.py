"""Task 3: cause of the loss with additional splines near C in the element code. Grid distance of the last nodes to C, grid norm of the spline data against the true norm, and the chain with the unresolved splines removed."""
import sys; A=sys.argv[:]; sys.argv=['x',A[1]]; src=open('spline.py').read(); i=src.index("for lab,bas in"); exec(src[:i])
sys.path[:0]=[D+'/../review_quadratic_chain',D+'/../review_quadratic_cones']
k=ks[0]; f=h.F[k]; x=b.x; print(nm,'1-x of the last nodes of the element grid',np.round(1-x[-5:],5))
def truenorm(e,ne=24):
    xx=1-np.r_[0,np.geomspace(1e-7,1,6000)][::-1]; u=lambda x:-np.log(1-x+e); u0,u1=u(0.),u(1.); t=np.r_[[0]*3,np.linspace(0,1,ne-2),[1]*3]; E=np.nan_to_num(BSpline(t,np.eye(ne),3)(np.minimum((u(xx)-u0)/(u1-u0),1-1e-13)))[:,ne//4:]; w=np.interp(xx,x,fr[k].w/np.maximum(1-x,1e-9)); w[-1]=w[-2]; w=w*(1-xx); return np.sqrt(np.trapezoid(E**2*w[:,None],xx,axis=0))
for e in (.01,.002):
    gn=np.linalg.norm(fr[k].r[:,None]*near(k,e),axis=0); print('width %g: norm on the grid / true norm of the last 6 splines: '%e,np.round(gn[-6:]/truenorm(e)[-6:],4),flush=True)
U={k:axis(k,0) for k in ks}
for e in (.01,.002):
    for tol in (.5,.2,.05,0.):
        y=.4; G=[y]; nd=[]
        for j,(a,d) in enumerate(zip(ks[:-1],ks[1:])):
            B=near(a,e); g=np.linalg.norm(fr[a].r[:,None]*B,axis=0); 
            if j==0: r=g/truenorm(e); keep=abs(r-1)<(tol or 9e9)
            nd.append(keep.sum()); y=test(fr[a],fr[d],seg[j],U[a],U[d],y,np.hstack([splines(b,50,2*h.F[a]['rc']),B[:,keep]])) if y>1e-4 else 0.; G.append(y)
        print('%s splines near C (width %g) whose grid norm is correct within %s: %d of 18 | 0.40 -> %.3f (min %.3f)'%(nm,e,tol or 'any factor',nd[0],y,min(G)),flush=True)
