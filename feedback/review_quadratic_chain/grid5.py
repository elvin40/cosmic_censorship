"""Source of the disagreement 0.758 / 0.811 (solution 5, same state file s5B, two x grids of the reviewed code): the weight of the FIRST cone. usage: CACHE=... SG=.15 FL=1e-3 grid5.py"""
import os,sys; sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../quadratic_join']
from moving import *
H={}; W0={}; We={}
for nm in ('5','5f'):
    s=H[nm]=Hp(nm,96); b=s.b; ke=int(np.argmin(abs(s.tau+2))); W0[nm]=weight_e(b,s.F[0],'rv',s.B[0],dict(v=s.v[0])); We[nm]=weight_e(b,s.F[ke],'rv',s.B[ke],dict(v=s.v[ke])); X=b.x/s.F[0]['rc']; i=np.r_[1:b.N]
    print(nm,'weight of the first cone at X=',' '.join('%.2g:%.3g'%(x,np.interp(x,X,W0[nm])) for x in (.02,.05,.1,.2,.5,1,2,5,10,20,50,100,200)),'| negative density near C etc., sum|B| share x<.1rc %.1e'%(abs(s.B[0][X<.1]).sum()/abs(s.B[0]).sum()))
    d0=s.B[0]/b.Q; print('   nodal density b/Q against its spline fit at k=0: relative L2 difference %.2f'%(np.linalg.norm((d0-dens(b,s.F[0],s.B[0]))[1:-1]*b.Q[1:-1]**.5)/np.linalg.norm(d0[1:-1]*b.Q[1:-1]**.5)))
for nm in ('5','5f'):
    s=H[nm]; b=s.b; R=s.R; K=s.K; X=b.x/s.F[0]['rc']; S=np.eye(b.N)
    for r in range(ke,K): S=s.S[r]@S
    for src in ('5','5f'):
        o=H[src]; Xo=o.b.x/o.F[0]['rc']; w=np.exp(np.interp(np.log(np.maximum(X,1e-9)),np.log(Xo[1:-1]),np.log(np.maximum(W0[src][1:-1],1e-300)))); w[0]=w[-1]=0
        f0=Fw(b,s.F[0],w); fe=Fw(b,s.F[ke],We[nm]); axv=lambda F_,B:un(F_.pr(np.where(F_.r>0,B/np.where(F_.r>0,F_.r,1),0)))
        for g in (.67,): z=nxt(*pieces(R,fe,f0,S,50,axv(fe,s.B[ke]),axv(f0,s.B[0])),g)[0]; print('grid %s, first weight from grid %s: entry constant %.2f -> %.3f'%(nm,src,g,np.exp(z)),flush=True)
print('axis of the FIRST cone from the spline fit of the density instead of the nodal values (weight unchanged)')
for nm in ('5','5f'):
    s=H[nm]; b=s.b; R=s.R; S=np.eye(b.N)
    for r in range(ke,s.K): S=s.S[r]@S
    f0=Fw(b,s.F[0],W0[nm]); fe=Fw(b,s.F[ke],We[nm]); axv=lambda F_,B:un(F_.pr(np.where(F_.r>0,B/np.where(F_.r>0,F_.r,1),0))); a0=axv(f0,s.B[0])
    for m in (40,60,90):
        a1=axv(f0,b.Q*dens(b,s.F[0],s.B[0],m)); print('grid %s, %d splines: cos2(nodal axis, smoothed axis) %.3f; entry constant 0.67 -> %.3f'%(nm,m,(a0@a1)**2,np.exp(nxt(*pieces(R,fe,f0,S,50,axv(fe,s.B[ke]),a1),.67)[0])),flush=True)
