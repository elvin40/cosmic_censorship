"""search.py CLASS n0 n1 nproc. One line per seed in st/<CLASS>.jsonl, finished seeds are skipped.
 T  alt: slow tone + weak higher harmonics, K_c rising at the start; Newton            (b)
 L  alt: known solutions 1,2 with stretched period/changed shape, long periods; Newton (c)
 R  alt: random low-frequency shape; Newton                                            (d)
 D  drift class: kap + slow oscillation, rising at the start; Newton                   (a,b)
 E  drift class: random; Newton                                                        (d)
 NT NR NL ND NE  the same starts, residual divided by y^e and by the size of the oscillation (flat space and the self-similar states are not zeros)
 HT, HD  Newton homotopy R(u)=s R(u0), s:1->0 from starts of T, D                       (a)
 CT, CD  minimise the normalised singular part with the constraint dK_c/dU>=0 (penalty), starts of T/R or D/E"""
from gen import *; import sys,json,time,signal; from multiprocessing import get_context
K,nt=8,int(os.environ.get('NT','48')); SA,SG=G(K,nt,True),G(K,nt,False)
def start(cl,r):
    m=np.arange(K); rn=lambda q:(r.standard_normal(K)+1j*r.standard_normal(K))*np.exp(-q*m)
    def mk(z,kp,P,alt): z=z*np.exp(-1j*np.angle(z[0])*(2*m+1 if alt else m+1)); return np.r_[z.real,-z.imag,kp,np.log(P/2 if alt else P)]
    if cl=='T': om=np.exp(r.uniform(np.log(.25),np.log(2.1))); A=r.uniform(.3,2.5); z=.25*rn(1.); z[0]=1; return SA,mk(A*z,0,2*np.pi/om,True)
    if cl=='R': P=np.exp(r.uniform(np.log(2.),np.log(25))); z=rn(r.uniform(.6,1.6)); return SA,mk(z/np.linalg.norm(z)*np.exp(r.uniform(np.log(.5),np.log(4.))),0,P,True)
    if cl=='L':
        u=np.load('st/known%d.npz'%r.integers(1,3))['u']; u=pad(u,K); P=2*np.exp(u[-1])*np.exp(r.uniform(-.3,1.3)); z=u[:K]-1j*u[K:2*K]; n=rn(.5); return SA,mk(z*r.uniform(.4,1.3)+r.uniform(0,.3)*np.linalg.norm(z)*n/np.linalg.norm(n),0,P,True)
    if cl=='D': kp=r.uniform(.1,.95); P=np.exp(r.uniform(np.log(1.5),np.log(16))); z=rn(1.); sl=np.sqrt((np.abs(z*2*np.pi*(m+1)/P)**2).sum()/2); return SG,mk(z/sl*kp*r.uniform(.1,.9),kp,P,False)
    if cl=='E': P=np.exp(r.uniform(np.log(1.5),np.log(20))); z=rn(r.uniform(.5,1.4)); return SG,mk(z/np.linalg.norm(z)*np.exp(r.uniform(np.log(.4),np.log(4.))),r.uniform(0,1),P,False)
