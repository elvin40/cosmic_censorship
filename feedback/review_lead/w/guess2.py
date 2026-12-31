"""smooth coefficients of the evolved field: Chebyshev fit in x on [0,XM] of the ray values (no extrapolated center value), odd harmonics in t"""
from field4 import *; import ext as X
def coeffs(L,r,off,v,XM=1.3,deg=40):
    k=np.interp(v,r,np.arange(1,len(r)+1)); T=[];t=[];C=[]
    for Ts,R,s,l in L:
        rC=np.interp(k-l,np.arange(1,len(R)+1),R); hh=s(R); q=[0,2,5,9]; c0=sum(hh[i]*np.prod([-R[j]/(R[i]-R[j]) for j in q if j!=i]) for i in q); s=CubicSpline(np.r_[0,R],np.r_[c0,hh]); x=np.r_[0,R]/rC; R=np.r_[0,R]; m=x<=XM
        if m.sum()<2.5*deg: break
        th=np.arccos(2*x[m]/XM-1); w=np.sqrt(np.gradient(th)*-1); V=np.cos(np.outer(th,np.arange(deg+1))); C.append(np.linalg.lstsq(V*w[:,None],s(R[m])*w,rcond=1e-9)[0]); T.append(Ts); t.append(-np.log(rC))
    return np.array(T),np.array(t),np.array(C)
if __name__=='__main__':
    a=sys.argv; L,r,x,off=fld(a[1],a[2],float(a[3]),a[4],float(a[5]),float(a[6]),int(a[7]),None,nsn=420); T,t,C=coeffs(L,r,off,float(a[8])); np.savez(a[9],T=T,t=t,C=C,XM=1.3); print(len(T),T[-1],'last coefs',abs(C[:,-3:]).max(),abs(C).max())
