"""Generate the reduced exterior equations (axisymmetric, no twist, K=-d_T) from Ric=0 for
g=e^{-2T}(-2dTdr+V dT^2+e^{2a}/(1-y^2)(dy-(1-y^2)B dT)^2+(1-y^2)e^{2b}dphi^2), a=b+(1-y^2)Q, y=cos(theta)."""
import sympy as sp
T,r,y,ph=X=sp.symbols('T r y phi'); D=sp.diff; R4=range(4); u=1-y**2
F={n:sp.Function(n)(r,y) for n in('b','Q','B','V')}
b,Q,B,V=F['b'],F['Q'],F['B'],F['V']; a=b+u*Q; beta=u*B
Gy=sp.exp(2*a)/u; Gp=u*sp.exp(2*b)
g=sp.zeros(4); g[0,1]=g[1,0]=-1; g[0,0]=V+Gy*beta**2; g[0,2]=g[2,0]=-Gy*beta; g[2,2]=Gy; g[3,3]=Gp
# inverse of ghat, written by hand and checked
gi=sp.zeros(4); gi[0,1]=gi[1,0]=-1; gi[1,1]=-V; gi[1,2]=gi[2,1]=-beta; gi[2,2]=1/Gy; gi[3,3]=1/Gp
assert sp.simplify(g*gi-sp.eye(4))==sp.zeros(4)
e=sp.exp(-2*T); g=e*g; gi=gi/e
Gam=[[[sp.expand(sum(gi[l,k]*(D(g[k,i],X[j])+D(g[k,j],X[i])-D(g[i,j],X[k])) for k in R4)/2) for j in R4] for i in R4] for l in R4]
def Ric(i,j): return sp.expand(sum(D(Gam[l][i][j],X[l])-D(Gam[l][i][l],X[j]) for l in R4)+sum(Gam[l][l][k]*Gam[k][i][j]-Gam[l][j][k]*Gam[k][i][l] for l in R4 for k in R4))
E={'rr':Ric(1,1),'ry':Ric(1,2),'yy':Ric(2,2),'pp':Ric(3,3),'Tr':Ric(0,1)}
names={};rep=[]
for n,f in F.items():
    for i,j in ((2,0),(1,1),(0,2),(1,2),(1,0),(0,1),(0,0)):
        if (i,j)==(0,0): s=sp.Symbol(n); rep.append((f,s)); continue
        s=sp.Symbol(n+'_'+'r'*i+'y'*j); d=f
        if i: d=D(d,r,i)
        if j: d=D(d,y,j)
        rep.append((d,s))
rep.sort(key=lambda t:-(t[0].args[1][1] if t[0].func==sp.Derivative and len(t[0].args)==2 else (3 if t[0].func==sp.Derivative else 0)))
def S(ex):
    m={k:v for k,v in rep if k.func==sp.Derivative}
    ex=ex.replace(lambda t:t.func==sp.Derivative,lambda t:m[t])
    return ex.subs({k:v for k,v in rep if k.func!=sp.Derivative})
E={k:S(v).subs(T,0) for k,v in E.items()}
sy=sp.Symbol; brr,Qrr,Brr,Vrr=map(sy,('b_rr','Q_rr','B_rr','V_rr'))
Gy=S(Gy);Gp=S(Gp)
tf=E['yy']/Gy-E['pp']/Gp; tr=E['yy']/Gy+E['pp']/Gp
s1=sp.solve(E['rr'],brr)[0]                       # b_rr in terms of Q_rr
s2=sp.solve(sp.expand(tf.subs(brr,s1)),Qrr)[0]     # Q_rr
s3=sp.solve(E['ry'],Brr)[0]; s4=sp.solve(E['Tr'],Vrr)[0]
from sympy.printing.numpy import NumPyPrinter
P=NumPyPrinter({'fully_qualified_modules':False})
args=[str(n)+x for n in('b','Q','B','V') for x in('','_r','_y','_ry','_yy')]
def block(outs,extra=''):
    cs,ex=sp.cse([sp.together(o) if False else o for o in outs])
    return ''.join(f'    {l}={P.doprint(rh)}\n' for l,rh in cs),[P.doprint(x) for x in ex]
code='from numpy import exp\n'
c,x=block([s2]); code+=f"def Qrr(y,{','.join(args)}):\n{c}    return {x[0]}\n"
c,x=block([s1]); code+=f"def brr(y,Q_rr,{','.join(args)}):\n{c}    return {x[0]}\n"
print('s3 free',s3.free_symbols); print('s4 free',s4.free_symbols)
c,x=block([s3]); code+=f"def Brr(y,b_rr,Q_rr,{','.join(args)}):\n{c}    return {x[0]}\n"
c,x=block([s4]); code+=f"def Vrr(y,b_rr,Q_rr,B_rr,B_rry,{','.join(args)}):\n{c}    return {x[0]}\n"
c,x=block([tr]); code+=f"def trace(y,b_rr,Q_rr,B_rr,B_rry,{','.join(args)}):\n{c}    return {x[0]}\n"
open('eqs.py','w').write(code.replace('_rry','_rry'))
print(len(code))
