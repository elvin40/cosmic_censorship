# Quartic form W4+K2^2/2 = int int P/d^2 Q (IDEAS_ASTRA 2.7) for g piecewise constant on cells e[0]=x0<...<e[n]; g=0 beyond.
# returns I4 (n*n,n*n) with form vec(gg)' I4 vec(gg), and k with K2=k.g^2
import numpy as np
gx,gw=np.polynomial.legendre.leggauss(12);gx=(gx+1)/2;gw=gw/2
q2=(np.array([-1,1])/np.sqrt(3)+1)/2
def mats(a,b,e,x0scale=1.0):
    """a,b arrays (N,). returns P(N,n,n),Q(N,n,n). x0scale multiplies explicit a (1: true form)"""
    n=len(e)-1;lo=np.clip(e[:-1][None],a[:,None],b[:,None]);hi=np.clip(e[1:][None],a[:,None],b[:,None]);l=hi-lo;d=b-a
    P=-l[:,:,None]*l[:,None,:]/d[:,None,None];ii=np.arange(n);P[:,ii,ii]+=l
    # S = int (x^2-a^2) g^2
    S=(hi**3-lo**3)/3-(a**2)[:,None]*l
    # int J^2 , int J over [a,b] : cells plus tail [e_n,b]
    def seg(L,H):   # integrate over [L,H] (N,) with 2pt gauss
        JJ=0;J1=0
        for t in q2:
            x=L+t*(H-L);s=np.clip(x[:,None]-lo,0,l);w=(H-L)/2
            JJ=JJ+w[:,None,None]*s[:,:,None]*s[:,None,:];J1=J1+w[:,None]*s
        return JJ,J1
    A=np.zeros_like(P);B=np.zeros_like(l)
    for k in range(n):
        x,y=seg(lo[:,k],hi[:,k]);A+=x;B+=y
    x,y=seg(np.clip(e[-1],a,b),b);A+=x;B+=y
    U=l/d[:,None]
    gb=((b[:,None]>e[:-1][None])&(b[:,None]<=e[1:][None])).astype(float)
    p=gb-U
    Q=-A-a[:,None,None]*(U[:,:,None]*B[:,None,:]+B[:,:,None]*U[:,None,:])+(b*(b*b-a*a))[:,None,None]*p[:,:,None]*p[:,None,:]
    Q[:,ii,ii]+=S
    return P,Q
def nodes(e,same=False):
    n=len(e)-1;L=np.diff(e);a=[];b=[];w=[]
    G1,G2=[z.ravel() for z in np.meshgrid(gx,gx,indexing='ij')];W=np.outer(gw,gw).ravel()
    for i in range(n):
        s=G1*L[i]
        if same: a.append(e[i]+L[i]*G1*G2);b.append(e[i]+L[i]*G1);w.append(W*L[i]**2*G1)
        for j in range(i+1,n):
            if j>i+1:
                a.append(e[i]+s);b.append(e[j]+G2*L[j]);w.append(W*L[i]*L[j])
            else:
                li,lj=L[i],L[j]; # corner c=e[j]: a=c-li*r, b=c+lj*r*t  and a=c-li*r*t,b=c+lj*r
                a.append(e[j]-li*G1);b.append(e[j]+lj*G1*G2);w.append(W*li*lj*G1)
                a.append(e[j]-li*G1*G2);b.append(e[j]+lj*G1);w.append(W*li*lj*G1)
        aa=e[i]+s;S=e[-1]-aa   # b tail, d=S/t
        a.append(aa);b.append(aa+S/G2);w.append(W*L[i]*S/G2**2)
    return map(np.concatenate,(a,b,w))
def tensor(e):
    e=np.asarray(e,float);n=len(e)-1;I=np.zeros((n*n,n*n));a,b,w=nodes(e)
    for c in range(0,len(a),4000):
        s=slice(c,c+4000);P,Q=mats(a[s],b[s],e);w1=w[s]/(b[s]-a[s])**2
        I+=(P.reshape(len(w1),-1)*w1[:,None]).T@Q.reshape(len(w1),-1)
    k=(e[1:]**2-e[:-1]**2)/2-e[0]*np.diff(e)
    return (I+I.T)/2,k
if __name__=='__main__':
    # check: h=v, g=1/(2x^2): K2=1/24, W4=37/17280
    for n in (12,24,48):
        e=1/np.linspace(1,1/(8*n),n+1)**1.0 ; e=np.geomspace(1,300,n+1)
        g=1/(2*e[:-1]*e[1:]);I,k=tensor(e);v=np.outer(g,g).ravel();K=k@g**2
        print(n,K*24,(v@I@v-K*K/2)*17280/37)
