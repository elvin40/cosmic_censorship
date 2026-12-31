"""Axial gravitational perturbations of the smooth S^2xS^2 members (n=2), harmonics (l on the base sphere, j on the internal sphere).
AA: h_{a abar}=S^2 a V_a Vbar_abar (l,j>=1).  D(S^4 Da)=[S^4 l(l+1)/R^2+S^2(j(j+1)-2)]a ; second form with R<->S must give the same rates.
I: l=0,j>=2 ; B: j=0,l>=2 : D(DP/(R^2S^2)) = {(j(j+1)-2)/(R^2S^4), (l(l+1)-2)/(R^4S^2)} P."""
from modes import *
def op(p,k,o,m,lz,c,s,U,shift):      # z=x^m exp(lz), potential U (4D frame, times x^2)
    x,D,I=o; n=len(x); E=np.eye(n); g,gt,V,q=metric(p,k,o); dg=lambda f:np.diag(f)
    B1=s*E+dg(x)@D; lzp=x*(D@lz)+m; T=dg(lzp+s-1)@B1+dg(x)@D@B1
    M=2*B1+dg(lzp)                      # mu * M b = K b
    K=-(c+1)*B1-2*T+dg(1/x)@(dg(gt)@T+dg(x*(D@gt))@B1-dg(g*U))
    w=la.eigvals(np.linalg.solve(M,K))+shift; return w[np.argsort(-w.real)]
def all_sectors(p,k,o,l,j):
    x=o[0]; W=np.exp(2*p/k); L=l*(l+1); J=j*(j+1); lw=2*p/k
    if l and j:
        return op(p,k,o,0,-lw,-1,l+1,L+2*W*x*x*(J-2),0), op(p,k,o,4,lw,-1,l-1,L-2+2*W*x*x*J,0)
    if l==0: return (op(p,k,o,-2,0*x,3,3,2*W*x*x*(J-2),2),)
    return (op(p,k,o,-2,0*x,3,l+2,0*x+L-2,2),)
if __name__=='__main__':
    for cT,Ns in ((-.2176353313,(30,45)),(-12.78852672,(45,64)),(-336.0417595,(64,90)),(-8628.404371,(90,110))):
        for N in Ns:
            p,k,o,d,r=solve(cT,N,1.05); print('member cT',cT,'N',N,'step %.0e'%d)
            for l,j in ((1,1),(1,2),(2,1),(2,2),(3,1),(1,3),(0,2),(0,3),(2,0),(3,0),(4,0)):
                print('  l,j',l,j,*[np.round(w[:3],4) for w in all_sectors(p,k,o,l,j)],flush=True)
