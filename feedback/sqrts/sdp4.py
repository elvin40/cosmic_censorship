"""Structured program for an exact certificate. v0 free, v1 and v2 multiples of p. Multipliers: 1, p, be2=(g-U)^2, m, s0, s1, (z=+-(s0-m)).
Maximizes the common lower bound dl of all eigenvalues of all Gram matrices."""
from sdp2 import *
I=[p*(s0+U*U-m)+h*(U*U*U*U),2*p*(s1-U*b),p*p]
d=s0-m;L1_=p*(p+2*s1-.125*b*b-U*b);R3=.75
LL=[('A',[d*p,L1_,p*p],d),('B',[d*(p+R3*U*U),L1_,p*p],-d)]
ix4=(0,1,2,4);T=[[T1[i][j] for j in ix4] for i in ix4]   # (t gamma,gamma,J,1)
be2=(g-U)*(g-U);BASE=['U','b','p','m','s0','s1'];NN=['p','m','s0','s1']
def el(f,x): z=[Po({})]*4;z[f]=x;return z
def grams(case):
    """list of (name, multiplier, basis, kind). basis element (vector of polynomial coefficients on (t gamma,gamma,J,1), power of r). kind: extra power of r.
    The bases leave out all directions that are forced to vanish (facial reduction)."""
    gam=case=='D';lin=[U,b]+([g] if gam else []);quad=[var(q) for q in NN if q!='p']+[lin[i]*lin[j] for i in range(len(lin)) for j in range(i,len(lin)) if (i,j)!=(2,2)]
    e0,e2=(el(0,one),0),(el(2,one),0);L=[(el(3,x),0) for x in lin];E1=[Po({}),one,Po({}),-1*U];ga=(el(1,one),0)
    sq=[(el(f,x),0) for f in (0,2) for x in lin]+([(el(1,U),0),(el(1,b),0)] if case=='A' else [(el(1,U-b),0)]+([(el(1,g),0)] if gam else []))+[(el(3,x),0) for x in quad]+[(el(3,p),1)]
    pp=[e0]+([e2]+L if case=='A' else [([Po({}),Po({}),one,-1*U],0),(el(3,U-b),0)]+L[2:])+[(E1,1)]+([(el(3,g-U),1)] if gam else [])
    full=[e0,ga,e2]+L;ng=[e0,e2]+L
    o=[('sq',one,sq,0),('p',p,pp,0),('pr',p,ng if gam else full,1),('m',m,full if case=='A' else ng,0),('s0',s0,full,0),('s1',s1,ng,0)]
    if gam: o+=[('be',be2,[e0,e2]+L[:2],0),('ber',be2,[e0,ga,e2]+L[:2],1)]
    return o
def entry(z,x,y,k):  # contribution of Gram entry (x,y): (power of r, polynomial)
    q=Po({})
    for i in range(4):
        for j in range(4):
            if x[0][i] and y[0][j]: q=q+T[i][j]*x[0][i]*y[0][j]
    return x[1]+y[1]+k,z*q
def rows(case,L=LL):
    """returns gram list, constant polys by r-power, coefficient polys of v unknowns"""
    if case=='D': gr=grams('D');C=I
    else:
        nm,C,z=dict((x[0],x) for x in L)[case];gr=grams(case);lin=[U,b];gr=gr+[('z',z,[(el(f,one),0) for f in ((0,1,2) if case=='A' else (0,2))]+[(el(3,x),0) for x in lin],0)]
    vs=[]
    for i in range(3):
        for M in mons(BASE):
            if i and M[ix['p']]==0 or i==2 and M[ix['p']]<2: continue
            vs.append((i,M,Po({M:3-i})+flow(M) if case=='D' else Po({M:-1})))
    return gr,C,vs
def solve(cases=('D','A','B'),fixdl=None,verbose=False):
    vs=rows('D')[2];v_={(i,M):cp.Variable() for i,M,_ in vs};dls=[];con=[];X={}
    for c in cases:
        gr,C,vv=rows(c);t={}
        for i in range(3):
            for q,x in C[i].items(): t.setdefault((i,q),[]).append(cp.Constant(x))
        for i,M,P_ in vv:
            for q,x in P_.items(): t.setdefault((i,q),[]).append(x*v_[i,M])
        for nm,z,B,k in gr:
            N=len(B);Y=cp.Variable((N,N),PSD=True);dl=cp.Variable(nonneg=True);dls.append((c,nm,dl));con.append(dl<=.002);X[c,nm]=(Y,dl)
            for i in range(N):
                for j in range(i,N):
                    r,P_=entry(z,B[i],B[j],k)
                    for q,x in P_.items():
                        if x: t.setdefault((r,q),[]).append(-x*((1 if i==j else 2)*Y[i,j]+(dl if i==j else 0)))
        for q,L in t.items(): con.append(cp.sum(cp.hstack(L))==0)
    con+=[cp.norm_inf(cp.hstack(list(v_.values())))<=60]
    pr=cp.Problem(cp.Maximize(sum(x[2] for x in dls)),con);pr.solve(solver='CLARABEL',verbose=verbose)
    print([(a,b,float('%.2g'%x.value)) for a,b,x in dls]);return pr.status,min(float(x.value) for _,_,x in dls),v_,X
if __name__=='__main__':
    import pickle
    s,e,v_,X=solve();print(s,e)
    if e is not None:
        for i in range(3): print(i,{name(M):round(float(x.value),4) for (j,M),x in v_.items() if j==i and abs(x.value)>1e-4})
        pickle.dump((float(e),{k_:float(x.value) for k_,x in v_.items()},{k_:Y.value+float(_.value)*np.eye(Y.shape[0]) for k_,(Y,_) in X.items()}),open('sol4.pkl','wb'))
