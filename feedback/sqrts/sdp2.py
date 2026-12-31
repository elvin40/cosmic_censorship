"""As sdpcut.py with more states: n=int U^2/d, k=int t U^2/d^2, l=int U/d (U=J/t), and moment matrices with weights 1, t, 1-t on [0,1].
v is a degree-4 polynomial. Conditions: (i) I+n v+v' certified >=0 for every gamma(d)=g; (ii) L-v certified >=0."""
import sys,itertools,numpy as np,cvxpy as cp
V=['U','b','l','g','p','m','s0','s1','n','k'];DEG=dict(U=1,b=1,l=1,g=1,p=2,m=2,s0=2,s1=2,n=2,k=2);ix={q:i for i,q in enumerate(V)}
class Po(dict):
    def __add__(a,b):
        b=b if isinstance(b,Po) else Po({(0,)*len(V):b});o=Po(a)
        for q,x in b.items(): o[q]=o.get(q,0)+x
        return o
    __radd__=__add__
    def __mul__(a,b):
        if not isinstance(b,Po): return Po({q:x*b for q,x in a.items()})
        o=Po()
        for q,x in a.items():
            for r,y in b.items(): z=tuple(i+j for i,j in zip(q,r));o[z]=o.get(z,0)+x*y
        return o
    __rmul__=__mul__
    def __neg__(a): return a*-1
    def __sub__(a,b): return a+(-b if isinstance(b,Po) else -b)
    def __rsub__(a,b): return -a+b
def var(q): z=[0]*len(V);z[ix[q]]=1;return Po({tuple(z):1})
U,b,l,g,p,m,s0,s1,n,k=map(var,V);one=Po({(0,)*len(V):1})
dot=dict(U=g-U,b=U-2*b,l=U-l,p=(g-U)*(g-U)-p,m=U*U-3*m,s0=g*g-3*s0,s1=g*g-2*s1,n=U*U-n,k=U*U-2*k)
def flow(M):
    o=Po()
    for q,dq in dot.items():
        i=ix[q]
        if M[i]: z=list(M);z[i]-=1;o=o+Po({tuple(z):M[i]})*dq
    return o
def mons(vs,d=4):
    o=[]
    def rec(i,z,r):
        if r==0: o.append(tuple(z));return
        if i==len(vs): return
        for x in range(r//DEG[vs[i]]+1): y=list(z);y[ix[vs[i]]]=x;rec(i+1,y,r-x*DEG[vs[i]])
    rec(0,[0]*len(V),d);return o
name=lambda M:' '.join(q+('^%d'%x if x>1 else '') for q,x in zip(V,M) if x)
G=p+U*U;h=.5
# functions (t gamma, gamma, J, U, 1): weight 1; (gamma, U, 1): weights t and 1-t ; (t gamma, J, 1..) omitted
T1=[[s0,s1,h*(U*U-m),h*U*U,U-b],[s1,G,h*U*U,h*(U*U+n),U],[h*(U*U-m),h*U*U,m,k,b],[h*U*U,h*(U*U+n),k,n,l],[U-b,U,b,l,one]]
Tt=[[s1,h*U*U,U-b],[h*U*U,k,b],[U-b,b,h*one]]
T1t=[[T1[i][j]-Tt[a][c] for c,j in enumerate((1,3,4))] for a,i in enumerate((1,3,4))]
QUAD=['p','m','s0','s1','n','k']
def pos(t,con,PS,tag,gam,mult,lv,ld=0):
    lin=[var(q) for q in lv]+([g] if gam else [])
    w=[var(q) for q in QUAD]+[lin[i]*lin[j] for i in range(len(lin)) for j in range(i,len(lin))]
    def gram(T,z,nm,full):
        c=len(T)-1;B=[(f,x) for f in range(c) for x in (lin if full else [one])]+[(c,x) for x in (w if full else lin)];N=len(B);X=cp.Variable((N,N),PSD=True);PS.append((tag+nm,B,T,z,X))
        for i in range(N):
            for j in range(i,N):
                for q,x in (z*T[B[i][0]][B[j][0]]*B[i][1]*B[j][1]).items(): t.setdefault(q,[]).append(-x*(1 if i==j else 2)*X[i,j])
    for nm,T in (('1',T1),('t',Tt),('u',T1t)): gram(T,one,nm,True)
    for nm,z in mult:
        for a,T in (('1',T1),('t',Tt),('u',T1t)): gram(T,z,nm+a,False)
    for q,L in t.items(): con.append(cp.sum(cp.hstack(L))==0)
def go(which,Fv=('U','b','l','p','m','s0','s1','n','k'),eps=None,**kw):
    N=3-which;f={M:cp.Variable() for M in mons(Fv)};con=[];PS=[];MU=[(q,var(q)) for q in QUAD];lv=[q for q in ('U','b','l') if q in Fv];ep=cp.Variable() if eps is None else cp.Constant(eps)
    I=p*(s0+U*U-m)+h*(U*U*U*U) if which==0 else 2*p*(s1-U*b)
    slack=p*(g*g+U*U)
    t={q:[cp.Constant(x)] for q,x in I.items()}
    for M,c in f.items():
        for q,x in (Po({M:N})+flow(M)).items(): t.setdefault(q,[]).append(x*c)
    for q,x in slack.items(): t.setdefault(q,[]).append(-x*ep)
    pos(t,con,PS,'D',True,MU,lv)
    d=s0-m
    Ls=[('L1',d*p,d),('L2',d*G,-d)] if which==0 else [('L1',p*(p+2*s1-.125*b*b-U*b),None)]
    for nm,L,z in Ls:
        t={q:[cp.Constant(x)] for q,x in L.items()}
        for M,c in f.items(): t.setdefault(M,[]).append(-c)
        pos(t,con,PS,nm,False,MU+([('z',z)] if z else []),lv)
    con.append(ep<=1);pr=cp.Problem(cp.Maximize(ep) if eps is None else cp.Minimize(0),con);pr.solve(solver='CLARABEL',**kw)
    return pr.status,ep.value,{name(M):float(c.value) for M,c in f.items()} if pr.status[:7]=='optimal' else None,PS
if __name__=='__main__':
    for w,Fv in ((0,('U','b','p','m','s0','s1')),(1,('U','b','p','m','s0','s1')),(0,('U','b','l','p','m','s0','s1','n','k')),(1,('U','b','l','p','m','s0','s1','n','k'))):
        s,e,f,_=go(w,Fv);print('F%d'%w,Fv,s,e,{q:round(x,3) for q,x in (f or {}).items() if abs(x)>1e-2},flush=True)
