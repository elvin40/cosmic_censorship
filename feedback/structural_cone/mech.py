"""Test 6. (a) strength of the mass response scaled by e3: does the same cone survive (no quotient, background unchanged)? (b) rank and direction of the mass-response part of P.
(c) discrete canonical energy Q_S(f)=om(f,P f), om=int r^2[dphi1,dphi2_r]dr-[dphi,dm]/e at the cone: inertia, monotonicity; self-similar limit om(f,L f). (d) block numbers in the new norm. (e) more interiors at higher resolution."""
import sc; from sc import *; from conv import hu_; from axes import gramw,blocks; from main_cone import W,FC,TS,tab,show; from circ import css; from energy import Eform,psimat
sc.DEG=20
def cone(o,N,P,h0,h1,quot):
    u1=hu_(o,h1); Z=reduced(N,[hu_(o,h0)] if quot else []); a=Z.T@N@h0; a/=np.linalg.norm(a); pr=(lambda X:X-np.outer(u1,u1@N@X)/(u1@N@u1)) if quot else (lambda X:X); PZ=pr(P@Z); x=pr(h1[:,None])[:,0].copy(); x/=np.sqrt(x@N@x); l=x@N@PZ; G=PZ.T@N@PZ; I=np.eye(len(a))
    return max((np.linalg.eigvalsh(np.outer(l,l)-c*c*G-t*(np.outer(a,a)-c*c*I))[0]/t,round(float(c),2)) for c in FC for t in TS[::3])
def om(o,h):                                     # bilinear matrix, r_c=1; kills time translation
    Ev=o.ev(np.eye(o.N),YQ); f=Ev@o.A; fr=Ev@o.B; w=(WQ*YQ**2)[:,None]; A=f.T@(w*fr); A=A-A.T; ph,pr,pu,A_,g,gb,mu=bgf(o,h,1.); n=pert(o,h,1.,np.eye(o.N))[1][-1]; f1=o.A[-1]; B=(np.outer(f1,n)-np.outer(n,f1))/(pu[-1]/g[-1]); return A-B
def iner(S,tol=1e-9): e=np.linalg.eigvalsh((S+S.T)/2); return int((e>tol*abs(e).max()).sum()),int((e<-tol*abs(e).max()).sum())
if __name__=='__main__':
    B,S=bgrun(TAGS[0],128,Tend=7.8)
    for T in (4.17,4.6,4.85,5.02,5.36):
        print('T',T,'mass response scaled by e3: (margin,c), leading |multipliers|'); K=kit(B,S,T,64); o,h=K['o'],K['h']; h1=-state(B,S,K['T']+HE,64)[1]; N=gramw(o,W); Ps={}
        for e3 in (1,.75,.5,.25,0): Ps[e3]=P=hmap(B,S,T,64,eps=(1,1,e3))[0]; w=np.linalg.eigvals(P); w=w[np.argsort(-abs(w))][:3]; m=cone(o,N,P,h,h1,0); m2=cone(o,N,P,h,h1,1); print('   e3 %.2f margin %+.3f at c=%.2f; compressed to the complement of translation %+.3f at c=%.2f'%(e3,*m,*m2),np.round(w,1))
        u0=hu_(o,h); Z=reduced(N,[u0]); u1=hu_(o,h1); pr=lambda X:X-np.outer(u1,u1@N@X)/(u1@N@u1); D=pr((Ps[1]-Ps[0])@Z); Ch=np.linalg.cholesky(N+1e-13*np.trace(N)*np.eye(64)).T; U,s,_=np.linalg.svd(Ch@D,full_matrices=False); a=Ch@pr(h1[:,None])[:,0]; a/=np.linalg.norm(a); print('   mass-response part of P: singular values',np.round(s[:4],1),'| cosine of the leading output direction with the axis %.3f'%abs(U[:,0]@a),'| rest of P: norm %.1f'%np.linalg.norm(Ch@pr(Ps[0]@Z),2))
        print('   blocks al,be,ga,De',np.round(blocks(o,N,K['P'],h,h1,h,h1)[3],1))
        O0,O1=om(o,h),om(o,h1); hu=hu_(o,h); tr=np.linalg.norm(O0@hu)/np.linalg.norm(O0@h)
        for d in (12,20,28):
            sc.DEG=d; Z=reduced(N,[u0]); Q0=Z.T@(O0@K['P'])@Z; PP=K['P']@K['P']; M=(K['P']@Z).T@O1@PP@Z-np.exp(2*HE)*Q0; print('   canonical energy, degree',d,'inertia (+,-)',iner(Q0),'| inertia of its change over a half echo',iner(M),'| translation in kernel: %.1e'%tr)
        sc.DEG=20
    for k2 in (1/3,.5761319757,.6968790018):
        o,h,L,_=css(k2); N=gramw(o,W); O=om(o,h); Z=reduced(N,[hu_(o,h)]); G_=(L-np.eye(48)); b=psimat(o,h)[-1]; R=O@G_+np.outer(b,b@G_); Es=Eform(o,h)[0]; Q=-Z.T@R@Z; Q=(Q+Q.T)/2; E_=Z.T@(Es+Es.T)@Z/2; k=(E_*Q).sum()/(Q*Q).sum(); print('self-similar k2 %.4f: -[om(f,f_T)+psi psi_T(1)] inertia'%k2,iner(Q,1e-7),'| proportional to E of CONE_SEARCH 5.1: factor %.6f, relative difference %.1e'%(k,np.linalg.norm(k*Q-E_)/np.linalg.norm(E_)))
    for k2 in (.7655895725,.8093510178,.8395110413,.8615061528,.8782358640):
        for M in (64,96): 
            o,h,L,_=css(k2,M); r=np.sort(np.linalg.eigvals(L).real)[::-1][:4]
            for d in (16,24): show('k2 %.4f M %d deg %d rates %s'%(k2,M,d,np.round(r,3)),*tab(o,sl.expm(L*HE),h,h,d))
