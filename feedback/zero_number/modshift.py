"""Leading mode modulo the shift: min over c of the count of u[psi-cV] on (0,1] (c on a dense set of the critical values u/u_V at nodes), and count of u[V]. If the count of u[V] is <= k, every function has min_c count <= k (take |c| large), so the cone is the whole space at this phase."""
from count import *
import state
for nm in sys.argv[1:]:
    md=np.load(D+'/../domination/data/%s.npz'%nm); n,ne,k,eps=(lambda z:(len(z['ts'])-1,0,0,0))(md); b=BG.__new__(BG); lead=dict(s2B=(400,34,14,.02),s3B=(500,36,14,.01),s4C=(700,40,14,.008),s5B=(1000,52,14,.003),d32B=(500,34,14,.03),d51B=(400,34,14,.04),d61B=(400,34,14,.04),d21B=(400,34,14,.04))[nm]
    c=state.St(nm,n=lead[0],ne=lead[1],k=lead[2],eps=lead[3]); assert abs(c.s.x-md['x']).max()<1e-12; b.o=c.s.o; b.n=lead[0]; b.hs=c.s.hs; b.rc=c.rc; b.rc[-1]=b.rc[0]; b.x=c.s.x; b.th,Gg,b.B=b.o.fields(b.hs); b.a=Gg/b.B-1; b.ka=((b.B*b.th*b.o.xi)@b.o.I.T)/b.B; b.V=(b.B*(b.hs@b.o.D.T))+b.a*b.B*b.th*b.o.xi; keep=b.x>.02*b.rc.min(); xx=b.x[keep]; R={}
    for i in range(0,b.n,b.n//50):
        P=np.array([md['d'][i],b.V[i]]).T; W=variables(b,i,P)
        for v in ('p','tau','m','N'):
            u,w=W[v][keep].T; r=u/np.where(w==0,1e-300,w); cs=np.unique(np.r_[0,np.quantile(r[np.isfinite(r)],np.linspace(0,1,400)),np.min(r)*1.001,np.max(r)*1.001,1e9,-1e9]); z=min(len(zeros(u-q*w,xx,1e-4)[0]) for q in cs); R.setdefault(v,[]).append((z,len(zeros(w,xx,1e-4)[0])))
    print(nm,' | '.join('%s: min_c count of the mode %d-%d, zero at %.0f %% of the phases; count of V %d-%d, <=1 at %.0f %%'%(v,q[:,0].min(),q[:,0].max(),100*(q[:,0]==0).mean(),q[:,1].min(),q[:,1].max(),100*(q[:,1]<=1).mean()) for v,q in ((v,np.array(q)) for v,q in R.items())),flush=True)
