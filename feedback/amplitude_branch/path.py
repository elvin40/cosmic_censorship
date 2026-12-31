"""Real path eps in [0,1]: leading multipliers; branch of phi continued by eigenvector overlap with step halving; Kato slope from left/right eigenvectors through b(psi,psi*) = l(Bk psi);
pointwise range of the slope integrand over the period; mass response q; gap to the rest of the spectrum. usage path.py NAME M NE K EPS NEPS"""
from common import *
a=sys.argv; s=BG(a[1],int(a[2]),int(a[3]),int(a[4]),float(a[5])); n=int(a[6]); m=s.m; q=np.array([s.Q(i) for i in range(m+1)]); cache={}
def spec(e):
    e=round(e,9)
    if e not in cache:
        while len(cache)>1: cache.pop(next(iter(cache)))
        E,M=s.maps(e); w,R=np.linalg.eig((M-M[0])[1:,1:]); o=np.argsort(-abs(w)); cache[e]=(E,(M-M[0])[1:,1:],w[o],R[:,o])
    return cache[e]
def pick(e,l,v):                                                       # eigenvalue with largest overlap l(R)/|R|, l=left vector of the previous step
    E,Q,w,R=spec(e); c=abs(l@R)/np.linalg.norm(R,axis=0); j=int(c.argmax()); return j,np.sort(c)[-2]/c[j]
def left(Q,z): u,sv,_=np.linalg.svd(Q-z*np.eye(len(Q))); return u[:,-1].conj(),sv[-1],sv[-2]
print(a[1:],'nx',s.nx,'H %.5f kappa %.4f 1-kappa %.4f residual %.0e'%(s.H,s.kap,1-s.kap,abs(np.einsum('ijk,ik->ij',s.L0,s.hs)-s.f).max()),flush=True)
s.maps(0.); del s.L,s.L0; cache.clear()
E,Q,w,R=spec(0.); j=int(np.argmin(abs(w-s.sg))); l,_,_=left(Q,w[j]); e=0.; tab=[]
for T in np.linspace(0,1,n+1):
    while e<T-1e-12:
        st=T-e
        while True:
            j,r=pick(e+st,l,None)
            if r<.5 or st<2e-4: break
            st/=2
        if r>=.5: print('   warning: overlap ratio %.2f at eps %.5f'%(r,e+st))
        e+=st; E,Q,w,R=spec(e); l,_,_=left(Q,w[j])
    E,Q,w,R=spec(e); z=w[j]; l,s1,s2=left(Q,z); lam=np.log(abs(z))/s.H; real=abs(z.imag)<1e-7*abs(z); line='eps %.3f rate %+.4f (%s)'%(e,lam,'real, sign %+d, no. %d'%(np.sign(z.real),j+1) if real else 'COMPLEX')
    if real:
        v=np.r_[0,R[:,j].real]; lf=np.zeros((m+1,s.nx)); lr=l.real; lf[m]=np.r_[-lr.sum(),lr]
        for i in range(m-1,-1,-1): lf[i]=lf[i+1]@E[i]
        qs=[];num=[];den=[]
        for i in range(m+1):
            qs.append(q[i]@v*np.exp(-lam*s.ts[i])); num.append(lf[i]@s.Bk[i]@v); den.append(lf[i]@v); v=E[i]@v if i<m else v
        qs=np.array(qs); qs/=qs[abs(qs).argmax()]; num=np.array(num)/np.array(den); ph=lam*s.H; gap=np.sort(abs(np.log(np.delete(w,j)/z+0j))/s.H)[0]
        line+=' slope %.3f integrand [%.2f,%.2f] min q %.3f gap %.3f'%(np.trapezoid(num,s.ts)/s.H,num.min(),num.max(),qs.min(),gap)
    print(line,'|',fmt(w[:7],s.H),flush=True)
print(rss())
