"""Which functions theta admit a perturbation h of Kasner with dW = theta *W up to a frame rotation?
Taylor coefficients at t=1,x=0 mod a prime; unknowns h (degree m+2), rotation a (degree m), theta (degree m).
Equation dRiem_abcd[h] = theta (*R)_abcd + sum over slots A_s^e R_e.. , A = h/2 + a (index moved with g). Ricci=0 follows from the trace."""
import sys, itertools, numpy as np
P=2147483629 # prime < 2^31
R=range(4)
def inv(a): return pow(int(a)%P,P-2,P)
def powser(num,den,n):
    """(1+s)^(num/den)"""
    q=num*inv(den)%P; c=[1]
    for k in range(1,n+1): c.append(c[-1]*((q-k+1)%P)%P*inv(k)%P)
    return c
def run(p,den,m,const=False,ret=False):
    n=m+2; mons=[a for a in itertools.product(range(n+1),repeat=4) if sum(a)<=n]
    pw=lambda num: powser(num,den,n+2)
    g=[[P-1]+[0]*(n+2)]+[pw(2*q) for q in p]; gi=[[P-1]+[0]*(n+2)]+[pw(-2*q) for q in p]
    dt=lambda c:[(k+1)*c[k+1]%P for k in range(len(c)-1)]
    dg=[dt(c) for c in g]
    mul=lambda A,B:[sum(A[i]*B[k-i] for i in range(k+1) if i<len(A) and k-i<len(B))%P for k in range(m+1)] # truncated at m
    # lower Christoffels G[e][a][b] as t-series
    G={}
    h2=inv(2)
    for i in (1,2,3):
        G[0,i,i]=[(P-h2*v)%P for v in dg[i]]; G[i,0,i]=G[i,i,0]=[h2*v%P for v in dg[i]]
    # background R_abcd (lower): ddg part + g^ee(G_e,bc G_e,ad - G_e,bd G_e,ac)
    def Rb(a,b,c,d):
        o=[0]*(m+1)
        def dd(i,j,k,l):
            if i==0 and j==0 and k==l and k: return dt(dg[k])
        for s,(i,j,k,l) in((1,(b,c,a,d)),(1,(a,d,b,c)),(-1,(a,c,b,d)),(-1,(b,d,a,c))):
            q=dd(i,j,k,l)
            if q: o=[(o[k_]+s*h2*q[k_])%P for k_ in range(m+1)]
        for e in R:
            for s,k1,k2 in((1,(e,b,c),(e,a,d)),(-1,(e,b,d),(e,a,c))):
                if k1 in G and k2 in G:
                    q=mul(gi[e],mul(G[k1],G[k2])); o=[(x+s*y)%P for x,y in zip(o,q)]
        return o
    Rm={k:Rb(*k) for k in itertools.product(R,repeat=4)}; Rm={k:v for k,v in Rm.items() if any(v)}
    vol=pw(sum(p))
    lc=lambda q: 0 if len(set(q))<4 else (-1)**sum(q[a]>q[b] for a in R for b in range(a+1,4))
    st={}
    for a,b,c,d in itertools.product(R,repeat=4):
        o=[0]*(m+1)
        for e,f in itertools.product(R,repeat=2):
            l=lc((a,b,e,f))
            if l and (e,f,c,d) in Rm:
                q=mul(vol,mul(mul(gi[e],gi[f]),Rm[e,f,c,d])); o=[(x+l*h2*y)%P for x,y in zip(o,q)]
        if any(o): st[a,b,c,d]=o
    pairs=[(a,b) for a in R for b in R if a<b]; comps=[(A,B) for i,A in enumerate(pairs) for B in pairs[i:]]
    em={q:i for i,q in enumerate([a for a in mons if sum(a)<=m])}; ne=len(em); rows=len(comps)*ne
    cols=[]
    def addto(col,ci,ser,mon,s):
        # ser(t) * monomial
        for k,v in enumerate(ser):
            if v:
                q=(mon[0]+k,)+mon[1:]
                if sum(q)<=m: j=ci*ne+em[q]; col[j]=(col.get(j,0)+s*v)%P
    def D(mon,i):
        if mon is None or mon[1][i]==0: return None
        c,q=mon; return (c*q[i]%P,tuple(q[k]-(k==i) for k in R))
    one=[1]
    def emit(theta=None,h=None,a=None):
        col={}
        for ci,((A0,A1),(B0,B1)) in enumerate(comps):
            idx=(A0,A1,B0,B1)
            if theta is not None:
                if idx in st: addto(col,ci,st[idx],theta,P-1)
                continue
            if h: (i,j),mon=h; H=lambda k,l:(1,mon) if (min(k,l),max(k,l))==(i,j) else None
            else: (i,j),mon=a
            # frame terms: - A_s^e R(..e..), A_{s e} = h_se/2 or a_se antisym; A_s^e = A_se g^ee
            for s in R:
                q=idx[s]
                for e in R:
                    if h: cf=h2 if (min(q,e),max(q,e))==(i,j) else 0
                    else: cf=1 if (q,e)==(i,j) else P-1 if (q,e)==(j,i) else 0
                    if cf:
                        k=idx[:s]+(e,)+idx[s+1:]
                        if k in Rm: addto(col,ci,mul(gi[e],Rm[k]),mon,P-cf)
            if h:
                aa,b,c,d=idx
                for s,(i1,j1,k1,l1) in((1,(b,c,aa,d)),(1,(aa,d,b,c)),(-1,(aa,c,b,d)),(-1,(b,d,aa,c))):
                    q=D(D(H(k1,l1),i1),j1)
                    if q: addto(col,ci,one,q[1],s*h2*q[0]%P)
                def Gl(e,k,l): # linearised lower Christoffel
                    o=[]
                    for s,t_ in((1,D(H(e,k),l)),(1,D(H(e,l),k)),(-1,D(H(k,l),e))):
                        if t_: o.append((s*h2*t_[0]%P,t_[1]))
                    return o
                for s,(k1,k2) in((1,((b,c),(aa,d))),(-1,((b,d),(aa,c)))):
                    for e in R:
                        for u,w in((k1,k2),(k2,k1)):
                            if (e,)+w in G:
                                S=mul(gi[e],G[(e,)+w])
                                for cc,q in Gl(e,*u): addto(col,ci,S,q,s*cc%P)
                    # variation of inverse metric: -g^ee g^ff h_ef
                    for e in R:
                        for f in R:
                            if (min(e,f),max(e,f))==(i,j) and (e,)+k1 in G and (f,)+k2 in G:
                                addto(col,ci,mul(mul(gi[e],gi[f]),mul(G[(e,)+k1],G[(f,)+k2])),mon,-s%P)
        return col
    sym=[(a,b) for a in R for b in R if a<=b]
    for ij in sym:
        for mon in mons: cols.append(emit(h=(ij,mon)))
    for ij in pairs:
        for mon in em: cols.append(emit(a=(ij,mon)))
    nh=len(cols); th=sorted(em,key=lambda q:(-sum(q),q)); 
    if const: th=[(0,0,0,0)]
    for mon in th: cols.append(emit(theta=mon))
    # row-reduce transposed problem: find theta-combinations in image of (h,a) columns
    M=np.zeros((len(cols),rows),dtype=np.int64)
    for i,c in enumerate(cols):
        for j,v in c.items(): M[i,j]=v%P
    # eliminate columns using h,a rows only
    U=M[:nh].copy(); T=M[nh:].copy(); r=0
    for j in range(rows):
        nz=np.nonzero(U[r:,j])[0]
        if len(nz)==0: continue
        k=r+nz[0]; 
        if k!=r: U[[r,k]]=U[[k,r]]
        U[r]=U[r]*inv(U[r,j])%P
        idx=r+1+np.nonzero(U[r+1:,j])[0]
        if len(idx): U[idx]=(U[idx]-U[idx,j][:,None]*U[r][None,:]%P)%P
        idx=np.nonzero(T[:,j])[0]
        if len(idx): T[idx]=(T[idx]-T[idx,j][:,None]*U[r][None,:]%P)%P
        r+=1
        if r==nh: break
    # left null space of T: admissible theta jets. augmented elimination
    k=T.shape[0]; A=np.concatenate([T,np.eye(k,dtype=np.int64)],1); r2=0
    for j in range(rows):
        nz=np.nonzero(A[r2:,j])[0]
        if len(nz)==0: continue
        q=r2+nz[0]; A[[r2,q]]=A[[q,r2]]; A[r2]=A[r2]*inv(A[r2,j])%P
        ix=r2+1+np.nonzero(A[r2+1:,j])[0]
        if len(ix): A[ix]=(A[ix]-A[ix,j][:,None]*A[r2][None,:]%P)%P
        r2+=1
        if r2==k: break
    N=A[r2:,rows:]
    if ret: return th,N
    out={'equations':rows,'unknowns':len(cols),'admissible theta jets':k-r2}
    if not const:
        for dmax in (0,1,2):
            sel=[i for i,q in enumerate(th) if sum(q)<=dmax]; Q=N[:,sel].copy(); rk=0
            for j in range(Q.shape[1]):
                nz=np.nonzero(Q[rk:,j])[0]
                if len(nz)==0: continue
                q=rk+nz[0]; Q[[rk,q]]=Q[[q,rk]]; Q[rk]=Q[rk]*inv(Q[rk,j])%P
                for i in range(rk+1,Q.shape[0]):
                    if Q[i,j]: Q[i]=(Q[i]-Q[i,j]*Q[rk])%P
                rk+=1
                if rk==Q.shape[0]: break
            out['rank of theta jets to degree %d'%dmax]=rk
        # constant theta: is the pure vector allowed?
        i0=th.index((0,0,0,0)); out['constant theta allowed']=bool(not T[i0].any())
    else: out['constant theta allowed']=k-r2>0
    return out
