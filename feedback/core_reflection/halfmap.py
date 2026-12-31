"""Half-period map on the cone, modulo the shift v:
 K = { psi : for some c, psi'=psi-c v satisfies S(psi')>=0 on (0,1] and N(psi')<=M m(psi') for x>=kx*rc },  S=e(2 th x psi_x+lam N), lam=4 smoothstep(log X;-.7,.3).
Exact image test: for functionals l_i with v_i>0>v_j the pair combination must be >=0 on K (linear programs, generators from the nodes). q gain: min q(image)/q(psi).
usage: keys deltas M kx lam"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); from coop import *
YC,NG,WD=.1,int(os.environ.get('NG','60')),float(os.environ.get('WD','.12'))   # generators: S/x = Gaussian bumps of width WD in log x, centers from YC*rc to 1
XC=float(os.environ.get('XC','.3'))   # image constraints at x<XC*rc are not tested (S is not resolved there)
def ops(c,i,lam):
    s=c.s; c.setN(i); e=np.sign(s.th[i][-1]); o=s.x>0; X=np.log(np.maximum(s.x,1e-9)/c.rc[i]); N=c.Nop; m=c.J@N; S=e*2*(s.th[i]*s.x)[:,None]*s.o.D+lam(X)[0][:,None]*N
    return S,N,m
def test(c,d,lam,M,kx,verbose=1,k=1,sub=1):
    s=c.s; i=c.ph(d); S,N,m=ops(c,i,lam); ix=c.ix; x=s.x[ix]; x1=kx*c.rc[i]; v=shift(s,i); Q=np.linalg.matrix_power(c.map(i),k) 
    u=x>=x1; F=np.vstack([S[ix]/x[:,None],(M*m-N)[ix][u]]); F/=abs(F).max(1)[:,None]; P=np.linalg.pinv(np.vstack([F[:len(ix)],s.mean]),rcond=1e-6)[:,:len(ix)]; yc=np.geomspace(max(YC*c.rc[i],x[1]),1.,NG); W=np.exp(-.5*(np.log(x[:,None]/yc[None])/WD)**2); P=P@(W/abs(F[:len(ix)]@P@W).max(0)); far=np.where(np.r_[x>=XC*c.rc[i],np.ones(u.sum(),bool)])[0]
    # coordinates: s_j>=0 values of S/x at nodes -> psi=P s
    A=-F[len(ix):]@P; T=F@Q@P; fv=F@v; fv/=abs(fv).max(); one=(s.mean@N)@P; q1=(s.mean@N)@Q@P
    lp=lambda g:linprog(g/abs(g).max(),A_ub=A,b_ub=np.zeros(len(A)),A_eq=one[None]/abs(one).max(),b_eq=[1.],bounds=(0,None),method='highs')
    print('   min over generators of q: %.2e, of q after H: %.2e; generators (y) with negative q after H:'%((one/abs(one).max()).min(),(q1/abs(q1).max()).min()),np.round(yc[q1<0],3) if verbose else ''); r=lp(q1); g=r.fun*abs(q1).max()/abs(one).max() if r.status==0 else np.nan
    if r.status: print("LP status",r.status,r.message[:90],"min one %.2e max %.2e"%(one.min(),one.max()))
    pos=far[fv[far]>1e-4]; neg=far[fv[far]<-1e-4]; zer=far[abs(fv[far])<=1e-4]; worst=(9,0,0); bad=0; cnt=0; fail=0
    w,V=np.linalg.eig(Q); r0=V[:,w.real.argmax()].real; r0*=np.sign(s.mean@N@r0); t0=F@r0*1.
    lab=lambda a:('S' if a<len(ix) else 'M')+'%.3f'%(x[a] if a<len(ix) else x[u][a-len(ix)])
    L=[(a,None) for a in zer]+[(a,b) for a in pos[::sub] for b in neg[::sub]]
    for a,b in L:
        f=T[a] if b is None else T[a]*abs(fv[b])+T[b]*fv[a]
        cnt+=1
        if (f>=0).all(): continue
        r=lp(f)
        if r.status: r=linprog(f/abs(f).max(),A_ub=A,b_ub=np.zeros(len(A)),A_eq=one[None]/abs(one).max(),b_eq=[1.],bounds=(0,None),method='highs-ipm')
        if r.status: fail=fail+1; continue
        val=r.fun
        if not val>=-1e-7: bad+=1; worst=min(worst,(val,lab(a),lab(b) if b is not None else '-'))
    # mode: interval of c
    lo=max([-t0[a]/-fv[a] if 0 else (-9e9) for a in pos],default=0); hi=min(t0[pos]/fv[pos]) if len(pos) else np.inf; lo=max(t0[neg]/fv[neg]) if len(neg) else -np.inf
    rate=np.log(g)/(k*c.H) if g>0 else np.nan
    print(('INVALID (generators not resolved: singular matrix) ' if (one/abs(one).max()).min()<-1e-3 else '')+'sol %s d %.2f M %.2f x1 %.3f | constraints %d pairs %d | unsolved %d | image outside: %d worst %s | gain rate>=%.3f (true %.3f) | mode in cone: %s (c-interval %.3g %.3g, min zero-class %.1e)'%(c.key,d,M,x1,len(F),cnt,fail,bad,worst if bad else '-',rate,np.log(abs(c.w[0]))/c.H,lo<=hi and (t0[zer]>=-1e-9).all(),lo,hi,t0[zer].min() if len(zer) else 0),flush=True); return bad
if __name__=='__main__':
    ds=[float(q) for q in sys.argv[2].split(',')]; Ms=[float(q) for q in sys.argv[3].split(',')]; kx=[float(q) for q in sys.argv[4].split(',')]; lam=step(*(float(q) for q in sys.argv[5].split(',')))
    for key in sys.argv[1].split(','):
        c=CN(key); c.key=key; sgn=c.sg; m0=c.map; 
        for d in ds:
            for M in Ms:
                for kk in kx: test(c,d,lam,M,kk,sub=3)
