"""Closed form of the second-order kernel M (temporal gauge, geodesic observers) and its light-cone-gauge variables.
Scalars: a=e1.q b=e2.p c=e1.e2 u=e1.L v=e2.L P=p.q d1=p.L d2=q.L pT,qT; A=e1e1,B=e2e2, e.T=0."""
import sympy as sp, numpy as np, sys
sys.path.insert(0,'../second_order')
a,b,c,u,v,P,d1,d2,pT,qT=sp.symbols('a b c u v P d1 d2 pT qT')
G1,G2,e,U,V=sp.symbols('G1 G2 e U V')
kT=pT+qT;kL=d1+d2;w=qT*d1-pT*d2
Mcl=(-((c*w+kT*(a*v-b*u))**2+2*P*c*kT**2*u*v)/(4*P*kT)
   +qT*v**2*(u*a/d1-P*u**2/d1**2/2)/2+pT*u**2*(v*b/d2-P*v**2/d2**2/2)/2
   +qT*v*(u*c-b*u**2/d1/2)+pT*u*(v*c-a*v**2/d2/2))/kL-(pT*u**2/(2*d1))*(qT*v**2/(2*d2))
if __name__=="__main__":
    import kernel as K,boxes as B
    rng=np.random.default_rng(0);f=sp.lambdify((a,b,c,u,v,P,d1,d2,pT,qT),Mcl);L,eta=K.L,K.eta;err=0
    def hel(p,h):
        rho=abs(p[0]);n=p[1:]/rho*1.;s=np.sign(-p[0])
        m=s*p[1:]/rho; th=np.arccos(m[2]);ph=np.arctan2(m[1],m[0])
        et=np.array([0,np.cos(th)*np.cos(ph),np.cos(th)*np.sin(ph),-np.sin(th)]);ep=np.array([0,-np.sin(ph),np.cos(ph),0]);return et+1j*h*ep
    for _ in range(2000):
        x=10**rng.uniform(-1,1,4);p,_a=K.wave(x[0],x[1],rng.uniform(0,6),1);q,_b=K.wave(x[2],x[3],rng.uniform(0,6),rng.choice([1,-1]))
        e1=hel(p,rng.choice([1,-1]));e2=hel(q,rng.choice([1,-1]));k=p+q
        if abs(k@L)<.05 or abs(k[0])<.05 or abs(p@eta@q)<.01: continue
        m1=B.M(p,np.outer(e1,e1),q,np.outer(e2,e2));m2=f(e1@eta@q,e2@eta@p,e1@eta@e2,e1@L,e2@L,p@eta@q,p@L,q@L,p[0],q[0])
        err=max(err,abs(m1-m2)/(1+abs(m1)))
    print("closed form against tensor code, max relative difference",err)
    sub={a:P*(G1+U),b:P*(G2+V),c:P*(e+G2*U+G1*V+U*V),u:d1*U,v:d2*V}
    X=sp.expand(sp.cancel(sp.together(Mcl.subs(sub,simultaneous=True))*kT*kL))
    po=sp.Poly(X,G1,G2,e,U,V)
    tot=0
    for mon,co in po.terms():
        co=sp.factor(co/kT/kL); print(mon,co)
