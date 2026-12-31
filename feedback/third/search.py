"""random-start search with dn.py. args: class n0 n1 nproc. Class E: extrapolation from solution 1 to 2 with factor q plus noise; R: random. One line per start in data/<class>.jsonl; finished seeds are skipped."""
from dn import *; from multiprocessing import get_context; import sys,time,json,signal
np.seterr(all='ignore'); K,nt=8,48; CL=sys.argv[1] if len(sys.argv)>1 else 'E'
S=DN(K,nt,ymatch=.33,oC=18)
def al(f): c,H,_=from_two(S,'sol/%s.npz'%f); z=c[:K]-1j*c[K:]; return z*np.exp(-1j*np.angle(z[0])*np.arange(1,2*K,2)),H
Z1,H1=al('thr_two'); Z2,H2=al('second_K64')
def start(cl,sd):
    r=np.random.default_rng([sd,dict(E=1,R=2,L=3)[cl]]); m=np.arange(K); rn=lambda:r.standard_normal(K)+1j*r.standard_normal(K)
    if cl=='E':
        q=r.uniform(1.3,3.2); z=np.exp(np.log(Z1)+(q-1)*(np.log(Z2/Z1))); H=H1*(H2/H1)**(q-1) if r.random()<.5 else H1+(q-1)*(H2-H1); sz=r.choice([.05,.15,.3]); n=rn()*np.exp(-.4*m); z=z+sz*np.linalg.norm(z)*n/np.linalg.norm(n); H*=np.exp(.7*sz*r.uniform(-1,1))
    elif cl=='L':                                         # large period, slope of the center field as in solutions 1 and 2 (swing/H about 2.1 to 2.5), random shape
        H=np.exp(r.uniform(np.log(4.2),np.log(12))); z=rn()*np.exp(-r.uniform(.5,1.4)*m); amp=r.uniform(1.6,2.8)*H*.38; z=z*amp/np.linalg.norm(z)
    else:
        H=np.exp(r.uniform(np.log(.7),np.log(9))); z=rn()*np.exp(-r.uniform(.4,1.6)*m); 
        if r.random()<.3: z[r.integers(1,4)]*=5
        z=z/np.linalg.norm(z)*np.exp(r.uniform(np.log(.6),np.log(8)))
    return np.r_[z.real,-z.imag],H
def go(sd):
    c,H=start(CL,sd); t=time.time(); signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError())); signal.alarm(400)
    try: u,tr,st=S.newton(c,H,it=35,stop=(18,3e-3))
    except (FloatingPointError,ValueError,np.linalg.LinAlgError) as e: return dict(sd=sd,st='nocone')
    except TimeoutError: return dict(sd=sd,st='time',P0=2*H)
    finally: signal.alarm(0)
    if not tr: return dict(sd=sd,st=st,P0=2*H)
    nr,P,a=tr[-1][:3]; e=a/(1-a); return dict(sd=sd,st=st,P0=2*H,r0=tr[0][0],r=nr,P=P,a=a,c=nr/S.ym**e/np.linalg.norm(u[:-1]),it=len(tr),u=u.tolist(),t=round(time.time()-t))
if __name__=='__main__':
    f='data/%s.jsonl'%CL; done=set()
    if os.path.exists(f): done={json.loads(l)['sd'] for l in open(f)}
    todo=[i for i in range(int(sys.argv[2]),int(sys.argv[3])) if i not in done]
    with get_context('fork').Pool(int(sys.argv[4])) as P,open(f,'a') as o:
        for r in P.imap_unordered(go,todo): o.write(json.dumps(r)+'\n'); o.flush()
