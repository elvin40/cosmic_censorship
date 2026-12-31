"""Self-similar vacuum data on a past cone N (r=0), axisymmetric twist Y=w(th) d_phi, round section.
g=e^{-2T}(-2dT dr+2r q dT^2+2r h_A dx^A dT+(g0+r g1)_AB(dx^A-Y^A dT)(dx^B-Y^B dT)), K=-d_T, Lb=d_T+Y.
Solve Ric(Lb,Lb)=Ric(Lb,A)=g0^{AB}Ric_AB=0 at r=0; compare with the closed formulas."""
import sympy as sp
T,r,th,ph=X=sp.symbols('T r theta phi'); s=sp.sin(th)
w=sp.Function('w')(th); q=sp.Function('q')(th); h1,h2=[sp.Function(n)(th) for n in('h1','h2')]
a,b,c=[sp.Function(n)(th) for n in 'abc']
G=sp.Matrix([[1+r*a,r*b],[r*b,s**2+r*c]]); Y=sp.Matrix([0,w])
g=sp.zeros(4); g[0,1]=g[1,0]=-1; g[0,0]=2*r*q+(Y.T*G*Y)[0]
GY=G*Y
for i in range(2):
    g[0,2+i]=g[2+i,0]=r*[h1,h2][i]-GY[i]
    for j in range(2): g[2+i,2+j]=G[i,j]
g=sp.exp(-2*T)*g; gi=g.inv().applyfunc(sp.together)
D=sp.diff; R4=range(4)
Gam=[[[sum(gi[l,m]*(D(g[m,i],X[j])+D(g[m,j],X[i])-D(g[i,j],X[m])) for m in R4)/2 for j in R4] for i in R4] for l in R4]
dG=[[[[D(Gam[l][i][j],X[m]).subs(r,0) for m in R4] for j in R4] for i in R4] for l in R4]
G0=[[[Gam[l][i][j].subs(r,0) for j in R4] for i in R4] for l in R4]
def Ric(i,j): return sp.simplify(sum(dG[l][i][j][l]-dG[l][i][l][j] for l in R4)+sum(G0[l][l][m]*G0[m][i][j]-G0[l][j][m]*G0[m][i][l] for l in R4 for m in R4))
RR=sp.Matrix(4,4,lambda i,j: Ric(i,j) if i<=j else 0); RR=sp.Matrix(4,4,lambda i,j:RR[min(i,j),max(i,j)])
Lb=sp.Matrix([1,0,0,w])
Rll=sp.simplify((Lb.T*RR*Lb)[0]); print('Ric(Lb,Lb)=',Rll)
qs=sp.solve(Rll,q)[0]; print('q=',sp.simplify(qs))
e2=sp.simplify((RR[:,3].T*Lb)[0].subs(q,qs).doit()); h2s=sp.solve(e2,h2)[0]; print('h2=',sp.simplify(h2s))
e1=sp.simplify((RR[:,2].T*Lb)[0].subs(q,qs).doit().subs(h2,h2s).doit()); h1s=sp.solve(e1,h1)[0]; print('h1=',sp.simplify(h1s))
tr=sp.simplify((RR[2,2]+RR[3,3]/s**2)); t1=sp.Symbol('t1')
tr=sp.simplify(tr.subs(a,t1-c/s**2).doit().subs(t1,sp.Function('t1')(th)).doit()) if False else tr
print('tr eq raw:',tr)
sub=lambda e: sp.simplify(e.subs(q,qs).doit().subs(h1,h1s).doit().subs(h2,h2s).doit())
tr=sub(tr); aS=sp.solve(tr,a)[0]; thL=sp.simplify(aS+c/s**2)
# closed formulas
x=D(w,th)**2*s**2/4                       # x=|chib_hat|^2/2
kap=-(1+x)
zp=-D(s**3*D(w,th),th)/s/4                 # zeta_phi = -(1/2) div chib_hat... sign checked below
for sg in (1,-1):
  z2=sg*zp; z1=(D(w,th)*z2-0)/2
  for s3 in (1,-1):
    zz=z1+s3*D(kap,th)/2
    F=2*(1-D(s*zz,th)/s-zz**2-z2**2/s**2)/(1+x)
    print(sg,s3,'theta_L residual:',sp.simplify(sp.expand(sp.simplify(thL-F))), 'h/zeta:',sp.simplify(h1s/zz) , sp.simplify(h2s/z2))
