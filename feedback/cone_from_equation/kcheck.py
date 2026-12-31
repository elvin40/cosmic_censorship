"""Check of the kernel form: D p=(2aB/x-1)p+(B/x^2)int_0^x k p dw against the full Jacobian with the label of the center (solution 1, three test functions, five phases)."""
from loops_c import *
from kernel import kern
g=Grid(4,18,40); h=g.h0; J,Jc,V,b1,a,B,th=ops(g,h); o=g.o; x=o.x; l=np.exp(np.linspace(np.log(.004),0,1500)); E=o.ev(l)
for i in range(0,40,8):
    r=[]
    for f in (np.sin(3*x),x**2*np.exp(-x),np.cos(5*x)*x):
        p=o.D@f; L=E@(o.D@(Jc[i]@f)-(B[i]-x)*(o.D@p)); hx=E@(o.D@h[i]); A,Bb,t=E@a[i],E@B[i],E@th[i]; k=kern(l,t,A,Bb,l*hx)[0]*(l[None]/l[:,None]); k=np.nan_to_num(k); P=E@p
        w=np.zeros((len(l),len(l)));d=np.diff(l)
        for m in range(1,len(l)): w[m,:m]+=d[:m]/2; w[m,1:m+1]+=d[:m]/2
        R=(2*A*Bb/l-1)*P+Bb/l**2*((k*w)@P); z=(l>.1)&(l<.97); r.append(abs(R-L)[z].max()/abs(L-(2*A*Bb/l-1)*P)[z].max())
    print('phase %d/40'%i,'relative error of the memory term',' '.join('%.1e'%q for q in r))
