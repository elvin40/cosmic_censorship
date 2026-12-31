"""Search omega(phi,a), even in phi, with  L omega >= (a-1) + c  for all |phi|<=M, |phi+theta|<=M, |phi-zeta|<=M, 0<=a<=4M^2.
L omega = (omega_t)_s+(a-1)omega_t ; phi_s=th, phi_t=ze, a_s=k(th^2-a), a_t=k(a-ze^2), ze_s=th-a ze, k=1+a.
Tensor basis: phi^(2i) x B-splines in y=log(1+a). maximise c, |coef|<=big. Then test on a finer random set."""
import sys,numpy as np; from scipy.interpolate import BSpline; from scipy.optimize import linprog
M=float(sys.argv[1]); nphi=int(sys.argv[2]); ny=int(sys.argv[3]); big=float(sys.argv[4]); amax=float(sys.argv[5]) if len(sys.argv)>5 else 4*M*M
Y=np.log1p(amax); kn=np.r_[[0]*3,np.linspace(0,Y,ny-2),[Y]*3]; nb=len(kn)-4
def rows(ph,a,th,ze):
    k=1+a; y=np.log1p(a); f=ph/M
    P=[[f**(2*i) for i in range(nphi)],[2*i*f**max(2*i-1,0)/M for i in range(nphi)],[2*i*(2*i-1)*f**max(2*i-2,0)/M**2 for i in range(nphi)]]
    B=[np.nan_to_num(BSpline.design_matrix(np.clip(y,0,Y),kn,3).toarray())]+[np.array([BSpline(kn,np.eye(nb)[j],3).derivative(d)(y) for j in range(nb)]).T for d in (1,2)]
    # in y=log k: y_t=a-ze^2, y_s=th^2-a
    yt=a-ze**2; ys=th**2-a; yts=k*(th**2-a)-2*ze*(th-a*ze)
    out=[]
    for i in range(nphi):
        F,F1,F2=[P[d][i][:,None] for d in range(3)]; c=lambda v:v[:,None]
        wt=F1*c(ze)*B[0]+F*B[1]*c(yt)
        wts=F2*c(th*ze)*B[0]+F1*c(th-a*ze)*B[0]+F1*B[1]*c(ys*ze+th*yt)+F*B[2]*c(ys*yt)+F*B[1]*c(yts)
        out.append(wts+c(a-1)*wt)
    return np.hstack(out)
def pts(n,r,edge=.5):
    e=lambda:np.where(r.random(n)<edge,r.integers(0,3,n)/2,r.random(n)); ph=M*e(); th=-M-ph+2*M*e(); ze=ph-M+2*M*e(); a=np.expm1(Y*np.where(r.random(n)<.1,0,r.random(n)))
    q=r.random(n)<.25; th=np.where(q,(M-ph)*r.random(n)**2*np.sign(r.random(n)-.5),th); ze=np.where(q,(M-ph)*r.random(n)**2*np.sign(r.random(n)-.5),ze); return ph,a,th,ze
r=np.random.default_rng(0); S=list(pts(4000,r)); N=nphi*nb
for it in range(int(sys.argv[6]) if len(sys.argv)>6 else 25):
    A=rows(*S); sc=np.maximum(1,abs(A).max(1)/50)
    res=linprog(np.r_[np.zeros(N),-1],A_ub=np.c_[-A,np.ones(len(A))]/sc[:,None],b_ub=(1-S[1])/sc,bounds=[(-big,big)]*N+[(None,1)],method='highs')
    if res.status: print('status',res.message); break
    x,c=res.x[:-1],res.x[-1]; T=pts(200000,r); v=rows(*T)@x-(T[1]-1); w=np.argsort(v)[:1500]; print('it',it,'c(LP) %.4f'%c,'min on test %.4f'%v.min(),'at',[round(float(t[w[0]]),3) for t in T],'max|coef| %.1f'%abs(x).max(),flush=True)
    if c<=1e-6 or v.min()>.5*c: break
    S=[np.r_[p,t[w]] for p,t in zip(S,T)]
np.save('/tmp/om_%g.npy'%M,x)
