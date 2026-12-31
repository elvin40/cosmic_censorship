"""Certificates (floating point search) for the scalar and axial equations; verified by axver.py. Direct sparse Clarabel model. Coordinates z=T(e/sqrt s,y1,y2,z3/sqrt s); margins relative to the diagonal of a reference solution.
mode uni: all L>=L0 (four levels = Taylor coefficients in L at L0); one: only L=L0. usage: axcert.py uni|one L0 kap ncell out.npz p0 NS nh dw"""
import guard, sys, os, time, pickle
from sdp1 import qfun
from base import *
import clarabel, scipy.sparse as ss
E4=lambda i,j:(np.outer(np.eye(4)[i],np.eye(4)[j])+np.outer(np.eye(4)[j],np.eye(4)[i]))/2
IX=[(i,j) for i in range(3) for j in range(i,3)]; DD=np.array([[-3,1,0,0],[0,-2,1,0],[0,0,-1,1]],float); B3=[E4(*p) for p in IX]; NB=[(lambda X:X+X.T)(b[:,:3]@DD) for b in B3]
FREE=[(0,i,1) for i in range(6)]+[(1,i,1) for i in (0,1,3)]+[(2,0,2)]; BIN=np.array([[1,1,1,1],[0,1,2,3],[0,0,1,3],[0,0,0,1.]]); T4=np.array([[1,0,0,0],[3,1,0,0],[6,2,1,0],[0,0,0,1.]])
def cv(y,d): return Ch.chebvander(y,d),np.array([Ch.chebval(y,Ch.chebder(c)*2) if d else 0*y for c in np.eye(d+1)]).T
def grid(ns): return np.unique(np.r_[(1-np.cos(np.pi*(np.arange(ns)+.5)/ns))/2,1e-3,2e-3,1.])
def trig(sg,nh): return np.r_[1.,[f(h*sg) for h in range(1,nh+1) for f in (np.cos,np.sin)]], np.r_[0.,[g for h in range(1,nh+1) for g in (-h*np.sin(h*sg),h*np.cos(h*sg))]]
def qall(sg,s,c={}):
    if (sg,len(s)) not in c:
        out=[]
        for i in (0,1):
            f=cheb((lambda t:4/back(sg,t)[0]**2) if i==0 else (lambda t:4*back(sg,t)[1]/back(sg,t)[0]**2),60); y=2*s-1; D=[f]; 
            for _ in range(3): D.append(Ch.chebder(D[-1])*2)
            a,b,g,h=[Ch.chebval(y,k) for k in D]; out.append((a,s*b-2*a,s*s*g-4*s*b+6*a,s*b,s*(s*g-b),s*(s*s*h-2*s*g+2*b)))
        c[sg,len(s)]=out
    return c[sg,len(s)]
def maps(s,Q,L0,kap,p0):
    """at one point: arrays (levels 4,4,4) and (levels,6) for unit values of (w_k value, w_k', dw_k/dt) k=0,1,2, w3(0), and of the null forms (value, s d/ds)"""
    W=np.zeros((3,3,4,4,4)); KW=np.zeros((3,4,6)); V0=np.zeros((4,4,4)); K0=np.zeros((4,6))
    def nul(M,j,ix,v,sd): M[j]+=sd*B3[ix]+v*NB[ix]
    for (q,q1,q2,dq,dq1,dq2),c,sh in ((Q[0],L0,1),(Q[1],kap,0)):
        for j0,E in ((0,-.5*c*q*E4(3,2)-c*q1*E4(3,1)-.5*c*q2*E4(3,0)),(1,-.5*c*s**2*(q1*E4(2,0)+q*E4(2,1))),(2,-.5*c*s**4*q*E4(1,0))): W[j0,0,j0+sh]+=E
        for k,ix,f,df in ((0,5,c/4*q,c/4*dq),(0,4,c*q1,c*dq1),(0,2,c/2*q2,c/2*dq2),(1,3,c/4*s**2*q,c/4*s**2*(dq+2*q)),(1,1,c/2*s**2*q1,c/2*s**2*(dq1+2*q1)),(2,0,c/4*s**4*q,c/4*s**4*(dq+4*q))):
            nul(W[k,0],k+sh,ix,f,df); nul(W[k,1],k+sh,ix,0,s*f); KW[k,k+sh,ix]+=f
    for k,kk in ((0,3),(1,2),(2,1)): p=s**(7-2*kk); W[k,0,k]+=p*(1+2*p0-2*kk)*E4(kk,kk); W[k,1,k]-=p*(1-s)*E4(kk,kk); W[k,2,k]+=p*E4(kk,kk)
    nul(V0,1,0,-48*L0,0); nul(V0,1,3,10*L0,0); K0[1,0]=-48*L0; K0[1,3]=10*L0; V2=np.zeros((4,4,4)); K2=np.zeros((4,6)); nul(V2,2,0,6*L0*s*s,12*L0*s*s); K2[2,0]=6*L0*s*s; return W,KW,V0,K0,V2,K2
