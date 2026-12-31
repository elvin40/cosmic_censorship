"""Linear test of the class E'_ex. psi_uv = -[L/(v-u)^2 + e/(v-u)^3] psi, psi=0 at u=u0, radiation field phi=delta(u-s).
psi = sum psi_k(u) v^-k, k psi_k' = sum_j V_{k+1-j} psi_j. Kernel of psi_k at u=0 as polynomial in s: order e^0 and e^1."""
from sympy import Rational as Q
def run(l,N=40):
    L=l*(l+1)
    # polynomials in (u,s): dict{(i,j):c}; psi_0=delta(u-s) -> source at u=s gives constant after integration
    p0=[None]*(N+1);p1=[None]*(N+1)
    def integ(P):  # int_s^u
        R={}
        for (i,j),c in P.items():
            R[i+1,j]=R.get((i+1,j),0)+c/(i+1); R[0,i+j+1]=R.get((0,i+j+1),0)-c/(i+1)
        return R
    def add(P,R,c,m):
        for (i,j),d in R.items(): P[i+m,j]=P.get((i+m,j),0)+c*d
    for k in range(1,N+1):
        A={};B={}
        for j in range(1,k):                      # V_n: L*(n-1) u^(n-2) , e*C(n-1,2) u^(n-3)
            n=k+1-j
            if n>=2: add(A,p0[j],Q(L*(n-1)),n-2); add(B,p1[j],Q(L*(n-1)),n-2)
            if n>=3: add(B,p0[j],Q((n-1)*(n-2),2),n-3)
        A=integ(A);B=integ(B); n=k+1               # delta source: int = s^m
        A[0,n-2]=A.get((0,n-2),0)+Q(L*(n-1))
        if n>=3: B[0,n-3]=B.get((0,n-3),0)+Q((n-1)*(n-2),2)
        p0[k]={q:c/k for q,c in A.items() if c};p1[k]={q:c/k for q,c in B.items() if c}
    z0=[k for k in range(1,N+1) if any(i==0 and c for (i,j),c in p0[k].items())]
    c1={k:sum(c for (i,j),c in p1[k].items() if i==0) for k in range(1,N+1)}
    assert all(j==k-2 for k in range(2,N+1) for (i,j),c in p1[k].items() if i==0 and c)
    print('l',l,'e^0 conditions at k =',z0,'| e^1 coefficient of s^(k-2): zero for k in',[k for k in c1 if c1[k]==0],'| values',[str(c1[k]) for k in range(2,14)],flush=True)
for l in range(0,6): run(l)
