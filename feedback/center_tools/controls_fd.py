"""Controls for the hypotheses (positive mass response through the passage; growth above rate 1) in the 28 stored four-dimensional systems, and K=1/3.
For each system: rates modulo the constant and the shift; and over j half periods, largest rate log(q(t0+jH)/q(t0))/(jH) over all psi with sigma^i q>=0 on the whole window (24 phases t0; linear programs; inf = q(t0) may vanish)."""
import os,sys,glob; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../three_inputs',D+'/../periodic_index']; import numpy as np; from scipy.optimize import linprog; from scipy.integrate import solve_ivp
def run(name,P0,b,a,th,ze,ch,M):
    H=M.H; f0,f1=M.interp(P0),M.interp(b); TH,Z,CH=M.interp(th),M.interp(ze),M.interp(np.c_[th-ze,ch]); n=96
    def rhs(t,X): X=X.reshape(4,4); P=(f0(t)+f1(t))@X[1:]; return np.vstack([X[1]+P[0],X[1]-P[0],X[2:]+M.Jm@P[1:]]).ravel()
    ts=np.linspace(0,H,n+1); S=solve_ivp(rhs,(0,H),np.eye(4).ravel(),rtol=1e-10,atol=1e-12,method='DOP853',t_eval=ts).y.T.reshape(-1,4,4); Mo=S[-1]
    def qrow(t): c=CH(t); return np.array([TH(t)+Z(t),0,0,0])+np.array([-c[1],c[0],c[3],-c[2]])
    q0=np.array([qrow(t) for t in ts]); kap=a.mean(); w,V=np.linalg.eig(Mo); r=np.log(abs(w))/H; js=int(abs(w+np.exp((1-kap)*H)).argmin()); jc=int(abs(w-1).argmin()) if abs(w-1).min()<abs(w+1).min() else int(np.argmin(abs(V[1:]).max(0)/abs(V).max(0))); rest=[r[j] for j in range(4) if j not in (js,jc)]
    Q=[]; X=np.eye(4)
    for j in range(8): Q.append((-1)**j*np.einsum('ni,nij->nj',q0[:-1],S[:-1])@X); X=Mo@X
    Q=np.vstack(Q)[:,1:]; out=[]
    for m in (1,2,3,6):
        best=-np.inf
        for i in range(0,n,4):
            A=Q[i:i+m*n+1]; s=np.linalg.norm(A,axis=1)[:,None]; R=linprog(-A[-1]/s[-1],A_ub=-A/s,b_ub=np.zeros(len(A)),A_eq=A[:1]/s[0],b_eq=[1.],bounds=(None,None),method='highs')
            if R.status==0: best=max(best,np.log(-R.fun*s[-1,0]/s[0,0])/(m*H) if R.fun<0 else -np.inf)
            elif R.status==3: best=np.inf
        out.append(best)
    print(name,'kappa %.3f shift rate %.3f | rates modulo constant and shift %s | largest rate of a response of constant sign over 1,2,3,6 half periods (-inf: none exists): %s'%(kap,r[js],np.round(rest,3),' '.join('%.2f'%v for v in out)),flush=True); return max(rest),out
if __name__=='__main__':
    os.environ['N4']='384'; mode=sys.argv[1]; sys.argv=sys.argv[:1]; T=[]
    if mode=='stored':
        import model4 as M
        for f in sorted(glob.glob(D+'/../periodic_index/model4*_ex*.npz')):
            z=np.load(f); ze=z['ze']; a,th,J,ph=M.bg(ze); q=z['cq']*np.log(1+a); wh=z['wh']; w1=M.d(wh); R=w1[:,0]*wh[:,1]-w1[:,1]*wh[:,0]; S=ze**2-a+(th-ze)*M.d(J); wc=(S/R)[:,None]*wh+((q-(th-ze)*J)/R)[:,None]*w1; T.append(run(os.path.basename(f),z['P0'],z['b'],a,th,ze,np.c_[th+ze,wc],M))
    elif mode=='optimized':
        for f in sorted(glob.glob(D+'/../three_inputs/q1_best*.npz')):
            p=np.load(f)['p']; os.environ['RICH']='1' if len(p)>25 else '0'; sys.modules.pop('q1_opt',None)
            import q1_opt; import model4 as M; r=q1_opt.system(p); a,th,J,ph,ze,q=r['bg']; T.append(run(os.path.basename(f),r['P0'],r['b'],a,th,ze,r['ch'],M))
    else:
        sys.path[:0]=[D+'/../core_reflection']; from label import *; CASES['K13']='K13 80 8 10 .05'; c=CN('K13'); s=c.s; Q=c.map(0)*abs(c.w[0]); print('K=1/3: rates',np.round(np.log(abs(c.w[:6]))/c.H,3),'kappa %.3f: largest rate modulo the shift'%s.kap,'%.3f'%(np.sort(np.log(abs(c.w))/c.H)[::-1][1])); x=np.geomspace(.02,1,400); ev=s.o.ev(x); th=ev@s.th[0]; ze=ev@(-(s.o.I@((s.B[0]*s.th[0])*s.o.xi))/s.B[0]); P2=th**2-ze**2; print('   mass perturbation of the shift: theta^2-zeta^2 on (0,1] min/x^3.. %.3e max %.3f, one sign: %s'%(P2.min(),P2.max(),(P2>0).all())); sys.exit()
    print(len(T),'systems | max of the rates modulo the shift: %.3f (needed: > 1)'%max(t[0] for t in T),'| systems with a response of constant sign over 1,2,3,6 half periods:',(np.array([t[1] for t in T])>-np.inf).sum(0),flush=True)
