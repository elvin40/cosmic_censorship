"""Midpoint convexity test of the library. scan.py N npairs nproc -> res/N_seed.npz : D=second difference statistics per quantity.
Per quantity Q and pair: D=Q1+Q2-2Qm at labels. cv=-min D/max|D|, cc=max D/max|D| (0 = no violation of convexity / concavity); rv=max of -D/(|Q1-Qm|+|Q2-Qm|), rc same with +D; qv=max (Qm-max(Q1,Q2))/(range) quasi-convexity violation, qc for quasi-concavity."""
import sys,os,itertools as it;from flds import *
from multiprocessing import get_context
def cum1(W,X): # int W dX along cones (v), from the center
    d=np.diff(X,axis=1);o=np.zeros_like(X);o[:,1:]=np.cumsum(np.nan_to_num((W[:,1:]+W[:,:-1])/2*d),axis=1);return o
def cum0(W,X): # int W dX along rays (y), from y=0
    d=np.diff(X,axis=0);o=np.zeros_like(X);o[1:]=np.cumsum(np.nan_to_num((W[1:]+W[:-1])/2*d),axis=0);return o
SM={}
def lib(B,s,v):
    """dict name -> array at the subsampled labels s=(I,J)"""
    Q={};I,J=s;r,lam,om,c,M,C,L,Z,K,k=[B[x] for x in ('r','lam','om','c','M','C','L','Z','K','k')];S=lambda X:X[I,J];y=v[I];vv=v[J]
    l={x:np.log(S(B[x])) for x in ('r','lam','om','c','C')};l['M']=np.log(np.where(S(M)>1e-9,S(M),np.nan))
    for p,a,q,e,m,z in it.product((-2,-1,0,1,2),(-1,0,1),(-1,0,1),(-1,0,1),(0,.5,1,2),(0,1)): # monomials; z=1: with g instead of c
        if z and not e: continue
        t=p*l['r']+a*l['lam']+q*l['om']+e*(l['c']-z*l['C'])+(m*l['M'] if m else 0);n='r%g lam%g om%g %s%g M%g'%(p,a,q,'g' if z else 'c',e,m)
        if n=='r0 lam0 om0 c0 M0': continue
        Q[n]=np.exp(t)
        if m in(0,1): Q['log '+n]=t
    f={}
    with np.errstate(all='ignore'):
        lr,ll,lo,lc=[np.log(B[x]) for x in ('r','lam','om','c')]
        ex=lambda p,a,q,e:np.where(np.isfinite(lr)|(p==0),np.exp(np.where(np.isfinite(lr),p*lr,0)+a*ll+np.where(np.isfinite(lo),q*lo,0)+e*np.where(np.isfinite(lc),lc,0)),0)
        for p,a,q,e in it.product((0,1,2),(-1,0,1),(-1,0,1),(-1,0,1)):
            W=ex(p,a,q,e);n='r%d lam%d om%d c%d'%(p,a,q,e);f['Iin '+n]=S(cum1(W,L));f['Iout '+n]=S(cum0(W,Z))
    for n,x in f.items(): Q[n]=x;Q['sqrt '+n]=np.sqrt(np.abs(x));Q['exp- '+n]=np.exp(-x)
    R,la,m,Mm,nu,cc,CC,KK=S(r),S(lam),S(B['mu']),S(M),S(B['nu']),S(c),S(C),S(K);M0=M[0,J];b=la/(1-m);b0=B['b'][0,J];m0=B['mu'][0,J]
    X={'v-r':vv-R-y,'K':KK,'mu':m,'Z':S(Z),'phi':S(B['ph']),'h':S(B['h']),'theta':S(B['th']),'abs theta':abs(S(B['th'])),'K_y':S(k),'r(1-lam)':R*(1-la),'1-lam':1-la,'(1-lam)/lam':1/la-1,'M/v':Mm/vv,'M0-M':M0-Mm,'Kc':-np.log(CC),'Kc-K':-np.log(CC)-KK,'K+Kc':KK-np.log(CC),'b/b0':b/b0,'b0-lam':b0-la,'r(b0-lam)':R*(b0-la),'M0/r':M0/R,'M0 b0/r':M0*b0/R,'eK':1/la,'v-y-r':vv-y-R,'(v-r)^2/v':(vv-R)**2/vv,'log((v-y)/r)':np.log((vv-y)/R),
       'rnu':R*nu,'r^2 om':R*R*(1-m),'r-M':R-Mm,'log(r-M)':np.log(R-Mm),'r^2-M^2':R*R-Mm*Mm,'1/(r-M)':1/(R-Mm),'M/(r-M)':Mm/(R-Mm),'M^2/r':Mm**2/R,'v c-r':vv*cc-R,'area':R*R/2,'mean M/r2':S(cum0(np.nan_to_num(k),np.where(np.isnan(r),0,1)*v[:,None])),
       'U':np.interp(y,v,np.r_[0,np.cumsum((B['C'][1:,-1]+B['C'][:-1,-1])*np.diff(v))]),'sum L+Z':S(L)+S(Z),'L-Z':S(L)-S(Z),'log b0':np.log(b0)}
    with np.errstate(all='ignore'): sm=np.nan_to_num(B['mu'],nan=-1);sm=np.maximum.accumulate(np.maximum.accumulate(sm,0),1);X['sup mu past']=S(sm);X['sup c past']=S(np.maximum.accumulate(np.maximum.accumulate(np.nan_to_num(c,nan=-1),0),1));X['sup nu past']=S(np.maximum.accumulate(np.maximum.accumulate(np.nan_to_num(B['nu'],nan=-1),0),1))
    for t in (-2,-1,-.5,.5,2,3): X['M+%g(M0-M)'%t]=Mm+t*(M0-Mm);X['b(M+%g(M0-M))'%t]=b*(Mm+t*(M0-Mm));X['L+%gZ'%t]=S(L)+t*S(Z);X['K+%gZ'%t]=KK+t*S(Z);X['K+%glog om'%t]=KK+t*np.log(1-m);X['K+%gmu'%t]=KK+t*m;X['K+%gL'%t]=KK+t*S(L);X['r+%gM'%t]=R+t*Mm
    for n,x in X.items():
        Q[n]=x
        Q['sqrt '+n]=np.sqrt(np.where(x>-1e-12,abs(x),np.nan))
    return Q
