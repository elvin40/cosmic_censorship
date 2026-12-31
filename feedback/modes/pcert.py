"""Polar certificates (floating point search), one l at a time, verified by pver.py. Direct sparse Clarabel model (no modeling layer). E=int j^T Om j ds, j=(F',F'',F''',X',X'',X'''), Om(sg,s) trigonometric in sg, polynomial in s; null forms K(s) for each sg cell.
usage: pcert.py l ncell out.npz p0 nh dw [joint only]"""
import guard, sys, time, pickle, os
from polar import *
import clarabel, scipy.sparse as ss
from ptie import tie,IU
import gsdp
from gsdp import Model,bgt,grid,VI,NC
KA=[1,2,3,1,2,3]; JU=[(i,j) for i in range(6) for j in range(i,6)]; PAR=[(i<3)==(j<3) for i,j in JU]; CR=JU.index((2,5)); W0=(JU.index((2,2)),JU.index((5,5))); YI=[1,2,10,4,5,11]
sy=lambda n,i,j:(lambda M:M)((np.outer(np.eye(n)[i],np.eye(n)[j])+np.outer(np.eye(n)[j],np.eye(n)[i]))/2)
EY=np.array([sy(10,*p) for p in IU]); EJ=np.array([sy(6,*p) for p in JU])
def svec(X):
    """(...,n,n) symmetric -> upper triangle by columns, off-diagonal times sqrt 2"""
    n=X.shape[-1]; r=[(i,j) for j in range(n) for i in range(j+1)]; f=np.array([1. if i==j else 2**.5 for i,j in r]); return X[...,[a for a,_ in r],[b for _,b in r]]*f
def Tmat(L,s):
    T=np.zeros((12,12)); N=tie(L)['N']; T[:10,0]=N[:,0]/np.sqrt(s); T[:10,1]=N[:,1]/np.sqrt(s)
    for k,i in enumerate([i for i in range(10) if i not in (0,3)]): T[i,2+k]=1
    T[10,10]=T[11,11]=1/np.sqrt(s); return T
def trf(sg,nh,p):
    v=[];d=[]
    for h in (range(nh+1) if p else [x+.5 for x in range(nh)]):
        if h==0: v.append(1.);d.append(0.)
        else: v+=[np.cos(h*sg),np.sin(h*sg)]; d+=[-h*np.sin(h*sg),h*np.cos(h*sg)]
    return np.array(v),np.array(d)
def cv(y,d): return Ch.chebvander(y,d),np.array([Ch.chebval(y,Ch.chebder(c)*2) if d else 0*y for c in np.eye(d+1)]).T
def itp(a,y): return np.einsum('...k,km->...m',a@VI.T,Ch.chebvander(y,NC-1).T)
_m={}
def mod(L,sg):
    if (L,sg) not in _m: _m[L,sg]=Model(L,sg,3,0,bgt(sg))
    return _m[L,sg]
