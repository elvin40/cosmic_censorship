"""Common part: backgrounds (loaded from where they are stored), propagators of p=d_x(delta h) (label of the center) between K+1 time nodes of one half period, cached outside the repository.
Time is counted from t_f = arrival of the zero of theta at x=rho_c; the half period is cut at t_f+CUT, so the passage lies in the middle of the array.
usage: qp.py name K   (prints the data of the background at the nodes)"""
import tempfile; from forms import *; from scipy.linalg import expm; from scipy.interpolate import BSpline
G.update({'6':('../../solution_6/st/s6B',576,46,11,.0012),'6t':('t6c',480,44,11,.0012),'4f':('s4C',480,36,12,.006),'6C':('../../solution_6/st/s6C',560,46,11,.0012)})
CA=os.environ.get('CACHE',tempfile.gettempdir()+'/qp_cache'); os.makedirs(CA,exist_ok=True); g3=np.sqrt(3)/6
def zero(b,f):
    """outermost zero of theta (0: none)"""
    th=f['th'][1:]; x=b.x[1:]; k=np.where(th[1:]*th[:-1]<0)[0]; return x[k[-1]]-th[k[-1]]*(x[k[-1]+1]-x[k[-1]])/(th[k[-1]+1]-th[k[-1]]) if len(k) else 0.
class Run:
    def __init__(r,nm,K,start=.75):
        """nodes t_k=t_f+start-H+kH/K, k=0..K (start: time after t_f of the first node, modulo H)"""
        b=r.b=Bg(nm); r.nm,r.K,r.H=nm,K,b.H; n=b.n
        if getattr(b,'o',None) is not None and nm not in('k13',):
            fn=CA+'/tf_%s.npy'%nm
            if os.path.exists(fn): tf=float(np.load(fn))
            else:
                z=np.array([zero(b,b.f(i/n)) for i in range(n)]); q=z/np.r_[b.rc[:n]]-1; c=[i for i in range(n) if q[i-1]>0>=q[i]]; i=c[0]; tf=(i-1+q[i-1]/(q[i-1]-q[i]))/n*b.H; np.save(fn,tf)
        else: tf=0.
        r.tf=tf; r.t0=tf+start; r.t=r.t0+np.arange(K+1)*b.H/K; r.tau=r.t-b.H-tf; r.sub=max(1,int(round(n/K)))
        r.tag='%s_%d_%g_%d'%(nm,K,start,n)
    def f(r,k): return r.b.f(r.t[k]/r.H)
    def seg(r,k):
        fn=CA+'/S_%s_%d.npy'%(r.tag,k)
        if os.path.exists(fn): return np.load(fn)
        b=r.b; dt=r.H/r.K/r.sub; P=np.eye(b.N)
        for i in range(r.sub):
            t=r.t[k]+(i+.5)*dt; A1,A2=(b.Lp(b.f((t+c*dt)/r.H)) for c in (-g3,g3)); P=expm(dt/2*(A1+A2)+np.sqrt(3)/12*dt**2*(A2@A1-A1@A2))@P
        np.save(fn+'.tmp.npy',P); os.replace(fn+'.tmp.npy',fn); return P
    def map(r,a,c):
        P=np.eye(r.b.N)
        for k in range(a,c): P=r.seg(k%r.K)@P
        return P
    def node(r,tau): return int(np.argmin(abs(r.tau-tau)))
def splines(b,m,e,deg=3):
    s=np.arcsinh(b.x/e); s=s/s[-1]; t=np.r_[[0]*deg,np.linspace(0,1,m-deg+1),[1]*deg]; return np.nan_to_num(BSpline(t,np.eye(m),deg)(np.minimum(s,1-1e-13)))
if __name__=='__main__':
    r=Run(sys.argv[1],int(sys.argv[2])); b=r.b; print('%s nodes in x %d, H %.4f, t_f %.4f, sub-steps %d'%(r.nm,b.N,r.H,r.tf,r.sub),flush=True)
    for k in range(r.K+1):
        f=r.f(k); g=1-f['B'][0]/f['rc']; print(' tau %+6.2f rho_c %.5f zero/rho_c %7.2f theta_C %+.3f a_C %.3f dlog(rho_c)/dt %+.3f max|h_x|rho_c %.3f'%(r.tau[k],f['rc'],zero(b,f)/f['rc'],f['th'][-1],f['a'][-1],g,abs(f['hx']).max()*f['rc']))
    for k in range(r.K): r.seg(k)
    S=r.map(0,r.K); E=S@r.f(0)['Vx']; e=r.f(r.K)['Vx']; print('V_x returns: cos %.8f'%abs(E@e/np.linalg.norm(E)/np.linalg.norm(e)),'rates',np.round(np.log(np.sort(abs(np.linalg.eigvals(S)))[::-1][:5])/r.H,4),flush=True)
