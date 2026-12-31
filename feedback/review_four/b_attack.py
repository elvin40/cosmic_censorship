"""Targeted search against ATOMS 1.4 (sqrt S convex at all labels), r concave, and against (E) at fixed labels.
S=v-y-r. Along h+t*d: S=S0+S1 t+S2 t^2 (exact jets of s4). G=1-S1^2/(4 S0 S2); sqrt S convex iff S2>=0 and G>=0.
modes: G  : min over labels of G/L0(v) (L0 flux on first cone), h and d both free, amplitude = f*threshold
       r  : min over labels of S2/Q(d), Q = weak-field form of S at the same label (r concave iff >=0)
       F  : weak field: min F4/Q^2, S=Q s^2+F4 s^4 (sqrt S convex along h at next order iff F4>=0), h free
       W  : weak field: min W4/K2^2, 1-e^{-K}=K2 s^2+W4 s^4 at all labels ((E) at fourth order)
       E  : min over labels of kappa/(2(e^K-1)) -1, over L0 ; amplitude = f*threshold
       C  : max over labels of K_s^2/K_ss along s*h (concavity of e^{-K} on lines: <=1) -> objective 1-K1^2/(2K2), over L0
Appends to b_attack.csv, skip if done."""
import sys,os;from s4 import *;from opt import cma;from multiprocessing import get_context;from scipy.interpolate import CubicSpline as CS
z=np.load('../convex_proof_2/echo.npz');EX,EH=z['x'],z['h'];n=12
def mgrid(b,N):
    if b in('log','pul','logp'): return sinhgrid(1.,N,0.,1e-4,.75)
    if b=='edge': return sinhgrid(1.,N,1.,1e-2,.6)
    return lin(1.,N)
def fun(b,c,x):
    """c -> (h,d)"""
    if b=='pul':
        o=[0.,0.]
        for k in range(4): a=np.exp(-6*(1/(1+np.exp(-c[4*k]))));w=a*(.25+.5/(1+np.exp(-c[4*k+1])));p=np.exp(-((x-a)/w)**2);o=[o[0]+c[4*k+2]*p,o[1]+c[4*k+3]*p]
        return o
    if b=='logp':
        # slowly varying log profile with free ends + narrow far pulse
        d1,d2=1e-4*np.exp(2*np.tanh(c[0])),10**(-2+np.tanh(c[1]));p=.5*np.log((x*x+d1*d1)/(x*x+d2*d2))+x*x*(1/(x*x+d1*d1)-1/(x*x+d2*d2));q=np.exp(-((x-.75)/(.03+.1/(1+np.exp(-c[2]))))**2);u=np.exp(-((x-.35)/.1)**2)
        return c[3]*p+c[4]*q+c[5]*u,c[6]*p+c[7]*q+c[8]*u
    if b=='cos': B=np.array([np.cos(np.pi*k*x) for k in range(1,n+1)])
    elif b=='log': B=np.array([np.tanh(np.log((x+1e-9)/c0)/.5) for c0 in np.geomspace(1e-3,.95,n)])
    elif b=='edge': B=np.array([np.exp(-((np.log(1-x+1e-3)-c0)/.35)**2) for c0 in np.linspace(np.log(.004),0,n)])
    elif b[:4]=='echo': e=CS(EX,EH[int(b[4:])])(np.minimum(x,1.));B=np.array([10*e/np.ptp(e)]+[np.cos(np.pi*k*x) for k in range(1,n)])
    return c[:n]@B,c[n:]@B
