"""Interpolation along the evolution. States on cone y: (h(w),lam(w)), w>=y, of two solutions. Midpoint rule (a,p): lam_m=(mean lam^p)^(1/p) (p=0: geometric), h_m = average of h with weights lam^a. a=p: linear in (h lam^p, lam^p).
E(y)=F(evolution of the midpoint state from cone y), F=K(V,V) or -r(Y,V). E(0)=F(midpoint datum), E(end)=mean of F. Is E nondecreasing in y? Prints the most negative step / total |E(end)-E(0)|."""
from flds import *;import sys
from multiprocessing import get_context
@nb.njit(cache=True,error_model='numpy')
def frm(v,h,K,i0,i1):
    N=len(v);h=h.copy();K=K.copy();a=np.zeros(N);b=np.zeros(N);c=np.zeros(N);e=np.zeros(N);T=np.zeros((4,N))
    for i in range(i0,i1):
        m=cone(v,h,K,i,N,T[0],T[1],T[2],T[3],a,b)
        if not m<.9999: return h*np.nan,K*np.nan
        d=v[i+1]-v[i];hp=h.copy();Kp=K.copy()
        for j in range(i+1,N): hp[j]+=d*b[j];Kp[j]+=d*a[j]
        cone(v,hp,Kp,i+1,N,T[0],T[1],T[2],T[3],c,e)
        for j in range(i+1,N): h[j]+=d*(b[j]+e[j])/2;K[j]+=d*(a[j]+c[j])/2
    return h,K
def mid(s1,s2,a,p):
    l1,l2=np.exp(-s1[1]),np.exp(-s2[1]);K=(s1[1]+s2[1])/2 if p==0 else -np.log((l1**p+l2**p)/2)/p;w=l1**a;u=l2**a;return (w*s1[0]+u*s2[0])/(w+u),K
R=[(0,1),(0,0),(0,-1),(1,1),(.5,.5),(2,2),(-1,-1),(1,0),(1,2),(.5,1),(.5,0),(-.5,0),(-.5,1),(2,1),(-1,1)]
def job(sd):
    N=201;kind,x,f1,f2=pair(sd);v=np.linspace(0,1,N);A=[evo(v,f(v)) for f in (f1,f2)]
    if A[0][1]>.9999 or A[1][1]>.9999: return None
    A=[a[0] for a in A];ys=np.arange(0,N,10);Y=N//2;o=[]
    rm=-(A[0][0][Y,-1]+A[1][0][Y,-1])/2;Km=(A[0][4][-1,-1]+A[1][4][-1,-1])/2
    for a,p in R:
        E=[];F=[]
        for y in ys[:-1]:
            s=[(np.nan_to_num(z[5][y]),np.nan_to_num(z[4][y])) for z in A];h,K=mid(*s,a,p);h1,K1=frm(v,h,K,y,N-1);E.append(K1[-1])
            if y<=Y: l=np.exp(-frm(v,h,K,y,Y)[1][Y:]);F.append(-(l.sum()-l[0]/2-l[-1]/2)*v[1])
        E.append(Km);F.append(rm);E,F=np.array(E),np.array(F);o.append((np.diff(E).min()/abs(E[-1]-E[0]),np.diff(F).min()/abs(F[-1]-F[0])))
    return sd,kind,x,np.array(o)
if __name__=='__main__':
    with get_context('fork').Pool(4) as P: r=[q for q in P.imap(job,range(int(sys.argv[1]))) if q]
    O=np.array([q[3] for q in r]);print(len(r),'pairs')
    for i,z in enumerate(R):
        for c,t in ((0,'K(V,V)'),(1,'-r(.5,1)')): w=O[:,i,c];print('rule a %g p %g %-9s worst step/total %.3f, pairs with step < -1e-3: %d, seed %d'%(*z,t,w.min(),(w<-1e-3).sum(),r[int(w.argmin())][0]),end=' | ' if c==0 else '\n')
