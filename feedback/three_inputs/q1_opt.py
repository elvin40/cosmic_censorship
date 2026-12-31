"""Q1: smallest variation of the energy P0 among the four-dimensional systems of PERIODIC_INDEX 2.1 with law 6, 0<q_h<2log(1+a), b<=0, P0>0 and physical rate lam4<=-0.05.
Free data: zeta (harmonics 1,3), radius and q_h (harmonics 0,2), P0 on the complement of h (3 periodic functions, harmonics 0,2,4), gamma=fraction*gamma_max.  H=pi.
minimize cH, c=sup_t |eig(P0^{-1/2} P0' P0^{-1/2})|.  usage: seed ntrial maxiter [objective max|plus|full] [target lam4] [start file]. RICH=1 adds harmonics (zeta 5,7; q_h 4; radius 4; P0 6).
objective plus: H*mean over t of the positive part of the top eigenvalue; full: sup |d_t P_1| relative to P0"""
import os,sys; os.environ['N4']=os.environ.get('N4','96'); os.environ.setdefault('OMP_NUM_THREADS','1'); D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../periodic_index')
import numpy as np, model4 as M4; from model4 import *; from scipy.optimize import minimize
def curve(ze,cq,rr):
    a,th,J,ph=bg(ze); q=cq*np.log(1+a); w=per(2+0*ze,ph*d(ze)+ze**2-d(q)+2*d(np.log(1+a))); R=-(w-ph*d(J)-ze*J)
    if R.min()<=0: return None
    g=R/rr**2; c=g.mean(); F=np.fft.fft(g-c); an=np.fft.ifft(np.where(k!=0,F/np.where(k!=0,1j*k,1),0)).real; v=T+an/c; return np.sqrt(c)*rr[:,None]*np.c_[np.cos(v),-np.sin(v)]
