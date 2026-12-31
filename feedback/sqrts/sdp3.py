"""Combined program: v=v0+r v1+r^2 v2 (r=a/d). (i) sum_i r^i [I_i+(3-i)v_i+v_i'] >=0; (ii) sum_i r^i (L_i - v_i) >=0 (two cases for L0)."""
from sdp2 import *
I=[p*(s0+U*U-m)+h*(U*U*U*U),2*p*(s1-U*b),p*p]
d=s0-m;L1_=p*(p+2*s1-.125*b*b-U*b)
LL=[('A',[d*p,L1_,p*p],d),('B',[d*(p+.75*U*U),L1_,p*p],-d)]
S=[p*(g*g+U*U),p*g*g,p*g*g]
def pos3(t,con,PS,tag,gam,mult,lv,rx=True,weights=('1','t','u')):
    """t[i]: dict monomial->exprs for power r^i"""
    lin=[var(q) for q in lv]+([g] if gam else [])
    w=[var(q) for q in QUAD if q in USE]+[lin[i]*lin[j] for i in range(len(lin)) for j in range(i,len(lin))]
    TT={'1':T1 if 'n' in USE else [[T1[i][j] for j in (0,1,2,4)] for i in (0,1,2,4)],'t':Tt if 'n' in USE else [[Tt[i][j] for j in (0,2)] for i in (0,2)],'u':T1t if 'n' in USE else [[T1t[i][j] for j in (0,2)] for i in (0,2)]}
    def gram(T,z,nm,full):
        c=len(T)-1;B=[(f,x) for f in range(c) for x in (lin if full else [one])]+[(c,x) for x in (w if full else lin)];N=len(B)
        X=cp.Variable((2*N,2*N),PSD=True);PS.append((tag+nm,B,T,z,X));Y=cp.Variable((N,N),PSD=True) if rx else None;PS.append((tag+nm+'r',B,T,z,Y))
        for i in range(N):
            for j in range(i,N):
                f=1 if i==j else 2
                for q,x in (z*T[B[i][0]][B[j][0]]*B[i][1]*B[j][1]).items():
                    t[0].setdefault(q,[]).append(-x*f*X[i,j]);t[2].setdefault(q,[]).append(-x*f*X[i+N,j+N]);t[1].setdefault(q,[]).append(-x*f*((X[i,j+N]+X[j,i+N])+(Y[i,j] if rx else 0)))
    for nm in weights: gram(TT[nm],one,nm,True)
    for nm,z in mult:
        for a in weights: gram(TT[a],z,nm+a,False)
    for i in range(3):
        for q,L in t[i].items(): con.append(cp.sum(cp.hstack(L))==0)
def go(use,Fv,weights=('1','t','u'),eps=None,L=LL,**kw):
    global USE;USE=use;f=[{M:cp.Variable() for M in mons(Fv)} for _ in range(3)];con=[];PS=[];MU=[(q,var(q)) for q in QUAD if q in use];lv=[q for q in ('U','b','l') if q in use];ep=cp.Variable() if eps is None else cp.Constant(eps)
    t=[]
    for i in range(3):
        T={q:[cp.Constant(x)] for q,x in I[i].items()}
        for M,c in f[i].items():
            for q,x in (Po({M:3-i})+flow(M)).items(): T.setdefault(q,[]).append(x*c)
        for q,x in S[i].items(): T.setdefault(q,[]).append(-x*ep)
        t.append(T)
    pos3(t,con,PS,'D',True,MU,lv,True,weights)
    for nm,Ls,z in L:
        t=[]
        for i in range(3):
            T={q:[cp.Constant(x)] for q,x in Ls[i].items()}
            for M,c in f[i].items(): T.setdefault(M,[]).append(-c)
            t.append(T)
        pos3(t,con,PS,nm,False,MU+[('z',z)],lv,True,weights)
    con.append(ep<=1);pr=cp.Problem(cp.Maximize(ep) if eps is None else cp.Minimize(0),con);pr.solve(solver='CLARABEL',**kw)
    return pr.status,ep.value,[{name(M):float(c.value) for M,c in q.items()} for q in f] if ep.value is not None else None,PS
if __name__=='__main__':
    import time
    B=['U','b','p','m','s0','s1']
    for use,Fv,W in ((B,B,('1',)),(B,B,('1','t','u')),(B+['l','n','k'],B+['l','n','k'],('1',))):
        t=time.time();s,e,f,_=go(use,Fv,W);print(use,W,s,e,'t %.0f'%(time.time()-t),flush=True)
        if e is not None and e>0: [print(i,{q:round(x,3) for q,x in f[i].items() if abs(x)>1e-2}) for i in range(3)]