def rates(p,den,m,cands):
    # eigenvalues w of K=t d_t+sum c_i x_i d_i on the space of theta (jets to degree m -> m-1); rate = -w
    th,N=run(p,den,m,ret=True); ix={q:i for i,q in enumerate(th)}; low=[q for q in th if sum(q)<m]
    c=[(den-q)*inv(den)%P for q in p]
    def Kq(v):
        o={}
        for q,i in ix.items():
            a=int(v[i])
            if not a: continue
            for tgt,co in(((q[0]-1,)+q[1:],q[0]),(q,(q[0]+sum(c[k]*q[k+1] for k in range(3)))%P)):
                if co and tgt in ix: o[tgt]=(o.get(tgt,0)+a*co)%P
        return [o.get(q,0) for q in low]
    A=[[int(v[ix[q]]) for q in low] for v in N]; K=[Kq(v) for v in N]; res=[]
    def rank(M):
        M=[r[:] for r in M]; r=0
        for j in range(len(M[0])):
            k=next((i for i in range(r,len(M)) if M[i][j]),None)
            if k is None: continue
            M[r],M[k]=M[k],M[r]; iv=inv(M[r][j]); M[r]=[a*iv%P for a in M[r]]
            for i in range(r+1,len(M)):
                if M[i][j]: f=M[i][j]; M[i]=[(a-f*b)%P for a,b in zip(M[i],M[r])]
            r+=1
            if r==len(M): break
        return r
    n=rank(A)
    for w in cands:
        W=w[0]*inv(w[1])%P; k=n-rank([[(b-W*a)%P for a,b in zip(x,y)] for x,y in zip(A,K)])
        if k: res.append(('rate %d/%d'%(-w[0],w[1]),'multiplicity',k))
    return n,res
if __name__=='__main__':
    for p,den in(((-1,2,2),3),((-2,3,6),7),((-3,4,12),13)):
        for m in range(0,int(sys.argv[1])+1): print((p,den),'order',m,run(p,den,m),flush=True)
    for p,den in(((-1,2,2),3),((2,2,-1),3)): print('rates',p,rates(p,den,4,[(k,3) for k in range(-20,21)]),flush=True)
