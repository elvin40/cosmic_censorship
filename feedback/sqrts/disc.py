"""min of F1/(2 sqrt(F0 F2)) over gam, support [0,X]; psi(mu=1/2)>=0 for all a iff >= -1"""
import sys;exec(open('split.py').read().split("if __name__")[0])
for lo,n,ext in ((1e-4,50,0),(1e-10,90,0),(1e-10,90,12),(1e-16,140,12)):
    e=np.r_[0,np.geomspace(lo,1,n)];e=np.r_[e,1+np.geomspace(.05,1e4,ext)] if ext else np.r_[e,1.5];ej=jn.array(e);m=len(e)-1;mask=jn.array(np.r_[np.ones(n),np.ones(ext) if ext else [0.]])
    def H(x): f=F(mask*x/jn.sqrt(ej[1:]),ej,n)[0];return f[1]/(2*jn.sqrt(f[0]*f[2]))
    vg=jax.jit(jax.value_and_grad(H));o=[];x0=np.log(e[1:])
    for s in range(6):
        r_=np.random.default_rng(s);c=r_.normal(size=8);st=sum(ci*np.cos(np.pi*i*x0/np.log(lo)) for i,ci in enumerate(c))*(e[1:]<=1)
        r=minimize(lambda x:[np.asarray(t,float) for t in vg(x)],st,jac=True,method='BFGS',options=dict(maxiter=3000));o.append(round(float(r.fun),4))
    print(lo,n,ext,o,flush=True)
