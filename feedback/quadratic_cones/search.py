"""Search over weights q=(a0,a1,g,be) for a functional l; objective: largest delta (may be negative) for which a periodic gamma(t) exists. Coarse grids. Results are appended to logs/search_<name>_<kind>.txt and reused.
usage: search.py name kind evals seed"""
from cone import *; import warnings; from scipy.optimize import minimize; warnings.filterwarnings('ignore')
C={'1':(80,9,11,.05),'2':(100,14,10,.02),'3':(140,18,10,.01),'4':(170,22,10,.006),'5':(200,26,10,.003),'32':(180,16,10,.03)}
def Mf(P,gam,s0):
    La,u,d,_=P; g=gam
    def top(S):
        s=S[:,None]; hi=2*(S-La[-2]); a=np.full(len(S),-np.inf); w0=1.; b=hi.copy()
        for it in range(34):
            c=np.where(np.isfinite(a),(a+b)/2,hi-2.**(it-1)) if it<13 else (np.where(np.isfinite(a),a,-1e9)+b)/2   # first expand downward until feasible
            I=1/(g*(2*(s-La)-c[:,None])); r1=I@(u*u); r2=I@(u*d); r3=I@(d*d); neg=(I<0).sum(1); dt=r1*(2*S+r3)-(1+r2)**2; ok=((neg==0)&(dt<0))|((neg==1)&(r1<0)&(dt>0)); a=np.where(ok,c,a); b=np.where(ok,b,c)
        return np.where(np.isfinite(a),a,-1e9-abs(S-s0))
    w=2.
    for _ in range(7):                                       # move the window until the maximum is inside, then refine
        S=np.clip(s0+np.linspace(-w,w,7),-40,40); v=top(S); k=int(v.argmax()); s0=S[k]
        if 0<k<6: w=w/3
        else: w=min(2*w,8)
        if w<.05: break
    return v[k],s0
def closes(P,dt,dl,per=4):
    y=-.05; s=2.; prev=None
    for p in range(per):
        for i in range(len(P)):
            r=dt; c=0
            while r>1e-12 and c<8:
                v,s=Mf(P[i],np.exp(y),s); h=min(r,.15/max(abs(v-dl),1e-9)); h=r if c==7 else h; y=min(y+h*(v-dl),-1e-3); r-=h; c+=1
            if y<-9: return False,y
        if prev is not None and abs(y-prev)<.02: return True,y
        prev=y
    return y>-6,y
def best(b,kind,q,lo=-4.,hi=1.5,it=6):
    try: P,dt=prep(b,kind,q)
    except Exception: return lo
    if not closes(P,dt,lo)[0]: return lo
    for _ in range(it):
        m=(lo+hi)/2
        if closes(P,dt,m)[0]: lo=m
        else: hi=m
    return lo
if __name__=='__main__':
    nm,kind,ne,sd=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); base=nm; G[nm]=(G[nm][0],)+C[nm]; b=Bg(nm); fn=D+'/logs/search_%s_%s.txt'%(nm,kind.replace(':','')); rg=np.random.default_rng(sd); B=(-9,None)
    def F(v):
        a0,a1,lg,be=v
        if not(.0<=a0<=4 and -3<=a1<=3 and -2<=lg<=2.5 and -.9<=be<=4): return 9.
        r=best(b,kind,(a0,a1,np.exp(lg),be,0.)); open(fn,'a').write('%.3f  %.3f %.3f %.3f %.3f\n'%(r,a0,a1,lg,be)); return -r
    X=[(1.5,1.5,0.,2.),(1,1,0,1),(1,0,0,0),(1,0,0,1),(1,-1,.7,0),(2,0,.7,1)] if sd==0 else [(rg.uniform(0,3),rg.uniform(-2,2),rg.uniform(-1,2),rg.uniform(-.5,3)) for _ in range(10)]
    V=[F(x) for x in X]; x0=X[int(np.argmin(V))]; minimize(F,x0,method='Nelder-Mead',options=dict(maxfev=ne,initial_simplex=np.array([x0]+[np.array(x0)+d for d in (np.diag([.5,.5,.5,.5]))])))
    R=np.loadtxt(fn,ndmin=2); print(nm,kind,'best',R[R[:,0].argmax()],flush=True)
