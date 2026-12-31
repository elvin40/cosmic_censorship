"""Running increase P and decrease M of the s-derivative of the rate K_y along each ray. Scheme of ../review_scan/dn.py, with exact derivative of the discrete scheme.
d(v,h0,h1): h1 = direction (h1=h0: s d/ds). fin(v,H,w): finite combination sum_m w_m rate[H_m] (w=(-1,1): two amplitudes; w=(1,-2,1): midpoint gap)."""
import sys,os
D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../pairing',D+'/../review_scan',D+'/../scan']
import numpy as np,numba as nb,dn
@nb.njit(cache=True,error_model='numpy')
def rhs(v,h,a,K,k,i,N,kd,kp,F,Fp,X):
    # lower-case a,k: derivatives of h,K. kp = kp_clock+kp_radius+kp_energy = X[0]+X[1]+X[2]; X[3]=r, X[4]=mu, X[5]=Q/r
    ec=np.exp(-K[i]);lp=ec;l1p=-k[i]*ec;r=0.;r1=0.;I=0.;I1=0.;L=0.;L1=0.;Q=0.;Q1=0.;qp=0.;q1p=0.;tp=0.;t1p=0.;gp=1.;J=0.;mm=0.;kd[i]=0.;kp[i]=0.;F[i]=0.;Fp[i]=0.
    for z in range(6): X[z,i]=0.
    for j in range(i+1,N):
        d=v[j]-v[j-1];l=np.exp(-K[j]);l1=-k[j]*l;dr=d*(l+lp)/2;dr1=d*(l1+l1p)/2;r+=dr;r1+=dr1;s=h[j]+h[j-1];s1=a[j]+a[j-1];I+=dr*s/2;I1+=(dr1*s+dr*s1)/2
        t=h[j]-I/r;t1=a[j]-I1/r+I*r1/(r*r);q=t*t/r;q1=2*t*t1/r-q*r1/r;L+=dr*(q+qp)/2;L1+=(dr1*(q+qp)+dr*(q1+q1p))/2;g=np.exp(L);J+=dr*(g+gp)/2;m=1-J/r/g
        T=t*t*g;T1=(2*t*t1+t*t*L1)*g;Q+=dr*(T+tp)/2;Q1+=(dr1*(T+tp)+dr*(T1+t1p))/2
        if not m<=mm: mm=m
        c=ec/(r*r);kd[j]=c*Q;X[0,j]=-k[i]*kd[j];X[1,j]=-2*r1/r*kd[j];X[2,j]=c*Q1;kp[j]=X[0,j]+X[1,j]+X[2,j];F[j]=kd[j]*t;Fp[j]=kp[j]*t+kd[j]*t1;X[3,j]=r;X[4,j]=m;X[5,j]=Q/r
        lp=l;l1p=l1;qp=q;q1p=q1;tp=T;t1p=T1;gp=g
    return mm
