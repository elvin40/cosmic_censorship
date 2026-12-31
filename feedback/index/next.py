"""Search for further members of the drift list, from the shape of phi_c' extrapolated in the first label. next.py TARGET k0 k1 -> next.jsonl (resumable)
(5,1): from (2,1),(3,1),(4,1). (4,2): from (2,2),(3,2). (4,3): from (2,1),(3,2),(3,3). (5,2),(2,1)=control."""
import os,sys,json,time,signal; D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D+'/../stable_naked'); sys.path[:0]=['.','../index']
from newt import *; from labels_util import full
R='../rising/st/'
F_={(1,1):(R+'ref_CT_37.json',1),(2,2):(R+'ref_L_21.json',1),(3,3):(R+'ref_HT_22.json',1),(2,1):(R+'ref_E_28.json',0),(3,1):('sol/D3_4.json',0),(4,1):('sol/D4_12.json',0),(3,2):('sol/D2_34.json',0)}
n_=400
def pieces(l):
    """phi_c' >0 piece = major (sign chosen so that the drift is >=0), each piece on n_ points of its own unit interval; durations"""
    u=full(*F_[l]); 
    if u[-2]<0: u=-u; u[-1]*=-1
    K=(len(u)-2)//2; T=np.exp(u[-1]); w=2*np.pi*np.arange(1,K+1)/T; U=np.linspace(0,T,40001); d=lambda U:-np.sin(np.outer(U,w))*w@u[:K]+np.cos(np.outer(U,w))*w@u[K:2*K]+u[-2]
    y=d(U); z=np.where(y[1:]*y[:-1]<0)[0]; up=[i for i in z if y[i+1]>y[i]][0]; dn=[i for i in z if y[i+1]<y[i]][0]; a=U[up]; b=U[dn]; b+=T*(b<a); s=np.linspace(0,1,n_); return d(a+(b-a)*s),d(b+(a+T-b)*s),b-a,a+T-b
def build(p,q,A,B,KK):
    U=np.r_[A*np.linspace(0,1,n_),A+B*np.linspace(0,1,n_)[1:]]; y=np.r_[p,q[1:]]; P=A+B; X=np.linspace(0,P,4097); d=np.interp(X,U,y); f=np.r_[0,np.cumsum((d[1:]+d[:-1])/2)*X[1]]; kp=f[-1]/P; g=f-kp*X; c=np.fft.rfft(g[:-1])/4096*2; c=c[1:KK+1]*np.exp(-(np.arange(1,KK+1)/KK)**8); z=c*np.exp(-1j*np.angle(c[0])*np.arange(1,KK+1)); return np.r_[z.real,-z.imag,kp,np.log(P)]
def start(t,r,KK):
    c=lambda *L:[sum(w*pieces(l)[i] for w,l in L) for i in range(4)]
    if t==(5,1): x=r.uniform(.4,1.1); p,q,A,B=c((1+x,(4,1)),(-x,(3,1)))
    elif t==(4,2): x=r.uniform(.4,1.1); p,q,A,B=c((1+x,(3,2)),(-x,(2,2)))
    elif t==(4,3): x=r.uniform(.5,1.3); p,q,A,B=c((1,(3,3)),(x,(3,2)),(-x,(2,2)))
    elif t==(4,1): x=r.uniform(.4,1.1); p,q,A,B=c((1+x,(3,1)),(-x,(2,1)))   # control: finds the known P=5.15?
    A*=np.exp(.06*r.normal()); B*=np.exp(.06*r.normal()); return build(p*np.exp(.03*r.normal()),q*np.exp(.03*r.normal()),A,B,KK)
if __name__=='__main__':
    t=tuple(int(c) for c in sys.argv[1]); fn='../index/next.jsonl'; done={(tuple(o['w']),o['k']) for o in map(json.loads,open(fn))} if os.path.exists(fn) else set()
    for k in range(int(sys.argv[2]),int(sys.argv[3])):
        if (t,k) in done: continue
        r=np.random.default_rng([k,*t]); H=[]; t0=time.time(); signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError())); signal.alarm(900)
        try:
            u=start(t,r,16); H.append(('start',float(np.exp(u[-1])),float(u[-2])))
            for K_,nt_ in ((16,96),(24,128),(32,160)):
                s=G(K_,nt_,False); u=pad(u,K_); u,tr,st=s.newton(u,it=50,norm=True); q=s.info(u); q.pop('rt'); H.append((K_,q['c'],q['P'],q['am'],q['kap'],st))
                if not q['c']<.5 or np.linalg.norm(u[:-2])<.05 or not 0<q['am']<.97: break
        except Exception as e: H.append(repr(e)[:60])
        signal.alarm(0); open(fn,'a').write(json.dumps(dict(w=t,k=k,H=H,u=u.tolist() if 'u' in dir() else None))+'\n'); print(t,k,[tuple('%.4g'%x if isinstance(x,float) else x for x in h) if not isinstance(h,str) else h for h in H],'%.0fs'%(time.time()-t0),flush=True)
