"""r'' = second difference of r at (y,v) = - integral over [0,y]x[y,v] of the second difference of q = lam c M/r^2 (since r_yv=-q, r fixed at y=0 and at the center). Negative share of D q in that rectangle, pointwise size, and check of the identity. Also dust: sqrt(rbar - r) convex."""
from flds import *;from multiprocessing import get_context
def job(a):
    sd,N=a;k,x,f1,f2=pair(sd);v=np.linspace(0,1,N);d=v[1];A=[base(v,h) for h in (f1(v),f2(v),(f1(v)+f2(v))/2)]
    if any(z is None for z in A): return None
    q=[np.nan_to_num(z['lam']*z['k']) for z in A];Dq=q[0]+q[1]-2*q[2];S=[v-v[:,None]-z['r'] for z in A];DS=S[0]+S[1]-2*S[2];w=np.ones(N);o=[];e=[]
    for Y in (.1,.3,.5,.7,.9):
        for V in (.4,.6,.8,1.):
            if V<Y+.05: continue
            i,j=round(Y*(N-1)),round(V*(N-1));R=Dq[:i+1,i:j+1];W=np.ones(R.shape);W[0]*=.5;W[-1]*=.5;W[:,0]*=.5;W[:,-1]*=.5;p=(np.maximum(R,0)*W).sum()*d*d;n=(np.maximum(-R,0)*W).sum()*d*d
            if DS[i,j]>1e-7*np.nanmax(abs(DS)): o.append((n/p,Y,V));e.append(abs(p-n-DS[i,j])/DS[i,j])
    return sd,k,x,max(o) if o else (0,0,0),max(e) if e else 0,float(-Dq.min()/Dq.max())
def dust():
    g=np.random.default_rng(1);n=2000;x=np.linspace(0,1,2*n+1);W=9.;c=0
    def sol(a):
        A=np.r_[0,np.cumsum((a[1:]**2+a[:-1]**2)/4/(2*n))];S=0.;o=[0.];rb=lambda i:.05+x[i]/2;f=lambda S,i:A[i]/(2*(rb(i)-S))
        for i in range(0,2*n,2):
            h=1/n;k1=f(S,i);k2=f(S+h/2*k1,i+1);k3=f(S+h/2*k2,i+1);k4=f(S+h*k3,i+2);S+=h*(k1+2*k2+2*k3+k4)/6
            if S+A[i+2]>=rb(i+2): return None
            o.append(S)
        return np.sqrt(np.array(o))
    for _ in range(200):
        A=[sum(g.normal()*np.sin((k+1)*np.pi*x) for k in range(6))*x*g.uniform(.05,.6) for _ in '12'];s=[sol(A[0]),sol(A[1]),sol((A[0]+A[1])/2)]
        if s[0] is None or s[1] is None: continue
        c+=1;W=min(W,((s[0]+s[1])/2-s[2]).min())
    print('dust: sqrt(rbar-r), pairs',c,'smallest (average - midpoint) %.1e (convex: >=0)'%W)
if __name__=='__main__':
    dust()
    with get_context('fork').Pool(4) as p:
        for N in (321,641):
            r=[q for q in p.map(job,[(s,N) for s in range(90)]) if q];w=sorted([(q[3][0],q[0],q[1],tuple(map(float,q[2])),q[3][1:]) for q in r])[::-1];print(N,'negative part / positive part of int int D q: largest',w[:4],'median %.3g'%np.median([z[0] for z in w]),'| identity error rel. max %.1e median %.1e'%(max(q[4] for q in r),np.median([q[4] for q in r])),'| -min Dq/max Dq: largest %.2f'%max(q[5] for q in r),flush=True)