@nb.njit(cache=True,error_model='numpy')
def d(v,h0,h1,full=False,muth=.995):
    """returns code, K arrival, kappa arrival, A[:,ray], S; A rows: 0 max M/P,1 y index,2 P,3 M there,4 lowest kappa/P seen,5 max drop M_drop/max kappa,6 total M/P at arrival,
    7 max of neg/(k kappa),8 y index,9 max of neg*r/(kappa ec sqrt(Q/r)),10 y index,11 y where M is half its final value (index),12 r/v,13 mu,14 K at the argmax of row 0, 15 max M/(P K), 16 max M/(P(1-exp(-K)))
    17-22: sums over y of negative rate where neg: clock,radius,energy parts (signed), M; 21: sup neg part / (clock part abs), 22: first y index with a decrease, 23: min over y of kappa/K at fixed labels (K>1e-10), 24: min over y of kappa/(2(exp(K)-1)) (K>1e-6)
    S (full): fields [k,k',clock,radius,energy,r,mu,K,kappa] on all cones"""
    N=len(v);h=h0.copy();a=h1.copy();K=np.zeros(N);k=np.zeros(N);W=np.zeros((12,N));X=np.zeros((6,N));Y=np.zeros((6,N));A=np.zeros((25,N));A[4]=1;A[22]=-1;A[23]=1e9;A[24]=1e9;P=np.zeros(N);M=np.zeros(N);top=np.zeros(N);Kc=np.zeros(N);kc=np.zeros(N)
    S=np.zeros((9,N if full else 1,N if full else 1));Mh=np.zeros((N,N)) 
    for i in range(N-1):
        mu=rhs(v,h,a,K,k,i,N,W[0],W[1],W[2],W[3],X)
        if not mu<muth: return 1+i,Kc,kc,A,S
        dy=v[i+1]-v[i]
        if full: S[0,i]=W[0];S[1,i]=W[1];S[2:5,i]=X[:3];S[5,i]=X[3];S[6,i]=X[4];S[7,i]=K;S[8,i]=k
        for j in range(i,N): W[8,j]=h[j]+dy*W[2,j];W[9,j]=a[j]+dy*W[3,j];W[10,j]=K[j]+dy*W[0,j];W[11,j]=k[j]+dy*W[1,j]
        rhs(v,W[8],W[9],W[10],W[11],i+1,N,W[4],W[5],W[6],W[7],Y)
        ec=np.exp(-K[i])
        for j in range(i+1,N):
            dk=dy*(W[1,j]+W[5,j])/2
            if W[1,j]<0:
                q=-W[1,j]/(W[0,j]*k[j]);A8=-W[1,j]*X[3,j]/(k[j]*ec*np.sqrt(X[5,j]))
                if k[j]>0 and W[0,j]>0:
                    if q>A[7,j]: A[7,j]=q;A[8,j]=i
                    if A8>A[9,j]: A[9,j]=A8;A[10,j]=i
                    c=-X[0,j]
                    if c>0: A[21,j]=max(A[21,j],-W[1,j]/c)
                if A[22,j]<0: A[22,j]=i
            h[j]+=dy*(W[2,j]+W[6,j])/2;a[j]+=dy*(W[3,j]+W[7,j])/2;K[j]+=dy*(W[0,j]+W[4,j])/2;k[j]+=dk
            if dk<0:
                M[j]-=dk
                for z in range(3): A[17+z,j]+=dy*(X[z,j]+Y[z,j])/2
            else: P[j]+=dk
            Mh[i,j]=M[j]
            if K[j]>1e-10: A[23,j]=min(A[23,j],k[j]/K[j])
            if K[j]>1e-6: A[24,j]=min(A[24,j],k[j]/(2*np.expm1(K[j])))
            if P[j]>0:
                x=M[j]/P[j]
                if x>A[0,j]: A[0,j]=x;A[1,j]=i;A[2,j]=P[j];A[3,j]=M[j];A[12,j]=X[3,j]/v[j];A[13,j]=X[4,j];A[14,j]=K[j]
                A[15,j]=max(A[15,j],x/K[j]);A[16,j]=max(A[16,j],x/-np.expm1(-K[j]));A[4,j]=min(A[4,j],k[j]/P[j])
            elif dk<0: A[0,j]=1e9
            if k[j]>top[j]: top[j]=k[j]
            elif top[j]>0: A[5,j]=max(A[5,j],1-k[j]/top[j])
        Kc[i+1]=K[i+1];kc[i+1]=k[i+1];j=i+1
        if P[j]>0: A[6,j]=M[j]/P[j]
        A[20,j]=M[j]
        q=0
        while q<i and Mh[q,j]<M[j]/2: q+=1
        A[11,j]=q
    return 0,Kc,kc,A,S
