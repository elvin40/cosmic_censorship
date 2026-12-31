"""As strip.py with e(v-u)^(-3-q), psi1 = sum psi1_k v^(-k-q); exact rationals. For V1 = log(v-u)/(v-u)^3 the kernel at order v^-k (no log) is -dC_k/dq at q=0."""
from fractions import Fraction as Q
def run(l,q,N=30):
    L=l*(l+1); b=[Q(1)]                            # (1-x)^(-3-q)=sum b_m x^m
    for m in range(1,N+2): b.append(b[-1]*(3+q+m-1)/m)
    p0=[None]*(N+1);p1=[None]*(N+1)
    def integ(P):
        R={}
        for (i,j),c in P.items(): R[i+1,j]=R.get((i+1,j),0)+c/(i+1); R[0,i+j+1]=R.get((0,i+j+1),0)-c/(i+1)
        return R
    def add(P,R,c,m):
        for (i,j),d in R.items(): P[i+m,j]=P.get((i+m,j),0)+c*d
    out={}
    for k in range(1,N+1):
        A={};B={};n=k+1
        for j in range(1,k):
            m=k+1-j-2
            if m>=0: add(A,p0[j],Q(L*(m+1)),m); add(B,p1[j],Q(L*(m+1)),m)
            if m>=1: add(B,p0[j],b[m-1],m-1)
        A=integ(A);B=integ(B); A[0,n-2]=A.get((0,n-2),0)+Q(L*(n-1))
        if n>=3: B[0,n-3]=B.get((0,n-3),0)+b[n-3]
        p0[k]={z:c/k for z,c in A.items() if c};p1[k]={z:c/(k+q) for z,c in B.items() if c}
        out[k]=sum((c for (i,j),c in p1[k].items() if i==0),Q(0))
    return out
if __name__=='__main__':
    h=Q(1,10**9)
    for l in range(0,7):
        a,b=run(l,h),run(l,-h); d={k:float((a[k]-b[k])/(2*h)) for k in a}
        print('l',l,'dC_k/dq zero for k in',[k for k in d if abs(d[k])<1e-12],' k=l+2..l+9:',[round(d[k],6) for k in range(l+2,l+10)],flush=True)
