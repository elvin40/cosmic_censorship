"""Vacuum equations tangential to N, with first transversal derivatives, for general axisymmetric data; expansion at a pole.
g=e^{2s}[2 ds dv+H ds^2+2 X_A ds dx^A+gam_AB dx^A dx^B], K=d_s, N={v=0}, v affine along k=d_v, k orthogonal to the sections s=const.
At v=0: gam=dth^2+r^2 dphi^2, X^A=Y^A=(h,f), H=|Y|^2."""
import sympy as sp, sys
s,v,th,ph=sp.symbols('s v theta phi'); x=[s,v,th,ph]
F=lambda n:sp.Function(n)(th)
r,h,f,H1,X1,X2,a,t,u=[F(n) for n in ('r','h','f','H1','X1','X2','a','t','u')]
def ric(g):
    Gi=g.subs(v,0).inv().applyfunc(sp.simplify)
    # need Christoffels to first order in v: use exact inverse to first order
    g0=g.subs(v,0); g1=g.diff(v).subs(v,0); Gi1=-(Gi*g1*Gi)
    GI=(Gi+v*Gi1)
    n=4; lo=[[[ (g[e,b].diff(x[c])+g[e,c].diff(x[b])-g[b,c].diff(x[e]))/2 for c in range(n)] for b in range(n)] for e in range(n)]
    up=[[[sum(GI[k,e]*lo[e][b][c] for e in range(n)) for c in range(n)] for b in range(n)] for k in range(n)]
    def R(b,c):
        q=0
        for k in range(n):
            q+=up[k][b][c].diff(x[k])-up[k][b][k].diff(x[c])
            for e in range(n): q+=up[k][k][e]*up[e][b][c]-up[k][c][e]*up[e][b][k]
        return sp.expand(q.subs(v,0).doit())
    return R
# lower components
gm=sp.zeros(4); 
gm[0,1]=gm[1,0]=1; gm[0,0]=h**2+r**2*f**2+v*H1
gm[0,2]=gm[2,0]=h+v*X1; gm[0,3]=gm[3,0]=r**2*f+v*X2
gm[2,2]=1+v*(a+t); gm[3,3]=r**2*(1+v*(a-t)); gm[2,3]=gm[3,2]=v*r*u
g=sp.exp(2*s)*gm
# Ric tangential contains v^2 terms of gam only multiplied by g^{vv}=O(v): check by adding them
w=[F(n) for n in ('w1','w2','w3','w4','w5','w6')]
g2=gm.copy(); g2[0,0]+=v**2*w[0]; g2[0,2]+=v**2*w[1]; g2[2,0]=g2[0,2]; g2[0,3]+=v**2*w[2]; g2[3,0]=g2[0,3]; g2[2,2]+=v**2*w[3]; g2[3,3]+=v**2*w[4]; g2[2,3]+=v**2*w[5]; g2[3,2]=g2[2,3]
R=ric(sp.exp(2*s)*g2)
E={k:sp.simplify(R(*k)) for k in ((0,0),(0,2),(0,3),(2,2),(2,3),(3,3))}
# tangent to N: ell=d_s-Y ; use combinations
ll=sp.simplify(E[0,0]-2*h*E[0,2]-2*f*E[0,3]+h**2*E[2,2]+2*h*f*E[2,3]+f**2*E[3,3])
l2=sp.simplify(E[0,2]-h*E[2,2]-f*E[2,3]); l3=sp.simplify(E[0,3]-h*E[2,3]-f*E[3,3])
print('second-order transversal terms present:',any(e.has(*w) for e in (ll,l2,l3,E[2,2],E[2,3],E[3,3])))
import pickle; pickle.dump([sp.srepr(e) for e in (ll,l2,l3,E[2,2],E[2,3],E[3,3])],open('pole_eq.pkl','wb'))
for n,e in zip(('ll','l2','l3','22','23','33'),(ll,l2,l3,E[2,2],E[2,3],E[3,3])): print(n,sp.count_ops(e)); 
print('Raychaudhuri:',ll)
