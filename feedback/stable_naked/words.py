"""Newton search from words: central field built from monotone pieces (from minimum to maximum) of solutions 1,2,3, with alternating sign: word (n1,n2,...,n2q) = up-piece of solution n1, down-piece of n2, ... words.py WORD k0 k1 -> words.jsonl (resumable)"""
import sys; from newt import *; from nref import ident
def piece(n):
    f,P=field(n); U=np.linspace(0,1.5*P,6001); y=f(U); a=np.argmin(y[:4000]); b=a+int(round(P/2/(U[1]-U[0]))); return (U[a:b+1]-U[a]),(y[a:b+1]-y[a])
def mk(w,r,KK):
    F=[0.];V=[0.]
    for q,c in enumerate(w):
        x,y=piece(int(c)); d=r.uniform(.72,1.08); V+=list(V[-1]+d*x[1:]); F+=list(F[-1]+(-1)**q*r.uniform(.85,1.05)*y[1:])
    V,F=np.array(V),np.array(F); X=np.linspace(0,V[-1],4097); P=V[-1]; t=X/P; f=np.interp(X,V,F); kp=(f[-1]-f[0])/P; g=f-kp*X; c=np.fft.rfft(g[:-1])/4096*2; c=c[1:KK+1]*np.exp(-(np.arange(1,KK+1)/KK)**4); z=c*np.exp(-1j*np.angle(c[0])*np.arange(1,KK+1)); return np.r_[z.real,-z.imag,kp,np.log(P)]
if __name__=='__main__':
    w=sys.argv[1]; fn='words.jsonl'; done={(o['w'],o['k']) for o in map(json.loads,open(fn))} if os.path.exists(fn) else set()
    for k in range(int(sys.argv[2]),int(sys.argv[3])):
        if (w,k) in done: continue
        r=np.random.default_rng([k]+[int(c) for c in w]); u=mk(w,r,12); H=[]; t=time.time(); signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError())); signal.alarm(500); i=None
        try:
            for K_,nt_ in ((12,64),(16,96),(24,128)):
                s=G(K_,nt_,False); u=pad(u,K_); P0=np.exp(u[-1]); u,tr,st=s.newton(u,it=60,norm=True); q=s.info(u); q.pop('rt'); osc=np.linalg.norm(u[:-2]); H.append((K_,q['c'],q['P'],q['am'],q['kap'],st)); i=ident(q,osc)
                if i or not q['c']<.05 or osc<.05 or not 0<q['am']<.95: break
        except Exception as e: H.append(repr(e)[:50])
        signal.alarm(0); open(fn,'a').write(json.dumps(dict(w=w,k=k,H=H,id=i,u=u.tolist(),t=time.time()-t))+'\n'); print(w,k,[tuple('%.4g'%x if isinstance(x,float) else x for x in h) if not isinstance(h,str) else h for h in H],i,'%.0fs'%(time.time()-t),flush=True)
