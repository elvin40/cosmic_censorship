"""Numerical test of the convex class K2/K3 and of the order (ORDERING.md section 4). Writes convex.json after every item."""
import numpy as np, json, sys
from evo import Ops
def f(o,h,R): a,b=o.rhs(h); return a/R,b            # d/du, dtau=du/R
def rk(o,h,R,d):
    a,b=f(o,h,R);a2,b2=f(o,h+d/2*a,R+d/2*b);a3,b3=f(o,h+d/2*a2,R+d/2*b2);a4,b4=f(o,h+d*a3,R+d*b3)
    return h+d/6*(a+2*a2+2*a3+a4),R+d/6*(b+2*b2+2*b3+b4)
def q(o,h,R):
    b,g,gb=o.geo(h); return dict(h1=o.D@h/R,h2=o.D@(o.D@h)/R**2,p=b/R,g=g,gb=gb,mu=1-gb/g)
def mind(o,H,Rs,umax=1e9,mumax=.95):
    """evolve a list of data with a common du; return min over time of monotonicity of each and of the ordered differences"""
    N=o.N;u=0;H=[h.copy() for h in H];Rs=list(Rs);R0=Rs[0];m1=[];md=[];n=0;end='arrive'
    while min(Rs)>1e-3*R0 and u<umax:
        Q=[q(o,h,R) for h,R in zip(H,Rs)]
        if n%10==0:
            m1.append([min(k['h1'].min()/abs(k['h1']).max(),0) for k in Q]+[min(k['h2'].min()/max(abs(k['h2']).max(),1e-30),0) for k in Q])
            if len(H)==2:
                R=min(Rs);y=o.x*R; e=lambda i,k:o.ev(Q[i][k],y/Rs[i])
                md.append([(e(1,k)-e(0,k)).min()/abs(e(1,k)-e(0,k)).max() for k in('h1','h2','p','g','gb','mu')])
        if max(k['mu'].max() for k in Q)>mumax: end='mu%d'%np.argmax([k['mu'].max() for k in Q]);break
        d=min(R/k['gb'][-1] for R,k in zip(Rs,Q))*8./N**2
        for i in range(len(H)): H[i],Rs[i]=rk(o,H[i],Rs[i],d)
        u+=d;n+=1
    return dict(end=end,u=u,R=Rs,single=np.min(m1,0).tolist(),diff=np.min(md,0).tolist() if md else None)
if __name__=='__main__':
    o=Ops(32);x=o.x;rng=np.random.default_rng(1);out=[];r=x
    def put(name,H):
        d=mind(o,H,[1.]*len(H));d['name']=name;out.append(d);json.dump(out,open('convex.json','w'),indent=0);print(name,d['end'],'%.3f'%d['u'],np.round(d['single'],5),None if d['diff'] is None else np.round(d['diff'],5),flush=True)
    for t in range(12):                                # K3 background, K2 difference
        A=rng.choice([.5,2,5,10]); a=rng.exponential(1,5)*A/5; b=rng.exponential(1,3)*A/10
        h=sum(a[n]*r**(n+1) for n in range(5)); put('K3+K2 #%d A=%g'%(t,A),[h,h+sum(b[n]*r**(n+1) for n in range(3))])
    for c in(.3,.5,.7):                                # K2 not K3: h''=0.1+bump
        X=np.linspace(0,1,4001);s=.1+20*np.exp(-((X-c)/.12)**2);h=np.interp(r,X,np.cumsum(np.cumsum(s))*(X[1])**2)
        cf=np.polynomial.chebyshev.Chebyshev.fit(X,np.cumsum(np.cumsum(s))*(X[1])**2,22);h=cf(r)-cf(0)+.2*r
        for A in(1,3): put('K2 notK3 c=%g A=%g'%(c,A),[A*h])
        put('order, K2 background c=%g'%c,[3*h,3*h+.3*r])
    # h'>=0 only (concave), and phi_r>=0 only
    put('K1 only: tanh-type',[3*np.tanh(4*r)]);put('K1 only: step',[3*(1+np.tanh((r-.4)/.12))])
    put('mass-order pair, small (h2=2r vs 6r-r^2 scaled)',[.01*2*3*r,.01*(6*3*r-9*r*r)])
