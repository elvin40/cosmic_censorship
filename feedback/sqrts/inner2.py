from inner import *
def mk(L,nn):
    def H(g,e):
        _,a,(U,b,p,m,s0,s1)=I(g,e);return (a+L(U,b,p,s1))/nn(U,p,s1)
    return H
L1=lambda U,b,p,s1:p*(p+2*s1-b*b/8-U*b)
LI=lambda U,b,p,s1:2*s1*(p+U*U/2)-U*b*p-U**3*b/3+p*p+p*U*U+U**4/3
n1=lambda U,p,s1:p*(p+U*U+s1)
n2=lambda U,p,s1:(p+U*U)*(p+U*U+s1)
e=np.r_[0,np.geomspace(1e-4,1,45)];ej=jn.array(e)
for nm,H in (('L1/pG',mk(L1,n1)),('LI/pG',mk(LI,n1)),('LI/GG',mk(LI,n2))):
    vg=jax.jit(jax.value_and_grad(lambda x:H(x/jn.sqrt(ej[1:]),ej)));o=[]
    for s in range(5):
        r=minimize(lambda x:[np.asarray(t,float) for t in vg(x)],np.random.default_rng(s).normal(size=len(e)-1),jac=True,method='BFGS',options=dict(maxiter=1500));o.append(float(r.fun))
    print(nm,o,flush=True)
g=r.x/np.sqrt(e[1:]);print(np.c_[e[1:],g/abs(g).max()][::4])
