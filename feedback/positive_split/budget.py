"""Tasks 2 and 4. Per solution, one half period (zero drift) or period (drift), all in the label of the center.
Saves data/b_<name>.npz (skip if present) and prints from it. usage: budget.py names"""
from ker import *; from scipy.interpolate import BSpline; from scipy.optimize import linprog
def splines(o,m=70):
    s=np.arcsinh(o.x/o.eps); s=s/s[-1]; k=3; t=np.r_[[0]*k,np.linspace(0,1,m-k+1),[1]*k]; return np.nan_to_num(BSpline(t,np.eye(m),k)(np.minimum(s,1-1e-13)))
class Lp:                                                  # controls: K=1/3, loops that do not solve the field equation
    def __init__(b,nm):
        import full; b.nm=nm; b.sg0=-1.
        if nm=='k13':
            sys.path[:0]=[D+'/../cone_from_equation']; from kernel import selfsim
            b.o=o=full.S(9,12,12,.3,X1=1.); x,th,a,B,sg=selfsim(1/3); hx=sg/x; P=np.polynomial.Chebyshev.fit(np.r_[0,x[:-5]],np.r_[hx[0],hx[:-5]],24,domain=[0,1]); h=P.integ()(o.x); at=lambda s:(h-h[0])[None]; b.H,b.n=2.,200
        else:
            sys.path[:0]=[D+'/../domination']; import loops; b.H=loops.H; b.n=200; g=loops.Grid(4,16,4); b.o=g.o
            def at(s):
                g.tm=np.atleast_1d(s); g.h0=np.real(np.exp(1j*np.pi*np.outer(g.tm,loops.kf))@loops.cf)@loops.Ch.chebvander(2*g.o.x-1,loops.nx0-1).T
                if nm=='half': return .5*g.h0
                f,nmn={'loop3':(D+'/../domination/data/loop3.npz',(28,12)),'loopb':(D+'/../cone_from_equation/data/loopb_-1.npz',None)}[nm]; p=np.load(f)['p']; nk=12; return g.h0+g.basis(p,*(nmn or (len(p)//(2*nk),nk)))
        b.x=b.o.x; b.dt=b.H/b.n; b.q=Quad(b.o); b.rc=np.ones(b.n); b.c=type('c',(),{})(); b.c.at=at
        if nm!='k13':
            B0=np.array([b.o.fields(at(i/b.n))[2][0,0] for i in range(b.n)]); t=np.arange(b.n)*b.dt; w=B0*np.exp(-t)*b.dt; I=np.r_[0,np.cumsum(w)]; b.rc=(I[-1]/(1-np.exp(-b.H))-I[:-1])*np.exp(t)
    ops=Bg.ops
def mk(nm): return Lp(nm) if nm in ('k13','half','loop3','loopb') else Bg(nm)
def run(nm):
    f=D+'/data/b_%s.npz'%nm
    if os.path.exists(f): return dict(np.load(f))
    b=mk(nm); x=b.x; n=b.n; o=b.o; one=np.ones(len(x)); S=[]
    for i in range(n):
        O=b.ops(i+.5); F=O['f']; z=x>.02*b.rc[i]; neg=(F['th']**2<F['mu'])&z; th=F['th'][z]; hz=(th[1:]*th[:-1]<0).any(); k=O['k']; kn=np.maximum(-k,0); kp=np.maximum(k,0); a=F['a']
        qm=O['Km']@one; qmu=O['Kmu']@one; rest=b.q.mat(np.maximum(-(k+3*a[1:,None]*b.q.M[1:]),0),F)@one; rs=np.minimum(b.rc[i]/np.maximum(x,1e-300),1); T0=2*a*F['B']*o.xi-1
        q1=((O['Km']@rs)/rs).max(); j=qm.argmax(); jm=qmu.argmax()
        S.append([F['mu'].max(),neg.any(),hz,x[neg].min() if neg.any() else np.nan,x[neg].max() if neg.any() else np.nan,qm.max(),x[j],qmu.max(),x[jm],rest.max(),q1,qmu[-1],a[-1],T0.max(),((O['K']+O['Km'])@one).max(),(F['B'][1:]/x[1:])[x[1:]>=.999].min()])
    S=np.array(S); nz=S[:,1]>0
    # start of the interval in which theta^2<mu somewhere (cyclic)
    st=[i for i in range(n) if nz[i] and not nz[i-1]]; L=[]
    for i in st:
        j=i
        while nz[j%n] and j-i<n: j+=1
        L.append(j-i)
    i1=st[int(np.argmax(L))] if st else 0; m1=max(L) if L else n
    # evolution from i1 over two (half) periods: full flow U and U_{P+Q}, U_P on splines and on 1
    Sp=splines(o); E=np.c_[one,Sp]; Y={k:E.copy() for k in ('u','p','q','r')}; lg={k:0. for k in Y}; rec=[]; ridx=[]; gr=[]
    N=2*n; samp=set(np.unique(np.round(np.linspace(0,N,81)).astype(int)))|{m1}
    for r in range(N):
        O=b.ops(i1+r+.5); A=O['T']+O['K']
        for k,M in (('u',A),('p',A+O['Km']),('q',A+2*O['Km']),('r',A+O['Kmu'])): Y[k]=cn(M,b.dt,Y[k])
        for k in Y: s=abs(Y[k]).max(); Y[k]/=s; lg[k]+=np.log(s)
        if r+1 in samp: rec.append(np.stack([Y[k] for k in 'upqr']).astype(np.float32 if False else float)[:,::2]); ridx.append(r+1); gr.append([lg[k] for k in 'upqr'])
        if r+1 in (n,2*n): gr[-1]=[lg[k] for k in 'upqr']; 
    d=dict(S=S,i1=i1,m1=m1,H=b.H,n=n,x=x,xr=x[::2],E=E[::2],rec=np.array(rec),ridx=np.array(ridx),gr=np.array(gr),rc=b.rc,one=np.array([1.])); np.savez(f+'.tmp.npz',**d); os.replace(f+'.tmp.npz',f); return d
def feas(d,js,G=None,R=1e3,jend=None):
    """coefficients c in [1,R] of the splines with U e>=0 at the samples js (margin maximized); with G: also G*Ue-U_+e>=0 at sample jend"""
    A=[]; 
    for j in js: M=d['rec'][j,0][:,1:]; A.append(M/abs(M).sum(1)[:,None])
    if G is not None: u=d['rec'][jend,0][:,1:]; q=d['rec'][jend,2][:,1:]*np.exp(d['gr'][jend,2]-d['gr'][jend,0]); M=G*u-q; A.append(M/abs(M).sum(1)[:,None])
    A=np.vstack(A); m=A.shape[1]; r=linprog(np.r_[np.zeros(m),-1],A_ub=np.c_[-A,np.ones(len(A))],b_ub=np.zeros(len(A)),bounds=[(1,R)]*m+[(None,1)],method='highs')
    return (-r.fun,r.x[:-1]) if r.status==0 else (-1,None)
if __name__=='__main__':
    for nm in sys.argv[1:]:
        d=run(nm); S,H,n,m1,i1=d['S'],float(d['H']),int(d['n']),int(d['m1']),int(d['i1']); dt=H/n; g=d['gr']; ri=d['ridx']; nz=S[:,1]>0; hz=S[:,2]>0; print('==== %s H %.4f'%(nm,H))
        print(' sup mu %.4f | time with theta^2<mu somewhere %.3f, with a zero of theta %.3f | region x in [%.2e,%.3f], median length in log x %.2f, longest %.2f'%(S[:,0].max(),nz.sum()*dt,hz.sum()*dt,np.nanmin(S[:,3]),np.nanmax(S[:,4]),np.nanmedian(np.log(S[:,4]/S[:,3])),np.nanmax(np.log(S[:,4]/S[:,3]))))
        I=lambda c,m:S[m,c].sum()*dt; al=np.ones(n,bool)
        for t,c in (('minimal Q, weight 1',5),('2m/r term 3a w/x, weight 1',7),('negative part left after removal of the 2m/r term',9),('minimal Q, weight min(1,rho_c/x)',10)): print(' %-52s sup %.3f | int over: zero of theta %.3f; theta^2<mu %.3f; rest %.3f; all %.3f'%(t,S[:,c].max(),I(c,hz),I(c,nz),I(c,~nz),I(c,al)))
        jx=S[:,5].argmax(); print(' sup of Q attained at x=%.3e = %.2f rho_c, step %d of %d'%(S[jx,6],S[jx,6]/d['rc'][jx],jx,n)); print(' 2m/r term at C: int %.3f = 1.5*int a_C %.3f | min of sup Q over time %.3f'%(I(11,al),1.5*I(12,al),S[:,5].min()))
        a=[j for j in range(len(ri)) if ri[j]==n][0]; z=len(ri)-1; lam=(g[z]-g[a])/H; print(' rates: P-Q %.4f  P %.4f  P+Q %.4f  flow without the 2m/r term %.4f | (rate(P+Q)-rate(P-Q))H/2 = %.3f'%(*lam,(lam[2]-lam[0])*H/2))
        jp=[j for j in range(len(ri)) if ri[j]==m1][0]; pos=[(d['rec'][j,0][:,0].min()>0) for j in range(len(ri))]; f=next((ri[j]*dt for j in range(len(ri)) if not pos[j]),np.inf); print(' p=1 at the start of the passage: loses positivity at time %.3f (passage length %.3f)'%(f,m1*dt))
        for R in (1e2,1e4):
            lo,hi=-1,len(ri)-1
            while hi>lo:
                q=(lo+hi+1)//2
                if feas(d,range(q+1),R=R)[0]>1e-7: lo=q
                else: hi=q-1
            print(' ratio R=%.0e: a positive solution exists from the start of the passage up to time %.3f (of 2H=%.3f)'%(R,ri[lo]*dt if lo>=0 else 0,2*H))
            G=None
            if feas(d,range(jp+1),R=R)[0]>1e-7:
                l,h=0.,20.
                for _ in range(16):
                    q=(l+h)/2
                    if feas(d,range(jp+1),np.exp(q),R,jp)[0]>1e-9: h=q
                    else: l=q
                G=h
            print('   smallest log G with U_{P+Q}e<=G U e at the end of the passage:',G,flush=True)
