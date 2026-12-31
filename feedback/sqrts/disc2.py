"""discriminant with the simple lower bounds of the outer integral: L0 (theta=.75), L1=p(p+2s1-b^2/8-Ub), L2=p^2. D=1."""
exec(open('inner.py').read().split("def H0")[0].replace("return a,b,(","return a,b,jn.sum(w*P**2/d**2),("))
TH=.75
def tot(g,e):
    a,b_,c_,(U,b,p,m,s0,s1)=I(g,e);D=s0-m
    return a+jn.where(D>0,D*p,D*(p+TH*U*U)),b_+p*(p+2*s1-b*b/8-U*b),c_+p*p
for lo,n in ((1e-4,50),(1e-10,90),(1e-16,140)):
    e=np.r_[0,np.geomspace(lo,1,n)];ej=jn.array(e)
    def H(x): f=tot(x/jn.sqrt(ej[1:]),ej);return f[1]/(2*jn.sqrt(f[0]*f[2]))
    vg=jax.jit(jax.value_and_grad(H));o=[];x0=np.log(e[1:])
    for s in range(6):
        r_=np.random.default_rng(s);c=r_.normal(size=8);st=sum(ci*np.cos(np.pi*i*x0/np.log(lo)) for i,ci in enumerate(c))
        r=minimize(lambda x:[np.asarray(t,float) for t in vg(x)],st,jac=True,method='BFGS',options=dict(maxiter=3000));o.append(round(float(r.fun),4))
    print(lo,n,o,flush=True)
