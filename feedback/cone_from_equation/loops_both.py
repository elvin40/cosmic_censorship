"""As loops_search.py, but the objective is the larger of the two leading rates (label at C, label at the center). usage: loops_both.py target rounds seed(-1: loopc, -2: loop2, >=0 random)"""
import sys; A=sys.argv[:]; sys.argv=['x','check']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from loops_search import *
tg,nr,sd=float(A[1]),int(A[2]),int(A[3]); f=D+'/data/loopb_%d.npz'%sd; nm=14; g=Grid(3,12,72); wt=np.repeat(1/(1+np.arange(nm)/3.),2*nk)
def bd(h,k=4):
    J,Jc=ops(g,h)[:2]; r=[]
    for X in (J,Jc):
        e=H/g.n/2; I=np.eye(g.o.nx); W=np.linalg.solve(I-e*X,I+e*X); M=I
        for w in W: M=w@M
        P=np.linalg.matrix_power((M[1:,1:]-M[:1,1:])/20,k); r.append((np.log(np.linalg.norm(P))/k+np.log(20))/H)
    return np.array(r)
if os.path.exists(f): p=np.load(f)['p']
elif sd==-1: p=np.zeros((nm,2,nk)); z=np.load(D+'/data/loopc.npz')['p'].reshape(-1,2,nk); p[:len(z)]=z; p=p.ravel()
elif sd==-2: p=np.load(D+'/../domination/data/loop2.npz')['p'].copy()
else: p=wt*np.random.default_rng(sd).normal(size=nm*2*nk)*(.003 if sd<10 else .01)
def F(q): p=q*wt; h=g.h0+g.basis(p,nm,nk); r1,r2,*_=g.laws(h); return np.r_[10*r1,10*r2,3*np.maximum(bd(h)-tg,0),3e-3*q]
q=p/wt
for c in range(nr):
    r=least_squares(F,q,max_nfev=8); q=r.x if r.nfev>2 else r.x+1e-3*np.random.default_rng(c+1).normal(size=len(q)); np.savez(f+'.tmp.npz',p=q*wt); os.replace(f+'.tmp.npz',f); h=g.h0+g.basis(q*wt,nm,nk); J,Jc=ops(g,h)[:2]
    print(sd,'round',c,'cost %.3e'%r.cost,'laws %.1e'%(abs(F(q)[:2*g.n]).max()/10),'C',np.round(rates(g,J,2)[0],3),'center',np.round(rates(g,Jc,2)[0],3),'|p| %.2f'%np.linalg.norm(q*wt),flush=True)
for G in (Grid(3,16,200),Grid(4,18,400)):
    h=G.h0+G.basis(q*wt,nm,nk); J,Jc,V,b1,a,B,th=ops(G,h); r1,r2,aC,z,t=G.laws(h); FF=G.o.rhs(h); d=G.dt(h,-1)-FF
    print(sd,'CHECK nx %d C %s center %s | kappa %.4f zeta^2 %.4f laws %.1e %.1e f_C [%.2f,%.2f] residual %.2f max a %.2f'%(G.o.nx,np.round(rates(G,J,3)[0],3),np.round(rates(G,Jc,3)[0],3),aC.mean(),(z*z).mean(),abs(r1).max(),abs(r2).max(),(t*t-z*z).min(),(t*t-z*z).max(),np.linalg.norm(d-d[:,:1])/np.linalg.norm(FF-FF[:,:1]),a.max()),flush=True)
