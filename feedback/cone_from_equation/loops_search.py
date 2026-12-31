"""Search: loops h(t+H)=-h(t) that satisfy both laws on C and have a small leading rate of the linearized operator with the label fixed at the CENTER. Method of domination/loops.py part 2 and loops2.py, only the operator is changed.
Checkpoint data/loopc.npz after each round (resumes). usage: loops_search.py target rounds | check"""
from loops_c import *
f=D+'/data/loopc.npz'; nm,nk=10,12
def pw(g,h,k=4):
    J=ops(g,h)[1]; e=H/g.n/2; I=np.eye(g.o.nx); W=np.linalg.solve(I-e*J,I+e*J); M=I
    for w in W: M=w@M
    P=np.linalg.matrix_power((M[1:,1:]-M[:1,1:])/20,k); return (np.log(np.linalg.norm(P))/k+np.log(20))/H
p=np.load(f)['p'] if os.path.exists(f) else np.zeros(nm*2*nk)
if sys.argv[1]!='check':
    tg=float(sys.argv[1]); g=Grid(3,12,72); wt=np.repeat(1/(1+np.arange(nm)/3.),2*nk)
    def F(q):
        p=q*wt; h=g.h0+g.basis(p,nm,nk); r1,r2,*_=g.laws(h); return np.r_[10*r1,10*r2,3*max(pw(g,h)-tg,0),3e-3*q]
    q=p/wt
    if not q.any(): q=q+1e-4*np.random.default_rng(0).normal(size=len(q))
    for c in range(int(sys.argv[2])):
        r=least_squares(F,q,max_nfev=8); q=r.x if r.nfev>2 else r.x+1e-3*np.random.default_rng(c+1).normal(size=len(q)); np.savez(f+'.tmp.npz',p=q*wt); os.replace(f+'.tmp.npz',f); h=g.h0+g.basis(q*wt,nm,nk)
        print('round',c,'cost %.3e'%r.cost,'laws %.1e'%(abs(F(q)[:2*g.n]).max()/10),'bound %.3f'%pw(g,h),'center label',np.round(rates(g,ops(g,h)[1],4)[0],3),'|p| %.2f'%np.linalg.norm(q*wt),flush=True)
    p=q*wt
for g in (Grid(3,16,200),Grid(4,18,400)):
    h=g.h0+g.basis(p,nm,nk); J,Jc,V,b1,a,B,th=ops(g,h); r1,r2,aC,z,t=g.laws(h); F=g.o.rhs(h); d=g.dt(h,-1)-F; e=np.linalg.norm(d-d[:,:1])/np.linalg.norm(F-F[:,:1]); W=g.dt(h,-1)+g.o.x*(h@g.o.D.T)
    print('CHECK nx %d n %d label center %s | label C %s | kappa %.4f <zeta^2> %.4f laws on C %.1e %.1e | f_C [%.2f,%.2f] theta_C [%.2f,%.2f] | residual inside %.2f shift defect %.2f max a %.2f'%(g.o.nx,g.n,np.round(rates(g,Jc)[0],3),np.round(rates(g,J)[0],3),aC.mean(),(z*z).mean(),abs(r1).max(),abs(r2).max(),(t*t-z*z).min(),(t*t-z*z).max(),t.min(),t.max(),e,abs(V-W).max()/abs(W).max(),a.max()),flush=True)