def dim(b): return 16 if b=='pul' else 9 if b=='logp' else 2*n
def val(c,b,m,f,N,full=0):
    v,vp=mgrid(b,N);h,d=fun(b,c,v);h=np.asarray(h)-h[0];d=np.asarray(d)-d[0];A=abs(h).max()
    if not A>0 or not abs(d).max()>0: return 1e3
    h=h/A;d=d/abs(d).max();i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];g=max(3,N//40);M=(j>=i+g)&(j>=2*g)&(i>0)&(v[None]>(3e-4 if b in('log','pul','logp') else 0))
    ph=np.r_[0,np.cumsum((h[1:]+h[:-1])/2*np.diff(v))];th=np.r_[0,h[1:]-ph[1:]/v[1:]];Lf=np.r_[0,np.cumsum((th[1:]**2/v[1:]+np.r_[0,th[1:-1]**2/v[1:-1]])/2*np.diff(v))];M&=(Lf>1e-3*Lf[-1])[None]
    if m in 'FW':
        KK,SS,Kc,_=run(v,vp,ser(h,0*h),True);KK2,SS2,Kc2,_=run(v,vp,np.r_[h[None],0*h[None],0*h[None]],True)
        Q=SS2 if m=='F' else KK2;q=Q[:,1];y=Q[:,2]-(0 if m=='F' else Q[:,1]**2/2);w=np.where(M&(q>1e-3*q.max(1,keepdims=True)),y/np.where(q>0,q,1)**2*((v[None]-v[i]) if m=='F' else 1),1e9)
    else:
        s=thr(v,vp,h,1e-3 if f<.9 else 1e-4 if f<.995 else 1e-7)*f;h=s*h;th=s*th
        dd=d*s*.3 if m in 'Gr' else h
        KK,SS,Kc,c0=run(v,vp,ser(h,dd,0*h))
        if c0!=-1: return 1e3
        L0=np.r_[0,np.cumsum((th[1:]**2/v[1:]+np.r_[0,th[1:-1]**2/v[1:-1]])/2*np.diff(v))][None]
        if m=='G': S0,S1,S2=SS[:,0],SS[:,1],SS[:,2];w=np.where(M&(L0>1e-9),(1-S1**2/(4*S0*np.maximum(S2,1e-300)))/np.maximum(L0,1e-9),1e9);w=np.where(M&(S2<=0),-1e3,w)
        if m=='r': _,Q,_,_=run(v,vp,ser(0*h,dd,0*h));w=np.where(M,SS[:,2]/np.maximum(Q[:,2],1e-300),1e9)
        if m=='E': w=np.where(M&(L0>1e-9),(KK[:,1]/(2*np.expm1(KK[:,0]))-1)/np.maximum(L0,1e-9),1e9)
        if m=='C': w=np.where(M&(L0>1e-9),(1-KK[:,1]**2/(2*np.maximum(KK[:,2],1e-300)))/np.maximum(L0,1e-9),1e9)
    k=np.unravel_index(np.argmin(np.where(np.isfinite(w),w,1e9)),w.shape)
    return (float(w[k]),float(v[2*k[0]]),float(v[k[1]])) if full else float(w[k])
def job(a):
    b,m,f,sd=a;QC=[1e9];g=np.random.default_rng(sd+31*len(b));D=dim(b);c=g.normal(size=D)
    if b[:4]=='echo': c=.1*c;c[0]=1
    def F(c):
        try:
            n0=161 if b in('log','pul','logp') else 121;q=val(c,b,m,f,n0)
            if q<QC[0]: q=max(q,val(c,b,m,f,n0*3//2//2*2+1));QC[0]=min(QC[0],q)
        except Exception: return 1e3
        return q if np.isfinite(q) else 1e3
    c,y=cma(F,c,.4 if b[:4]!='echo' else .08,GENS,14,sd);np.save('best/%s_%s_%g_%d.npy'%a,c);o=[]
    for N in (241,481,801):
        try:o.append(val(c,b,m,f,N,1))
        except Exception as e:o.append((np.nan,)*3)
    return a,y,o
GENS=250
if __name__=='__main__':
    os.makedirs('best',exist_ok=True);F='b_attack.csv';done={l.split('|')[0] for l in open(F)} if os.path.exists(F) else set()
    B=('cos','log','pul','logp','edge','echo0','echo4');fr={'G':(.3,.8,.99,.9999),'r':(.8,.99,.9999),'E':(.3,.9,.999),'C':(.3,.9,.999),'F':(1,),'W':(1,)}
    J=[(b,m,f,s) for s in range(int(sys.argv[1]),int(sys.argv[2])) for m in 'rCG' for f in fr[m] for b in B];J=[a for a in J if '%s,%s,%g,%d'%a not in done]
    with get_context('spawn').Pool(int(sys.argv[3])) as P,open(F,'a') as fh:
        for a,y,o in P.imap_unordered(job,J): fh.write('%s,%s,%g,%d|%.4g|'%(*a,y)+' ; '.join('%.4g @(%.3g,%.3g)'%q if isinstance(q,tuple) else 'collapsed' for q in o)+'\n');fh.flush()