def problem(L,sgs,D=None,wfix=None,nh=2,dw=6,dk=8,ns=20,shared=False,p0=1.63,thmax=1.,fine=40,verbose=False):
    s=np.unique(np.r_[grid(ns),1e-3,2e-3,1.]); y=2*s-1; nn=len(s); V,Vd=cv(y,dw); V1,V1d=cv(y,dk); Vk=s[:,None]*V1; Vkd=s[:,None]*V1+(s*s)[:,None]*V1d; La=max(L/12.,1.); lj=La**np.array([1.,.5,0,1,.5,0]); wr=np.array([lj[i]*lj[j] for i,j in JU]); t=tie(L); nx=t['Nu'].shape[1]
    nt=[2*nh+1 if p else 2*nh for p in PAR]; off=np.r_[0,np.cumsum([(dw+1)*q for q in nt])]; nw=off[-1] if wfix is None else 0; nk=nx+(dk+1)*55; ng=1 if shared else len(sgs); nv=1+nw+ng*nk; blocks=[]; rhs=[]; cones=[]; V0=Ch.chebvander(np.array([-1.]),dw)[0]
    def wmap(i,sv,dsv,sg,si):
        """rows value, s-derivative, t-derivative of weight i as vectors in its coefficients"""
        v,d=trf(sg,nh,PAR[i]); a=np.outer(sv,v).ravel(); b=np.outer(dsv,v).ravel(); c=np.outer(sv,d).ravel()/mu
        return (si*a,a+si*b,si*c) if i==CR else (a,b,c)
    wf=None if wfix is None else [c.ravel() for c in wfix]
    def cone(mats,n,col,const=None,thm=None):
        """sum_col x_col mats[col]+const-th*thm >=0"""
        A=np.zeros((n*(n+1)//2,0)); r=svec(np.asarray(mats)).T; idx=np.asarray(col); nz=np.nonzero(abs(r)>1e-14); rr,cc,vv=nz[0],idx[nz[1]],-r[nz]
        if thm is not None: q=svec(thm); z=np.nonzero(q)[0]; rr=np.r_[rr,z]; cc=np.r_[cc,0*z]; vv=np.r_[vv,q[z]]
        blocks.append(ss.csc_matrix((vv,(rr,cc)),shape=(n*(n+1)//2,nv))); rhs.append(np.zeros(n*(n+1)//2) if const is None else svec(const)); cones.append(clarabel.PSDTriangleConeT(n) if n>1 else clarabel.NonnegativeConeT(1))
    if wfix is None:
        sf=np.linspace(0,1,21); Vf,Vfd=cv(2*sf-1,dw)
        for sg in 2*np.pi*np.arange(fine)/fine:
            for i in range(len(sf)):
                R=[(q,wmap(q,Vf[i],Vfd[i],sg,sf[i])) for q in range(21)]; m=[];c=[]
                for q,E in ((W0[0],np.diag([1.,0])),(W0[1],np.diag([0,1.])),(CR,np.array([[0,.5],[.5,0]]))):
                    v=R[q][1]; g=wr[q]*((6-1-2*p0-.2)*v[0]+(1-sf[i])*v[1]-v[2]); m+=[E*x for x in g]; c+=list(1+off[q]+np.arange(len(g)))
                cone(m,2,c)
                if i%4==0: m=[];c=[]; [(m.extend(EJ[q]*wr[q]*x for x in v[0]),c.extend(1+off[q]+np.arange(len(v[0])))) for q,v in R]; cone(m,6,c,const=-np.diag([0,0,1e-4,0,0,1e-4]))
        bd=np.concatenate([np.full(off[q+1]-off[q],{2:1e4,3:3e3,4:1e3,5:1e2,6:10.}[KA[i]+KA[j]]) for q,(i,j) in enumerate(JU)]); I=ss.eye(nw,format='csc'); Z=ss.csc_matrix((nw,1)); Zr=ss.csc_matrix((nw,nv-1-nw))
        for sgn in (1,-1): blocks.append(ss.hstack([Z,sgn*I,Zr],format='csc')); rhs.append(bd); cones.append(clarabel.NonnegativeConeT(int(nw)))
    ex=[]
    for a_,sg in enumerate(sgs):
        m=mod(L,sg); A=itp(m.A,y); c=[None]+[itp(q,y) for q in m.c[1:]]; ko=1+nw+(0 if shared else a_*nk); PY=np.eye(12)[:10]
        for i in range(nn):
            si=s[i]; Jm=np.zeros((6,12)); G=np.zeros((6,12))
            for a in range(6): Jm[a,YI[a]]=si**(3-KA[a]); G[a]=c[KA[a]][a//3][:,i]*si**(3-KA[a])
            T=Tmat(L,si); dg=np.ones(12); JT,GT,AT,PT=Jm@T,G@T,A[:,:,i]@T,PY@T; sym=lambda X:(X+np.swapaxes(X,-1,-2))/2
            Mv=-sym(np.einsum('ia,qij,jb->qab',JT,EJ,JT)); Mg=-2*sym(np.einsum('ia,qij,jb->qab',JT,EJ,GT)); Kval=-2*sym(np.einsum('ia,qij,jb->qab',PT,EY,AT)); Kder=-sym(np.einsum('ia,qij,jb->qab',PT,EY,PT))
            Sst=La**np.r_[-1.5,-1.5,[-1,-.5,-1,-.5,-1.5,-.5,-1.,0.],0,0]*np.r_[np.full(10,.1),1,1]; S=1/np.sqrt(D[a_,i]) if D is not None else Sst; SS=np.outer(S,S); mats=[];col=[]; C=np.zeros((12,12)); K0b=np.einsum('qe,qab->eab',t['P'],Kval)
            wv=[]
            for q in range(21):
                v,dv,tv=wmap(q,V[i],Vd[i],sg,si); rk=1+2*p0-KA[JU[q][0]]-KA[JU[q][1]]; g=si*(rk*v-(1-si)*dv+tv)
                M=np.multiply.outer(v,Mg[q])+np.multiply.outer(g,Mv[q])
                if q in W0: v0,_,_=wmap(q,V0,0*V0,sg,0.); M=M+np.multiply.outer(v0,K0b[W0.index(q)])
                if wfix is None: mats.append(M*wr[q]*SS); col.append(1+off[q]+np.arange(len(v)))
                else: C+=np.tensordot(wf[q],M,1)
            mats.append(np.einsum('qe,qab->eab',t['Nu'],Kval)*SS); col.append(ko+np.arange(nx)); mats.append((np.multiply.outer(Vk[i],Kval)+np.multiply.outer(Vkd[i],Kder)).reshape(-1,12,12)*SS); col.append(ko+nx+np.arange((dk+1)*55))
            cone(np.concatenate(mats),12,np.concatenate(col),C*SS,np.eye(12)); ex.append(((a_,i),len(blocks)-1,S,12)); raw=(np.concatenate(mats)/SS,C)
            if si==1e-3: r1=raw
            if si==2e-3:                                             # limit s->0, mixed entries vanish like sqrt(s)
                h_=np.array([q in (0,1,10,11) for q in range(12)]); mk=(h_[:,None]==h_[None,:])*1.; S=1/np.sqrt(D[a_,'0']) if D is not None else Sst; SS=np.outer(S,S)*mk; cone((2*r1[0]-raw[0])*SS,12,np.concatenate(col),(2*r1[1]-raw[1])*SS,np.eye(12)); ex.append(((a_,'0'),len(blocks)-1,S,12))
        S=1/np.sqrt(D[a_,'b']) if D is not None else Sst[[0,2,3,0,2,3,6,7,8,9]]; SS=np.outer(S,S); mats=[];col=[];C=np.zeros((10,10)); PE=np.einsum('qe,qab->eab',t['P'],EY)
        for e,q in enumerate(W0):
            v0,_,_=wmap(q,V0,0*V0,sg,0.); M=np.multiply.outer(v0,PE[e])
            if wfix is None: mats.append(M*wr[q]*SS); col.append(1+off[q]+np.arange(len(v0)))
            else: C+=np.tensordot(wf[q],M,1)
        mats.append(np.einsum('qe,qab->eab',t['Nu'],EY)*SS); col.append(ko+np.arange(nx)); mats.append(np.multiply.outer(Vk[-1],EY).reshape(-1,10,10)*SS); col.append(ko+nx+np.arange((dk+1)*55)); cone(np.concatenate(mats),10,np.concatenate(col),C*SS,np.eye(10)); ex.append(((a_,'b'),len(blocks)-1,S,10))
    blocks.append(ss.csc_matrix(([1.],([0],[0])),shape=(1,nv))); rhs.append(np.array([thmax])); cones.append(clarabel.NonnegativeConeT(1)); Am=ss.vstack(blocks,format='csc'); b=np.concatenate(rhs); q=np.zeros(nv); q[0]=-1
    if verbose: print('model: variables %d rows %d nonzeros %.2e footprint %.2f GB'%(nv,len(b),Am.nnz,guard.footprint()),flush=True)
    st=clarabel.DefaultSettings(); st.verbose=False; st.tol_gap_abs=st.tol_gap_rel=2e-3; st.reduced_tol_gap_abs=st.reduced_tol_gap_rel=1e-2; st.max_iter=100; st.max_threads=2
    r=np.r_[0,np.cumsum([x.shape[0] for x in blocks])]; sol=clarabel.DefaultSolver(ss.csc_matrix((nv,nv)),q,Am,b,cones,st).solve(); x=np.array(sol.x); ok=str(sol.status) in ('Solved','AlmostSolved','InsufficientProgress','MaxIterations')
    if verbose: print('status',sol.status,'iterations',sol.iterations,'footprint %.2f GB'%guard.footprint(),flush=True)
    if not ok or not np.isfinite(x).all(): return np.nan,None,None,None
    # true theta of the point x (independent of the solver status)
    x2=x.copy(); x2[0]=0; sl_=b-Am@x2; th=1e9; nd={}
    for key,bi,S,n in ex:
        v=sl_[r[bi]:r[bi+1]]; X=np.zeros((n,n)); k=0
        for j in range(n):
            for i in range(j+1): X[i,j]=X[j,i]=v[k]/(1 if i==j else 2**.5); k+=1
        th=min(th,np.linalg.eigvalsh(X)[0]); nd[key]=np.maximum(np.diag(X)/S**2,1e-9)
    w=None if wfix is not None else [wr[q]*x[1+off[q]:1+off[q+1]].reshape(dw+1,nt[q]) for q in range(21)]
    if wfix is None:                                             # the extra cones too
        for bi,cn in enumerate(cones):
            if cn.__class__.__name__.startswith('PSD') and all(bi!=e[1] for e in ex):
                v=sl_[r[bi]:r[bi+1]]; n=int((8*len(v)+1)**.5-1)//2; X=np.zeros((n,n)); k=0
                for j in range(n):
                    for i in range(j+1): X[i,j]=X[j,i]=v[k]/(1 if i==j else 2**.5); k+=1
                if np.linalg.eigvalsh(X)[0]<-1e-7: th=min(th,-1.)
    ks=[(x[1+nw+g*nk:1+nw+g*nk+nx],x[1+nw+g*nk+nx:1+nw+(g+1)*nk].reshape(dk+1,55)) for g in range(ng)]; return th,w,ks,nd
if __name__=='__main__':
    l,nc,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; p0=float(sys.argv[4]); nh=int(sys.argv[5]); dw=int(sys.argv[6]); L=l*(l+1); t=time.time(); NS,NN,DK=[int(x) for x in os.environ.get('JOINT','10,14,8').split(',')]; wf=out+'.w.npz'; bt=-9; w=None; D=None
    if os.path.exists(wf): z=np.load(wf,allow_pickle=True); w=list(z['w']); bt=float(z['bt'])
    for it in range(0 if w is not None else 5):
        th,w1,k,D1=problem(L,2*np.pi*np.arange(NS)/NS,D=D,nh=nh,dw=dw,p0=p0,ns=NN,dk=DK,verbose=True); print('joint',it,'theta',th,'%.0fs'%(time.time()-t),flush=True)
        if w1 is None: break
        D={q:np.maximum(v,1e-3*np.median(v)) for q,v in D1.items()}; pickle.dump(D,open(out+'.D.pkl','wb'))
        if th>bt:
            bt,w=th,w1; q=np.empty(21,object); q[:]=w; np.savez(wf,w=q,bt=bt)
        if th>.01: break
    if len(sys.argv)>7: sys.exit()
    Dp=None; ks=[]; ths=[]; part=out+'.part.pkl'
    if os.path.exists(part): ks,ths,Dp=pickle.load(open(part,'rb'))
    for i in range(len(ks),nc):
        Dc=None; best=(-9,None,None)
        for it in range(5):
            th,_,k,D1=problem(L,[2*np.pi*i/nc,2*np.pi*(i+1)/nc],D=Dc,wfix=w,nh=nh,dw=dw,p0=p0,dk=(10,9,8,10,8)[it],ns=32,shared=True)
            if k is None: Dc=None if it==1 else Dc; continue
            if th>best[0]: best=(th,k[0],D1)
            if best[0]>.4*bt: break
            Dc=D1 if it%2==0 else None
        print(i,best[0],it,'%.0fs'%(time.time()-t),flush=True)
        if best[0]<=0: sys.exit('cell failed')
        kk=np.zeros((11,55)); kk[:len(best[1][1])]=best[1][1]; ks.append((best[1][0],kk)); ths.append(best[0]); Dp=best[2] if Dp is None else Dp; pickle.dump((ks,ths,Dp),open(part,'wb'))
    q=np.empty(21,object); q[:]=w; np.savez(out,w=q,xi=np.array([k[0] for k in ks]),k=np.array([k[1] for k in ks]),th=ths,L=L,p0=p0,nh=nh,dw=dw); print('cells',nc,'min theta',min(ths))
