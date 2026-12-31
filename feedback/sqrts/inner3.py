import sys;sys.argv=['x'];exec(open('inner2.py').read().split("e=np.r_")[0])
for lo,n in ((1e-4,60),(1e-8,100),(1e-14,150)):
    e=np.r_[0,np.geomspace(lo,1,n)];ej=jn.array(e);x0=np.log(e[1:])
    for nm,H in (('F1 LI/GG',mk(LI,n2)),('F1 LI/pG',mk(LI,n1)),('F0 th.75',lambda g,e:(lambda r:(r[0]+(lambda U,b,p,m,s0,s1:jn.where(s0>m,(s0-m)*p,(s0-m)*(p+.75*U*U)))(*r[2]))/((r[2][2]+r[2][0]**2)*r[2][4]))(I(g,e)))):
        vg=jax.jit(jax.value_and_grad(lambda x:H(x/jn.sqrt(ej[1:]),ej)));o=[]
        for s in range(6):
            r_=np.random.default_rng(s);c=r_.normal(size=8);st=sum(ci*np.cos(np.pi*i*x0/np.log(lo)) for i,ci in enumerate(c)) if s<4 else r_.normal(size=n)
            r=minimize(lambda x:[np.asarray(t,float) for t in vg(x)],st,jac=True,method='BFGS',options=dict(maxiter=3000));o.append(round(float(r.fun),5))
        print(lo,nm,o,flush=True)
