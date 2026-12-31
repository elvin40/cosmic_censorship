"""Part 1: E(y)=-r(Y,V) or -lam(V,V) for the midpoint state in the chart (rphi,r) [rule a=1,p=1] and a=.5, a=0, many targets (Y,V), many pairs.  Worst step relative to the total |E(end)-E(0)| of that target.
Part 2: joint concavity of r(Y,V), lam(V,V) in ARBITRARY initial cone states (psi_v, r_v)."""
from interp import *
def r_of(v,K,y): l=np.exp(-K[y:]);return np.r_[0,np.cumsum((l[1:]+l[:-1])/2*np.diff(v[y:]))]
def job1(a):
    sd,N,al=a;kind,x,f1,f2=pair(sd);v=np.linspace(0,1,N);A=[evo(v,f(v)) for f in (f1,f2)]
    if A[0][1]>.9999 or A[1][1]>.9999: return None
    A=[z[0] for z in A];q=(N-1)//20;ys=np.arange(0,N,q);T=[(Y,V) for Y in (4,8,12,16) for V in (8,12,16,20) if V>Y];E={t:[] for t in T};EL=[]
    for y in ys[:-1]:
        s=[(np.nan_to_num(z[5][y]),np.nan_to_num(z[4][y])) for z in A];h,K=mid(*s,al,1);pos=y
        for Y in (4,8,12,16,20):
            if Y*q<y: continue
            h,K=frm(v,h,K,pos,Y*q);pos=Y*q
            if Y<20:
                rr=r_of(v,K,Y*q)
                for V in (8,12,16,20):
                    if V>Y: E[Y,V].append(-rr[(V-Y)*q])
        EL.append(-np.exp(-K[-1]))
    D=[]
    for t in T:
        e=np.array(E[t]);d=np.diff(e);D.append((d.min()/max(abs(e[-1]-e[0]),1e-9),(e[-1]-e[0])))
    EL.append(-(np.exp(-A[0][4][-1,-1])+np.exp(-A[1][4][-1,-1]))/2);d=np.diff(EL);D.append((d.min()/max(abs(EL[-1]-EL[0]),1e-9),EL[-1]-EL[0]));return sd,kind,x,D
def job2(sd):
    N=201;g=np.random.default_rng(sd);v=np.linspace(0,1,N);S=[]
    sc=g.choice([.1,.5,1.])
    for _ in '12':
        l=np.exp(sc*sum(g.normal()*np.cos(np.pi*k*v+g.uniform(0,6))/k for k in range(1,5)));r=np.r_[0,np.cumsum((l[1:]+l[:-1])/2*np.diff(v))];h=rnd(g)(r/r[-1]);x=g.choice([.3,.8,.95]);a=.02/np.abs(h).max()
        while np.isfinite(frm(v,a*h,-np.log(l),0,N-1)[0][-1]): a*=1.1
        S.append((a/1.1*x*h,-np.log(l)))
    if sd%2: S[1]=(S[0][0]+.05*S[1][0],S[0][1]+.05*(S[1][1]-S[0][1]))
    S.append(mid(S[0],S[1],1,1));o=[]
    for Y in (10,50,100,150):
        R=[r_of(v,frm(v,*s,0,Y)[1],Y) for s in S];D=2*R[2]-R[0]-R[1];w=abs(R[0]-R[2])+abs(R[1]-R[2])+1e-12;o.append((D/w)[5:].min())
    L=[np.exp(-frm(v,*s,0,N-1)[1][-1]) for s in S];o.append((2*L[2]-L[0]-L[1])/(abs(L[0]-L[2])+abs(L[1]-L[2])+1e-12));return o
if __name__=='__main__':
    n=int(sys.argv[1])
    with get_context('fork').Pool(4) as P:
        for N,al in ((201,1.),(401,1.),(201,.5),(201,0.)):
            r=[q for q in P.imap(job1,[(s,N,al) for s in range(n)]) if q];W=np.array([q[3] for q in r]);w=W[:,:,0];i=np.unravel_index(np.argmin(w[:,:-1]),w[:,:-1].shape);print('chart a=%g N %d pairs %d targets %d: r: worst step/total %.2e (seed %d target %d total %.1e), pairs with step<-1e-3: %d; smallest total %.1e | lam(V,V): worst %.2e (seed %d), pairs below -1e-3: %d'%(al,N,len(r),w.shape[1]-1,w[:,:-1].min(),r[i[0]][0],i[1],W[i[0],i[1],1],(w[:,:-1].min(1)<-1e-3).sum(),W[:,:-1,1].min(),w[:,-1].min(),r[int(w[:,-1].argmin())][0],(w[:,-1]<-1e-3).sum()),flush=True)
        O=np.array(P.map(job2,range(2*n)));print('arbitrary cone states, min (2 r_m - r_1 - r_2)/increment (negative = violation) at Y=.05,.25,.5,.75 and lam(V,V):',np.nanmin(O,0),'number of violations',(O<-1e-3).sum(0),'of',len(O))