E2=np.array([np.cos(2*T),np.sin(2*T)]); E4=np.array([np.cos(2*T),np.sin(2*T),np.cos(4*T),np.sin(4*T)])
NP=3+4+3*5+3; RICH=int(os.environ.get('RICH','0')); NX=14; NP0=NP; NP+=NX*RICH      # parameters
E6=np.array([np.cos(6*T),np.sin(6*T)]); E5=np.array([np.cos(5*T),np.sin(5*T),np.cos(7*T),np.sin(7*T)])
def system(p):
    """returns dict or a penalty number > 0 (stage-wise)"""
    e=np.zeros(NX) if not RICH else p[NP0:]; p=p[:NP0]; A=np.exp(p[0]); ze=A*(np.cos(T)+p[1]*np.cos(3*T)+p[2]*np.sin(3*T)+e[:4]@E5); cq=1+np.tanh(p[3]+p[4]*E2[0]+p[5]*E2[1]+e[4:6]@E4[2:]); rr=np.exp(p[6]*E2[0]+p[-1]*E2[1]+e[6:8]@E4[2:])
    try: a,th,J,ph=bg(ze)
    except Exception: return 1e4
    kap=a.mean()
    if not(0<kap<1 and a.min()>0): return 1e3+abs(kap)
    wh=curve(ze,cq,rr)
    if wh is None: return 9e2
    q=cq*np.log(1+a); om=lambda u,v:u[:,0]*v[:,1]-u[:,1]*v[:,0]; w1=d(wh); R=om(w1,wh); pen=np.maximum(0,.01-(R-J**2-J*ze)).max()
    if pen>0: return 500+100*min(pen,1)
    Jp=d(J); S=ze**2-a+(th-ze)*Jp; al=S/R; be=(q-(th-ze)*J)/R; wc=al[:,None]*wh+be[:,None]*w1; h=np.c_[J,wh]; hp=np.c_[Jp,w1]; ch=np.c_[th+ze,wc]
    p1=np.c_[-d(ze)-Jp,(d(w1)-w1)@Jm]; Y=d(th-ze)+(1-a)*(th-ze); p2=np.c_[Y-(th+ze),(d(wc)-a[:,None]*wc)@Jm]; p0=np.c_[-ze-J,(w1-wh)@Jm]; nu=np.cross(hp,ch); nn=np.linalg.norm(nu,axis=1).min()
    if nn<1e-2: return 400+(1e-2-nn)
    B=np.stack([hp,ch,nu],2); M=np.zeros((N,3,3)); M[:,0,0]=(hp*p1).sum(1); M[:,0,1]=M[:,1,0]=(hp*p2).sum(1); M[:,1,1]=(ch*p2).sum(1); M[:,0,2]=M[:,2,0]=(nu*p1).sum(1); M[:,1,2]=M[:,2,1]=(nu*p2).sum(1); Bi=np.linalg.inv(B); Ps=np.einsum('nji,njk,nkl->nil',Bi,M,Bi)
    nh=(nu*h).sum(1); g0=(h*p0).sum(1); g=g0-np.einsum('ni,nij,nj->n',h,Ps,h)
    # P0 = p0 p0^T/g0 + projection-type form on the complement of h
    u=p[7:22].reshape(3,5); f=[c[0]+c[1:]@E4+e[8+2*j:10+2*j]@E6 for j,c in enumerate(u)]; e1=np.cross(h,np.array([1.,0,0])); e1/=np.linalg.norm(e1,axis=1)[:,None]; e2=np.cross(h,e1); e2/=np.linalg.norm(e2,axis=1)[:,None]   # both orthogonal to h
    l1=np.exp(np.clip(f[0],-9,9)); l2=np.exp(np.clip(f[1],-9,9)); v1=l1[:,None]*e1+f[2][:,None]*e2; v2=l2[:,None]*e2; P0=p0[:,:,None]*p0[:,None,:]/g0[:,None,None]+v1[:,:,None]*v1[:,None,:]+v2[:,:,None]*v2[:,None,:]
    # largest gamma with P0-Ps-gamma nu nu^T >= 0 : needs P0-Ps>=0 on nu^perp
    X=P0-Ps; q1=hp/np.linalg.norm(hp,axis=1)[:,None]; q2=np.cross(nu,q1); q2/=np.linalg.norm(q2,axis=1)[:,None]; Qp=np.stack([q1,q2],2); Z=np.einsum('nji,njk,nkl->nil',Qp,X,Qp); mz=np.linalg.eigvalsh(Z)[:,0].min()
    if mz<=1e-6: return 200+min(100,1e-6-mz)
    t=np.einsum('nij,njk,nk->ni',np.transpose(Qp,(0,2,1)),X,nu); nn2=(nu**2).sum(1); gmax=(np.einsum('ni,nij,nj->n',nu,X,nu)-np.einsum('ni,ni->n',t,np.linalg.solve(Z,t[:,:,None])[:,:,0]))/nn2**2
    fr=1/(1+np.exp(-(p[22]+p[23]*E2[0]))); ga=gmax-(1-fr)*(1+abs(gmax))*.2; P1=Ps+ga[:,None,None]*nu[:,:,None]*nu[:,None,:]; lam4=2+kap-P1[:,0,0].mean()
    dP=d(P0); C=np.linalg.inv(np.linalg.cholesky(P0)); ev=np.linalg.eigvalsh(C@dP@np.transpose(C,(0,2,1))); c=abs(ev).max(); cs=(np.mean(np.sum(np.abs(ev)**16,1)))**(1/16)
    dP1=d(P1); ev1=np.linalg.eigvalsh(C@dP1@np.transpose(C,(0,2,1))); c1=abs(ev1).max(); f1=np.mean(np.sum(np.abs(ev1)**16,1))**(1/16); f_=th**2-ze**2
    return dict(ze=ze,P0=P0,b=P1-P0,h=h,hp=hp,ch=ch,bg=(a,th,J,ph,ze,q),kap=kap,lam4=lam4,c=c,cs=cs,c1=c1,f1=f1,cplus=np.maximum(ev[:,-1],0).mean(),f=(f_.min(),f_.max()),wh=wh,cq=cq,maxb=np.linalg.eigvalsh(P1-P0)[:,-1].max())
