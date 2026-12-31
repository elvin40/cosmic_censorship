# W4 as wedge density: rho = PS/d2 + Eb^2 - Eb G + Eb M + G M - G^2/2 + a^2P^2/d^2 - 2aPJB/d^3  (+ (3/2)lam int E^2)
import numpy as np
from gform import nodes,mats
from parts import minim,val,sym
def forms(A,B,e):
    n=len(e)-1;ii=np.arange(n);f=lambda c:c[:,None,None]
    lo=np.clip(e[:-1][None],A[:,None],B[:,None]);hi=np.clip(e[1:][None],A[:,None],B[:,None]);l=hi-lo;d=B-A
    o=lambda u,v:(u[:,:,None]*v[:,None,:]+v[:,:,None]*u[:,None,:])/2
    dg=lambda c:(lambda Z:(Z.__setitem__((slice(None),ii,ii),c),Z)[1])(np.zeros((len(A),n,n)))
    J=l;Bv=l*(B[:,None]-(lo+hi)/2)
    P,Q=mats(A,B,e);p=((B[:,None]>e[:-1][None])&(B[:,None]<=e[1:][None])).astype(float);gb=p;be=p-l/d[:,None]
    S=dg((hi**3-lo**3)/3-(A**2)[:,None]*l)
    JJ=S-f(A)*(o(J,Bv)*2)/f(d)+f(B*(B*B-A*A))*o(be,be)-Q     # int_a^b J^2
    Eb=dg(np.clip(e[1:][None],B[:,None],None)-np.clip(e[:-1][None],B[:,None],None))
    return dict(P=P,S=S,S1=dg((hi**2-lo**2)/2-A[:,None]*l),G=o(J,J)/f(d),M=JJ/f(d*d),JB=o(J,Bv),BB=o(Bv,Bv),Eb=Eb,Eab=dg(l),p=o(be,be),gg=o(gb,gb),bU=o(be,l/d[:,None]))
def wedge(e,terms,chunk=2500):
    """terms: name->list of (coef(a,b,d),form1,form2)"""
    e=np.asarray(e,float);n=len(e)-1;a,b,w=nodes(e,True);out={k:np.zeros((n*n,n*n)) for k in terms}
    for c in range(0,len(a),chunk):
        A,B=a[c:c+chunk],b[c:c+chunk];F=forms(A,B,e);W=w[c:c+chunk];d=B-A
        for k,L in terms.items():
            for (cf,x,y) in L: out[k]+=(F[x].reshape(len(A),-1)*(W*cf(A,B,d))[:,None]).T@F[y].reshape(len(A),-1)
    return out,(e[1:]**2-e[:-1]**2)/2-e[0]*np.diff(e)
one=lambda a,b,d:1+0*a
T={'PS':[(lambda a,b,d:1/d**2,'P','S')],'EbEb':[(one,'Eb','Eb')],'-EbG':[(lambda a,b,d:-one(a,b,d),'Eb','G')],'EbM':[(one,'Eb','M')],'GM':[(one,'G','M')],
 '-G2/2':[(lambda a,b,d:-.5*one(a,b,d),'G','G')],'a2P2':[(lambda a,b,d:a*a/d**2,'P','P')],'-2aPJB':[(lambda a,b,d:-2*a/d**3,'P','JB')]}
def grid(n=20,r=1.7): return np.concatenate([[0],r**np.arange(n)])/r**(n-5)
if __name__=='__main__':
    from gform import tensor
    e=grid();X,k=wedge(e,T);I,k=tensor(e);n=len(k);g=np.random.default_rng(0).standard_normal(n)*np.exp(-np.arange(n)/4)[::-1]**0/np.sqrt(k);K=k@g**2
    print('check',val(I,g)-K*K/2,sum(val(x,g) for x in X.values()))
    tot=sum(X.values());c,g=minim(tot,k);print('min',c,{q:round(val(x,g)/(k@g**2)**2,3) for q,x in X.items()})