def oscsize(s,u): T=np.exp(u[-1]); return float(np.sqrt(((u[:-2]*np.r_[s.w,s.w]/T)**2).sum()/2))
def homo(s,u,nmax=140,ds=.08):
    """returns u,log,status. square system: projections of R on the basis functions (+ mean if drift) + phase"""
    B=np.c_[s.Od,np.ones(s.nt)] if not s.alt else s.Od; B=B.T/np.sqrt(s.nt)*np.sqrt(2); fr=np.ones(s.n,bool); fr[-2]=not s.alt; I=np.eye(s.n)[:,fr]; w1,w2=s.lines(u); f=lambda U:B@s.res(U,w1,w2)[0]; R0=f(u[:,None])[:,0]; sg=1.; T=None; log=[]; ph=lambda u:np.r_[u[K:2*K]*s.w,-u[:K]*s.w,0,0][fr]
    for i in range(nmax):
        q=s.info(u); y0=s.ymc; log.append((round(sg,5),round(q['P'],4),round(q['am'],4),round(q['kap'],4),round(q['rmin'],4),round(q['c'],5),round(oscsize(s,u),4)))
        if sg<=1e-3: return u,log,'end'
        if not -.5<sg<30 or q['P']>60 or q['P']<.2: return u,log,'far'
        w1,w2=s.lines(u); R=f(u[:,None])[:,0]; R0=R/sg
        def jac(u): Q=f(u[:,None]+np.c_[np.zeros(s.n),1e-6*I]); return Q[:,0],(Q[:,1:]-Q[:,:1])/1e-6
        r,J=jac(u)
        if not np.isfinite(J).all(): return u,log,'nan'
        p=ph(u); M=np.c_[np.vstack([J,p]),np.r_[-R0,0]]; t=np.linalg.svd(M)[2][-1]
        if T is None: t=t*(-np.sign(t[-1]) or 1)
        else: t=t*np.sign(t@T)
        T=t; ok=False
        while ds>1e-4:
            du=ds*t
            if sg+du[-1]<0: du=du*(-sg/du[-1])
            v=u+I@du[:-1]; g=sg+du[-1]; last=np.inf
            for j in range(6):
                r=f(v[:,None])[:,0]
                if not np.isfinite(r).all(): break
                F=np.r_[r-g*R0,p@(v-u)[fr],0.]; 
                if g==0: d=-np.linalg.lstsq(np.vstack([J,p]),F[:-1],rcond=None)[0]; d=np.r_[d,0]
                else: d=-np.linalg.solve(np.vstack([M,t]),F)
                nd=np.linalg.norm(d); v=v+I@d[:-1]; g+=d[-1]
                if nd<1e-6 or nd<1e-2*ds and nd<1e-4: ok=True; break
                if nd>.7*last or nd>ds: break
                last=nd
            if ok: break
            ds/=2
        if not ok: return u,log,'step'
        u,sg=v,g; ds=min(ds*(1.6 if j<=3 else 1),.4)
    return u,log,'maxit'
def go(a):
    cl,sd=a; r=np.random.default_rng([sd]+[ord(c) for c in cl]); base=cl[-1]
    if cl[0]=='C' and r.random()<.5: base=dict(T='R',D='E')[base]
    t=time.time(); signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError())); signal.alarm(500); o=dict(sd=sd)
    try:
        for _ in range(60):                       # start must exist; classes T, D, H*, C* also need a rising K_c
            s,u=start(base,r)
            try: q=s.info(u)
            except (FloatingPointError,ValueError,TypeError,np.linalg.LinAlgError): continue
            if np.isfinite(q['r']) and (q['rmin']>0 or base in 'RLE'): break
        else: return dict(sd=sd,st='nostart')
        q.pop('rt'); o['q0']=q; o['u0']=u.tolist()
        if cl[0]=='H': u,o['log'],st=homo(s,u)
        elif cl[0]=='C':
            for pen in (.5,3.): u,tr,st=s.newton(u,it=25,pen=pen,norm=True,dl=.0)
        else: u,tr,st=s.newton(u,it=45 if cl[0]=='N' else 35,norm=cl[0]=='N'); o['tr']=[x[0] for x in tr]
        q=s.info(u); q.pop('rt'); o.update(st=st,q=q,u=u.tolist(),osz=oscsize(s,u))
    except TimeoutError: o['st']='time'
    except (FloatingPointError,ValueError,TypeError,np.linalg.LinAlgError) as e: o['st']='fail '+str(e)[:40]
    finally: signal.alarm(0)
    o['t']=round(time.time()-t); return o
if __name__=='__main__':
    cl=sys.argv[1]; f='st/%s.jsonl'%cl; done=set()
    if os.path.exists(f): done={json.loads(l)['sd'] for l in open(f)}
    todo=[(cl,i) for i in range(int(sys.argv[2]),int(sys.argv[3])) if i not in done]
    with get_context('fork').Pool(int(sys.argv[4])) as P,open(f,'a') as o:
        for r in P.imap_unordered(go,todo): o.write(json.dumps(r)+'\n'); o.flush()