@nb.njit(cache=True,error_model='numpy')
def fin(v,H,w,muth=.995):
    """max over y of M/P per ray for the finite combination; returns code, final combination of K, rho, y index, minimum over y of (P-M)/P, fraction of pairs with decrease"""
    n,N=H.shape;h=H.copy();K=np.zeros((n,N));o=np.zeros(3);k1=np.zeros((n,N));f1=np.zeros((n,N));k2=np.zeros((n,N));f2=np.zeros((n,N));P=np.zeros(N);M=np.zeros(N);rho=np.zeros(N);iy=np.zeros(N);C=np.zeros(N);neg=0
    for i in range(N-1):
        d=v[i+1]-v[i]
        for m in range(n):
            dn.rhs(v,h[m],K[m],i,N,k1[m],f1[m],o)
            if not o[0]<muth: return 1,C,rho,iy,0.
            dn.rhs(v,h[m]+d*f1[m],K[m]+d*k1[m],i+1,N,k2[m],f2[m],o)
        for j in range(i+1,N):
            x=0.
            for m in range(n): e=d*(k1[m,j]+k2[m,j])/2;x+=w[m]*e;K[m,j]+=e;h[m,j]+=d*(f1[m,j]+f2[m,j])/2
            if x<0: M[j]-=x;neg+=1
            else: P[j]+=x
            if P[j]>0 and M[j]/P[j]>rho[j]: rho[j]=M[j]/P[j];iy[j]=i
        C[i+1]=P[i+1]-M[i+1]
    return 0,C,rho,iy,neg/(N*(N-1)/2)
def thr(v,h,tol=1e-12):
    f=lambda x:dn.run(v,x*h)[0]!=0
    lo=0.;hi=1/np.abs(h).max()
    while not f(hi): lo=hi;hi*=1.5
    if lo==0:
        lo=hi
        while f(lo): hi=lo;lo/=1.5
    while hi-lo>tol*hi:
        m=(lo+hi)/2
        if m in(lo,hi): break
        if f(m): hi=m
        else: lo=m
    return lo
def summ(v,h,h1=None,j0=None):
    """summary at the ray with the largest ratio; rays below index N/25 are left out (few cells)"""
    c,K,k,A,_=d(v,h,h if h1 is None else h1);N=len(v)
    if c: return None
    J=np.arange(j0 or N//25,N);A=A[:,J];q=int(np.argmax(A[0]));j=J[q];z=lambda r:float(A[r].max())
    n3=A[17:20].sum(1)/max(A[20].sum(),1e-300)
    return dict(rho=float(A[0,q]),kK=float(A[23].min()),v=float(v[j]),y=float(v[int(A[1,q])]),cells=int(j-A[1,q]),r_v=float(A[12,q]),mu=float(A[13,q]),Kthere=float(A[14,q]),Kc=float(K[j]),Kmax=float(K.max()),PK=z(15),PW=z(16),drop=z(5),minorder=float(A[4].min()),kmin=float(k[J].min()),endrho=z(6),
      gron=z(7),gron_v=float(v[J[int(np.argmax(A[7]))]]),gron2=z(9),clockfrac=z(21),parts=[float(x) for x in n3],
      ymed=float((v[A[11].astype(int)]/v[J])[A[20]>0].min()) if (A[20]>0).any() else None,yfirst=float(np.min(v[A[22].astype(int)][A[22]>=0]/v[J][A[22]>=0])) if (A[22]>=0).any() else None)
if __name__=='__main__':
    v=np.linspace(0,3,401)
    for h0 in (v*np.exp(-((v-1.2)/.35)**2),np.exp(-((v-1.0)/.3)**2)-.7*np.exp(-((v-2.0)/.25)**2)):
        s=thr(v,h0);h=.98*s*h0;c,K,k,A,_=d(v,h,h);e=1e-5;p,m=[dn.run(v,h*(1+x))[2] for x in (e,-e)];print('threshold',s,'K',np.abs(K-dn.run(v,h)[2]).max(),'dK error',np.abs(k-(p-m)/2/e).max(),'of',k.max())
        r=fin(v,np.array([h*(1-e),h*(1+e)]),np.array([-1.,1.]));print('rho exact derivative %.6f, difference quotient %.6f'%(A[0,16:].max(),r[2][16:].max()));assert abs(A[0,16:].max()-r[2][16:].max())<1e-3
        for a,b in ((.6,.8),(.9,.95),(.98,.995)): r=fin(v,np.array([a*s*h0,b*s*h0]),np.array([-1.,1.]));print(a,b,'rho %.2e'%r[2][16:].max(),'all rays %.2e'%r[2].max(),'frac %.3f'%r[4])
        print(summ(v,h))