def lv(s,t): return (T4 if t==0 else T4[:3,:3] if t==1 else np.array([[1,0],[2,1.]]) if t==2 else np.eye(1))@np.diag([[s**-.5,1,1,s**-.5],[s**-.5,1,1],[s**-1.5,1/s],[s**-2]][t])
def svec(X): n=X.shape[-1]; r=[(i,j) for j in range(n) for i in range(j+1)]; return X[...,[a for a,_ in r],[b for _,b in r]]*np.array([1. if i==j else 2**.5 for i,j in r])
def smat(v): n=int((8*len(v)+1)**.5-1)//2; X=np.zeros((n,n)); r=[(i,j) for j in range(n) for i in range(j+1)]; X[[a for a,_ in r],[b for _,b in r]]=v/np.array([1. if i==j else 2**.5 for i,j in r]); return X+np.triu(X,1).T
def problem(L0,kap,sgs,p0,D=None,wfix=None,one=False,nh=1,dw=8,dk=10,ns=30,thmax=1.,shared=False,verbose=False):
    s=grid(ns); y=2*s-1; V,Vd=cv(y,dw); Vk,Vkd=cv(y,dk); nt=2*nh+1; nw=0 if wfix is not None else 3*(dw+1)*nt; nk=(dk+1)*10+1; ng=1 if shared else len(sgs); nv=1+nw+ng*nk; blocks=[];rhs=[];cones=[];ex=[]; V00=Ch.chebvander(np.array([-1.]),dw)[0]; sc=(1.,L0/12.,(L0/12.)**2)
    def add(mats,cols,C,n,theta):
        A=-svec(np.concatenate(mats)).T; c=np.concatenate(cols); rr,ci=np.nonzero(abs(A)>1e-14); vv=A[rr,ci]; cc=c[ci]
        if theta: q=svec(np.eye(n)); z=np.nonzero(q)[0]; rr,cc,vv=np.r_[rr,z],np.r_[cc,0*z],np.r_[vv,q[z]]
        blocks.append(ss.csc_matrix((vv,(rr,cc)),shape=(n*(n+1)//2,nv))); rhs.append(svec(C)); cones.append(clarabel.PSDTriangleConeT(n) if n>1 else clarabel.NonnegativeConeT(1))
    wc=lambda k:1+k*(dw+1)*nt+np.arange((dw+1)*nt)
    if wfix is None:
        sf=np.linspace(0,1,33); Vf,Vfd=cv(2*sf-1,dw); up=(1.,1e3,1e4); lo=(.005,1.,5.)
        for sg in 2*np.pi*np.arange(48)/48:
            a,b=trig(sg,nh); QF=None if one else qall(sg,sf)
            for i in range(len(sf)):
                if not one and i:
                    W=maps(sf[i],[[x[i] for x in q] for q in QF],L0,kap,p0)[0]; g=sum(np.outer(x,z).ravel()*W[2,j,3,0,0] for j,(x,z) in enumerate(((Vf[i],a),(Vfd[i],a),(Vf[i],b/mu)))); add([(-g*sc[2]/sf[i]**4)[:,None,None]],[wc(2)],-2.*np.ones((1,1)),1,False)
                v,d,t_=np.outer(Vf[i],a).ravel(),np.outer(Vfd[i],a).ravel(),np.outer(Vf[i],b).ravel()/mu; add([((6-1-2*p0-.3)*v+(1-sf[i])*d-t_)[:,None,None]],[wc(0)],np.zeros((1,1)),1,False)
                for k in range(3): add([v[:,None,None]],[wc(k)],-lo[k]*np.ones((1,1)),1,False); add([-v[:,None,None]],[wc(k)],up[k]*np.ones((1,1)),1,False)
    for a_,sg in enumerate(sgs):
        a,b=trig(sg,nh); ko=1+nw+(0 if shared else a_*nk); QQ=qall(sg,s); sto={}
        for i,si in enumerate(s):
            W,KW,V0,K0,V2,K2=maps(si,[[x[i] for x in q] for q in QQ],L0,kap,p0); wb=[]; kb=[]
            for k in range(3):
                v,d,t_=[np.outer(x,z).ravel()*sc[k] for x,z in ((V[i],a),(Vd[i],a),(V[i],b/mu))]; M=sum(np.multiply.outer(x,W[k,j]) for j,x in enumerate((v,d,t_))); Kb=np.multiply.outer(v,KW[k])
                if k==0: v0=np.outer(V00,a).ravel(); M=M+np.multiply.outer(v0,V0); Kb=Kb+np.multiply.outer(v0,K0)
                if k==1 and not one: v0=np.outer(V00,a).ravel()*sc[1]; M=M+np.multiply.outer(v0,V2); Kb=Kb+np.multiply.outer(v0,K2)
                wb.append(M); kb.append(Kb)
            fm=np.zeros((nk,4,4,4)); fk=np.zeros((nk,4,6))
            for f,(j,ix,e) in enumerate(FREE):
                e=3 if j==2 and not one else e
                v=si**e*Vk[i]; sd=si**(e+1)*Vkd[i]+e*v; ii=np.arange(dk+1)*10+f; fm[ii,j]=np.multiply.outer(sd,B3[ix])+np.multiply.outer(v,NB[ix]); fk[ii,j,ix]=v
            for ix,f in ((1,1.),(0,-1.5),(3,-1/6)): fm[-1,1]+=f*NB[ix]; fk[-1,1,ix]=f
            for t in ((0,) if one else range(4)):
                n=[4,3,2,1][t]; G=lv(si,t); tr=lambda M:-np.einsum('pa,xpq,qb->xab',G,np.einsum('j,xjpq->xpq',BIN[t],M)[:,:n,:n],G); S0=np.array([[.3,.05,.1,3],[.3,.05,.1],[.1,.1],[.1]][t]); TR=[tr(x) for x in (*wb,fm)]
                def put(TR,key):
                    S=1/np.sqrt(D[key]) if D is not None else S0; SS=np.outer(S,S); C=np.zeros((n,n)); mats=[];cols=[]
                    for k in range(3):
                        if wfix is None: mats.append(TR[k]*SS); cols.append(wc(k))
                        else: C=C+np.tensordot((wfix[k]/sc[k]).ravel(),TR[k],1)*SS
                    mats.append(TR[3]*SS); cols.append(ko+np.arange(nk)); add(mats,cols,C,n,True); ex.append((key,len(blocks)-1,S))
                put(TR,(a_,t,i))
                if si in (1e-3,2e-3): sto[t,si]=TR
                if si==2e-3:                                                     # limit s->0 by extrapolation; mixed entries vanish like sqrt(s)
                    mk=np.ones((n,n)) if t==3 else np.eye(2) if t==2 else np.array([[float((p in (0,3))==(q in (0,3))) for q in range(n)] for p in range(n)]); put([(2*x-y_)*mk for x,y_ in zip(sto[t,1e-3],TR)],(a_,t,-1))
                if si==1.:
                    n=[3,3,2,1][t]; S=1/np.sqrt(D[a_,'b',t]) if D is not None else np.full(n,.1); SS=np.outer(S,S); KM=lambda F:np.einsum('xi,ipq->xpq',np.einsum('j,xji->xi',BIN[t],F),np.array(B3))[:,:n,:n]*SS; C=np.zeros((n,n)); mats=[];cols=[]
                    for k in range(3):
                        if wfix is None: mats.append(KM(kb[k])); cols.append(wc(k))
                        else: C=C+np.tensordot((wfix[k]/sc[k]).ravel(),KM(kb[k]),1)
                    mats.append(KM(fk)); cols.append(ko+np.arange(nk)); add(mats,cols,C,n,True); ex.append(((a_,'b',t),len(blocks)-1,S))
    blocks.append(ss.csc_matrix(([1.],([0],[0])),shape=(1,nv))); rhs.append(np.array([thmax])); cones.append(clarabel.NonnegativeConeT(1)); A=ss.vstack(blocks,format='csc'); b=np.concatenate(rhs); q=np.zeros(nv); q[0]=-1; st=clarabel.DefaultSettings(); st.verbose=False; st.tol_gap_abs=st.tol_gap_rel=2e-3; st.reduced_tol_gap_abs=st.reduced_tol_gap_rel=1e-2; st.max_iter=100; st.max_threads=1; st.direct_solve_method='qdldl'
    if verbose: print('model: variables %d rows %d nonzeros %.2e footprint %.2f GB'%(nv,len(b),A.nnz,guard.footprint()),flush=True)
    sol=clarabel.DefaultSolver(ss.csc_matrix((nv,nv)),q,A,b,cones,st).solve(); x=np.array(sol.x)
    if verbose: print('status',sol.status,sol.iterations,'footprint %.2f GB'%guard.footprint(),flush=True)
    if not np.isfinite(x).all() or 'Infeasible' in str(sol.status): return np.nan,None,None,None
    r=np.r_[0,np.cumsum([z.shape[0] for z in blocks])]; x2=x.copy(); x2[0]=0; sl=b-A@x2; nd={}; e={z[1] for z in ex}; th=min(np.linalg.eigvalsh(smat(sl[r[i]:r[i+1]]))[0] for _,i,_ in ex)
    if min([sl[r[i]] for i in range(len(blocks)-1) if i not in e]+[0])<-1e-7: th=min(th,-1.)
    for key,i,S in ex: nd[key]=np.maximum(np.diag(smat(sl[r[i]:r[i+1]]))/S**2,1e-9)
    return float(th),(None if wfix is not None else [sc[k]*x[wc(k)].reshape(dw+1,nt) for k in range(3)]),[x[1+nw+g*nk:1+nw+(g+1)*nk] for g in range(ng)],nd
if __name__=='__main__':
    one=sys.argv[1]=='one'; L0,kap,nc,out=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; p0=float(sys.argv[6]); NS,nh,dw=[int(x) for x in sys.argv[7:10]]; t=time.time(); D=None; w=None; bt=-9; wf=out+'.w.npz'
    if os.path.exists(wf): z=np.load(wf); w=list(z['w']); bt=float(z['bt'])
    for it in range(0 if w is not None else 5):
        th,w1,k,D1=problem(L0,kap,2*np.pi*np.arange(NS)/NS,p0,D=D,one=one,nh=nh,dw=dw,ns=30,dk=8,verbose=True); print('joint',it,'theta',th,'%.0fs'%(time.time()-t),flush=True)
        if w1 is None: break
        D=D1 if D is None else {q:np.sqrt(D1[q]*D[q]) for q in D}
        if th>bt: bt,w=th,w1; np.savez(wf,w=np.array(w),bt=bt)
        if th>.03: break
    if bt<=0: sys.exit('no weights')
    part=out+'.part.pkl'; ks,ths,Dp=pickle.load(open(part,'rb')) if os.path.exists(part) else ([],[],None)
    for i in range(len(ks),nc):
        Dc=None; best=(-9,None,None)
        for it in range(5):
            dk=(14,12,10,14,9)[it]; th,_,k,D1=problem(L0,kap,[2*np.pi*i/nc,2*np.pi*(i+1)/nc],p0,D=Dc,wfix=w,one=one,nh=nh,dw=dw,dk=dk,ns=96,shared=True)
            if k is None: Dc=None if it==1 else Dc; continue
            if th>best[0]: best=(th,np.r_[k[0][:-1],np.zeros((14-dk)*10),k[0][-1]],D1)
            if best[0]>.4*bt: break
            Dc=D1 if it%2==0 else None
        if i%8==0 or best[0]<=0: print(i,best[0],it,'%.0fs'%(time.time()-t),flush=True)
        if best[0]<=0: sys.exit('cell failed')
        ks.append(best[1]); ths.append(best[0]); Dp=best[2] if Dp is None else Dp; pickle.dump((ks,ths,Dp),open(part,'wb'))
    np.savez(out,w=np.array(w),k=np.array(ks),th=ths,nh=nh,L0=L0,kap=kap,one=one,dk=14,p0=p0); print('cells',nc,'min theta',min(ths))