def labels(N,m=40):
    q=(N-1)//m;I,J=np.meshgrid(np.arange(0,m)*q,np.arange(1,m+1)*q,indexing='ij');o=J>I+q//2;return I[o],J[o]
def job(a):
    N,sd=a;F='res/%d_%d.npz'%a
    if os.path.exists(F): return sd,'done'
    kind,x,f1,f2=pair(sd);v=np.linspace(0,1,N);s=labels(N);h1,h2=f1(v),f2(v);B=[base(v,h) for h in (h1,h2,(h1+h2)/2)]
    if B[0] is None or B[1] is None: return sd,'end point not dispersing'
    if B[2] is None: return sd,'MIDPOINT COLLAPSES'
    A=[lib(b,s,v) for b in B];n=list(A[2]);O=np.zeros((len(n),6),np.float32);W=np.zeros((len(n),2),np.int16)
    for i,k in enumerate(n):
        q1,q2,qm=[A[z][k] for z in range(3)];ok=np.isfinite(q1+q2+qm)
        if ok.sum()<5: O[i]=np.nan;continue
        q1,q2,qm=np.where(ok,(q1,q2,qm),0.);D=q1+q2-2*qm;e=1e-11*(abs(q1)+abs(q2)+abs(qm));D=np.where(abs(D)<e,0,D);s0=abs(D).max()+1e-300;w=abs(q1-qm)+abs(q2-qm)+1e-6*np.abs(qm).max()+1e-300;R=max(np.ptp(q1),np.ptp(q2),1e-300)
        O[i]=(-D.min()/s0,D.max()/s0,(-D/w).max(),(D/w).max(),(qm-np.maximum(q1,q2)).max()/R,(np.minimum(q1,q2)-qm).max()/R);W[i]=D.argmin(),D.argmax()
    np.savez_compressed(F,O=O.astype(np.float16) if 0 else O,W=W,kind=kind,x=np.array(x),mx=[b['mx'] for b in B])
    if not os.path.exists('names_%d.txt'%N): open('names_%d.txt'%N,'w').write('\n'.join(n))
    return sd,kind,x,[round(b['mx'],3) for b in B],len(n)
if __name__=='__main__':
    N,n,m=map(int,sys.argv[1:4]);base(v0[::8],0*v0[::8]+v0[::8]);dn.run(v0,v0)
    with get_context('fork').Pool(m) as p:
        for q in p.imap_unordered(job,[(N,s) for s in range(n)]): print(*q,flush=True)
