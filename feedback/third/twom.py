"""two.py with the time coordinate sigma = proper time at the center (fixed map t(sigma)=sigma-m(sigma), from a dn.py run). t=-log r_C. Everything else as in two.py.
args: dnfile out Klist xm [start file]"""
from to2 import *
class TwoM(Two):
    def __init__(s,K,mp=None,ln=None,**k):
        super().__init__(K,ln=None,**k); s.mp=mp; j=np.arange(len(mp)); w=np.where(j==0,1.,2.); E=np.exp(2j*np.pi*np.outer(s.tau,j))
        s.ts=s.tau-np.real(E@(w*mp)); s.W=1-np.real(E@(w*mp*2j*np.pi*j)); s.D=s.D/s.W[:,None]; s.DE=s.DE/s.W[:,None]
        s.setlines(ln); s.Xt=s.Xt/s.W[:,None]
    def info(s,u):
        i=super().info(u); a=s.cone((s.Od@u[s.iB])[:,None],u[-1])[4][:,0]; i['a']=(a*s.W).mean(); return i
AL=float(os.environ.get('AL','.5'))
def ref2(u,ns=80,nt=128,nk=60,al=None):
    """lines = lines w=const of the dn solution, labeled by sg=exp(-(1-<a>)w); y=1-x is a smooth function of sg at C"""
    K=(len(u)-1)//2; s=DN(K,nt,ymatch=.3,oC=12,w0=1e-3); c,H=u[:-1],np.exp(u[-1]); w1,w2=s.lines(c,H); L=s.march(c[:,None],np.array([H]),[w2]); q=s.cone(L[-1][...,0],H); a=q['am']
    cc=np.cos(np.pi*np.arange(ns)[::-1]/(ns-1)); sg=(1+cc)/2; w=-np.log(sg[1:-1])/(1-a); o=np.argsort(w); wm=min(w2+8,w[o][-1]+1); Y=s.march(c[:,None],np.array([H]),list(np.minimum(w[o],wm))+[wm]); q=s.cone(Y[-1][...,0],H); X=np.zeros((ns,nt)); X[0]=1; y=np.array([1-z[0,:,0]/q['XC'] for z in Y[:-1]]); X[1+o]=1-y
    al=AL if al is None else al; lx=np.log(q['XC'])/H; e2=lambda f,t:np.real(np.exp(2j*np.pi*np.outer(t,s.k))@np.fft.fft(f,axis=0)/nt); eo=lambda f,t:np.real(np.exp(1j*np.pi*np.outer(t,2*s.k+1))@np.fft.fft(f*np.exp(-1j*np.pi*s.tau))/nt)
    sig=s.tau; T=sig.copy()                                                         # sigma=tau-(1-al)*lx(tau), between t (al=0) and tau (al=1)
    for _ in range(4000): T=T+.3*(sig-(T-(1-al)*e2(lx,T)))
    assert abs(sig-(T-(1-al)*e2(lx,T))).max()<1e-9
    X=e2(X.T,T).T; lx=al*e2(lx,T); q['h0']=eo(s.Od@c,T); q['N']=1/e2(q['bC'],T); q['F']=eo(q['F'],T)
    C=np.fft.fft(X,axis=1)[:,:nk].T/nt; V=np.cos(np.outer(np.arccos(cc),np.arange(ns))); return (np.linalg.inv(V)@C.T).T,np.fft.fft(lx)[:40]/nt,H,q['N'],q['F'],q
def start(s,u,N,F,h0):                                          # u: dn solution; N,F on the grid of 128 points
    return s.guess(None,h0,N,F,np.exp(u[-1]))
def loadm(f,**k): z=np.load(f); return TwoM(int(z['K']),mp=z['mp'],ln=z['ln'],xm=k.pop('xm',float(z['xm'])),**k),z['u']
if __name__=='__main__':
    dnf,out,Ks,xm=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]); d=np.load(dnf)['u']; kp=None
    if len(sys.argv)>5: z=np.load(sys.argv[5]); ln,mp,kp,u=z['ln'],z['mp'],int(z['K']),z['u']
    else: ln,mp,H,N,F,q=ref2(d); print('tails',abs(ln)[-3:].max(),abs(ln)[:,-3:].max(),abs(mp[-3:]).max(),flush=True)
    for K in map(int,Ks.split(',')):
        s=TwoM(K,mp=mp,ln=ln,xm=xm); v=start(s,d,N,F,q['h0']) if kp is None else Two(kp).resample(u,K); fn='sol/%s_K%d.npz'%(out,K)
        v,tr,ok=s.newton(v,it=20,maxstep=1.,save='sol/%s_it.npz'%out); np.savez(fn,u=v,K=K,ln=ln,mp=mp,xm=xm); i=s.info(v); print('RESULT',out,'K',K,ok,'res %.2e'%tr[-1][0],{k:float('%.11g'%x) for k,x in i.items()},flush=True); u,kp=v,K
