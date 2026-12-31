# approximate LDL with short rationals; residual must be diagonally dominant
from fractions import Fraction as Fr
def cert(M,bits=24):
    n=len(M);M=[[Fr(x) for x in r] for r in M];S=1<<bits
    rd=lambda x:Fr(round(x*S),S)
    eps=Fr(1,1<<(bits-6))
    A=[r[:] for r in M]
    for i in range(n): A[i][i]-=eps if any(M[i]) else 0
    D=[];L=[]
    for i in range(n):
        if not any(M[i]): D.append(Fr(0));L.append([Fr(int(i==j)) for j in range(n)]);continue
        d=A[i][i];assert d>0,(i,float(d))
        l=[Fr(0)]*i+[Fr(1)]+[rd(A[i][j]/d) for j in range(i+1,n)];d=rd(d)
        assert d>0
        D.append(d);L.append(l)
        for a in range(i,n):
            for b in range(i,n): A[a][b]=rd(A[a][b]-d*l[a]*l[b])
    R=[[M[i][j]-sum(D[k]*L[k][i]*L[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    for i in range(n): assert sum(abs(R[i][j]) for j in range(n) if j!=i)<=R[i][i],(i,)
    return D,L