OBJ=sys.argv[4] if len(sys.argv)>4 else 'max'; TG=float(sys.argv[5]) if len(sys.argv)>5 else -.05
def obj(p):
    target=TG
    r=system(p)
    if not isinstance(r,dict): return r+0*1.
    return np.log({'max':r['cs'],'plus':r['cplus']+.01*r['cs'],'full':r['f1']}[OBJ])+20*max(0,r['lam4']-target)+.001*(p**2).sum()
def report(r): return 'cH %.3f (one-sided mean H<c+> %.3f; full form cH %.3f) lam4 %.3f kappa %.3f flux [%.2f,%.2f] max b %.1e'%(r['c']*H,r['cplus']*H,r['c1']*H,r['lam4'],r['kap'],*r['f'],r['maxb'])
if __name__=='__main__':
    sd,nt,mi=(int(q) for q in sys.argv[1:4]); rg=np.random.default_rng(sd); best=[]
    for tr in range(nt):
        b0=None
        for _ in range(400):
            p=rg.normal(size=NP+0)*.3; p=np.r_[p,0][:NP]; p[0]=rg.uniform(-1.6,.5); p[1:3]*=.4; p[7]=rg.uniform(-.5,2); p[12]=rg.uniform(-.5,2); v=obj(p)
            if b0 is None or v<b0[0]: b0=(v,p)
        v,p=b0; S_=.15
        if len(sys.argv)>6: q=np.load(sys.argv[6])['p']; p=np.r_[q,np.zeros(NP-len(q))]; v=obj(p); S_=.05
        # simple (mu/mu_w, lambda) CMA-ES
        n_=len(p); la=4+int(3*np.log(n_))+8; mu=la//2; w=np.log(mu+.5)-np.log(np.arange(1,mu+1)); w/=w.sum(); me=1/(w**2).sum(); cc=(4+me/n_)/(n_+4+2*me/n_); cs=(me+2)/(n_+me+5); c1=2/((n_+1.3)**2+me); cm=min(1-c1,2*(me-2+1/me)/((n_+2)**2+me)); da=1+cs+2*max(0,np.sqrt((me-1)/(n_+1))-1); ps=pc=np.zeros(n_); C=np.eye(n_); chi=np.sqrt(n_)*(1-1/(4*n_)+1/(21*n_**2)); x=p.copy(); bst=(v,p)
        for it in range(mi):
            if it%5==0: dd,Bq=np.linalg.eigh((C+C.T)/2); dd=np.sqrt(np.maximum(dd,1e-20))
            z=rg.normal(size=(la,n_)); y=z*dd@Bq.T; F=np.array([obj(x+S_*q) for q in y]); o=np.argsort(F); 
            if F[o[0]]<bst[0]: bst=(F[o[0]],x+S_*y[o[0]])
            yw=w@y[o[:mu]]; x=x+S_*yw; ps=(1-cs)*ps+np.sqrt(cs*(2-cs)*me)*(Bq@((Bq.T@yw)/dd)); hs=np.linalg.norm(ps)/np.sqrt(1-(1-cs)**(2*it+2))<(1.4+2/(n_+1))*chi; pc=(1-cc)*pc+hs*np.sqrt(cc*(2-cc)*me)*yw; C=(1-c1-cm)*C+c1*np.outer(pc,pc)+cm*np.einsum('i,ij,ik->jk',w,y[o[:mu]],y[o[:mu]]); S_*=np.exp(cs/da*(np.linalg.norm(ps)/chi-1))
            if S_<1e-6 or S_>50: break
        r=system(bst[1])
        if isinstance(r,dict): print('seed %d trial %d it %d: '%(sd,tr,it)+report(r),flush=True); best.append((bst[0],bst[1]))
        else: print('trial',tr,'infeasible',r,flush=True)
        if best: np.savez(D+'/q1_best_%s_%d.npz'%(OBJ,sd),p=min(best,key=lambda q:q[0])[1],all=np.array([q[1] for q in best]))
