"""Analog of the cone condition in the stored four-dimensional periodic systems without growing physical mode (22 of periodic_index, 6 of three_inputs).
Question: is there psi (mod constants) with (-1)^j q(t0+t+jH)>=0 for all t in [0,H], j=0..n-1, q not 0 (q=mass response)? 24 values of t0 per system; one LP each. usage: none"""
import os,sys,glob; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../three_inputs',D+'/../periodic_index']; import numpy as np; from scipy.optimize import linprog; from scipy.integrate import solve_ivp
def run(name,P0,b,a,th,ze,ch,M):
    H=M.H; f0,f1=M.interp(P0),M.interp(b); TH,Z,CH=M.interp(th),M.interp(ze),M.interp(np.c_[th-ze,ch]); n=96
    def rhs(t,X): X=X.reshape(4,4); P=(f0(t)+f1(t))@X[1:]; return np.vstack([X[1]+P[0],X[1]-P[0],X[2:]+M.Jm@P[1:]]).ravel()
    ts=np.linspace(0,H,n+1); S=solve_ivp(rhs,(0,H),np.eye(4).ravel(),rtol=1e-10,atol=1e-12,method='DOP853',t_eval=ts).y.T.reshape(-1,4,4); Mo=S[-1]
    def qrow(t): c=CH(t); return np.array([TH(t)+Z(t),0,0,0])+np.array([-c[1],c[0],c[3],-c[2]])            # q=(th+ze)y-om(psi,chi)
    q0=np.array([qrow(t) for t in ts[:-1]]); w=np.linalg.eigvals(Mo); w=w[np.argsort(-abs(w))]; con=abs(q0@np.array([1.,0,0,0])).max(); out=[]
    Q=[]; X=np.eye(4)
    for j in range(8): Q.append((-1)**j*np.einsum('ni,nij->nj',q0,S[:-1])@X); X=Mo@X
    Q=np.vstack(Q)[:,1:]                                              # constants removed (q of a constant is 0)
    lead=w[abs(abs(w)-1)>1e-3]; print(name,'multipliers',np.round(w,4),'two of largest modulus form a complex pair:',bool(abs(w[0].imag)>1e-6*abs(w[0]))); return [0]*4
    for m in (1,2,3,6):
        c=0
        for i in range(0,n,4):
            A=Q[i:i+m*n].copy(); A/=np.linalg.norm(A,axis=1)[:,None]; r=linprog(np.zeros(3),A_ub=-A,b_ub=np.zeros(len(A)),A_eq=A.mean(0)[None],b_eq=[1.],bounds=(None,None),method='highs'); c+=r.status==0
        out.append(c)
    print(name,'rates',M.fm(w),'| q(const) %.0e | phases (of 24) with a solution over 1,2,3,6 half periods:'%con,out,flush=True); return out
if __name__=='__main__':
    os.environ['N4']='384'; mode=sys.argv[1]; sys.argv=sys.argv[:1]; T=[]
    if mode=='stored':
        import model4 as M
        for f in sorted(glob.glob(D+'/../periodic_index/model4*_ex*.npz')):
            z=np.load(f); ze=z['ze']; a,th,J,ph=M.bg(ze); q=z['cq']*np.log(1+a); wh=z['wh']; w1=M.d(wh); R=w1[:,0]*wh[:,1]-w1[:,1]*wh[:,0]; S=ze**2-a+(th-ze)*M.d(J); wc=(S/R)[:,None]*wh+((q-(th-ze)*J)/R)[:,None]*w1; T.append(run(os.path.basename(f),z['P0'],z['b'],a,th,ze,np.c_[th+ze,wc],M))
    else:
        for f in sorted(glob.glob(D+'/../three_inputs/q1_best*.npz')):
            p=np.load(f)['p']; os.environ['RICH']='1' if len(p)>25 else '0'
            for k in ('q1_opt',): sys.modules.pop(k,None)
            import q1_opt; import model4 as M; r=q1_opt.system(p); a,th,J,ph,ze,q=r['bg']; T.append(run(os.path.basename(f),r['P0'],r['b'],a,th,ze,r['ch'],M))
    print('systems',len(T),'with a solution at some phase over 1,2,3,6 half periods:',(np.array(T)>0).sum(0))
