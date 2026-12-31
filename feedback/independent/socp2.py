"""socp.py with the accurate weights of the reduced (I,b) system (arrival labels only). Base data: standard profiles and the adversarial data of order2/advF.py (rho=.95,.98). -> socp2.jsonl"""
import socp,sys,json,scipy.linalg as sl
sys.path[:0]=['../order2','../order_proof','../review_scan']
from socp import *
import red
def weights(v,H,li,lj):
    N=len(v);assert li==lj==N-1 and len(H)==1;w=np.zeros((N,N));e=np.zeros((N,N));z=0*v
    for i in range(N-1):
        for j in range(i+1,N):
            e[i,j]=1.;K,I,_,_,_=red.run(v,H[0],z,e,False);w[i,j]=I[-1];e[i,j]=0.
    return w,K[-1]
socp.weights=weights
def bases():
    F=red.FAM;out={n:(lambda v,f=F[n]:f(2.5*v)) for n in ('lin','two','packet','core','one','steps')}
    from qform import form,norm
    for p in (.95,.98):
        t=np.linspace(0,1,81);xs=1-np.exp(-t*8)*(1-t);xs[-1]=1.;xs=np.unique(np.r_[xs,p]);A,_=form(p,0,4,xs);e,U=sl.eigh(A[1:,1:],norm(xs)[1:,1:]);out['adv%.2f'%p]=lambda v,xs=xs,u=np.r_[0,U[:,0]]:np.interp(v,xs,u)
    return out
if __name__=='__main__':
    for nm,h in bases().items():
        for N in (25,41):
            s=np.linspace(0,1,N);v=1-(1-s)*(1-.75*s) if nm[:3]=='adv' else s
            if nm[:3]=='adv': v[-1]=1.
            t=thr(v,h(v)[None])
            for x in (.5,.9,.99):
                H=(x*t*h(v))[None];a=solve(v,H);b=solve(v,H,dust=True);A=a[3];o=dict(base=nm,N=N,x=x,K=a[1],conserved=a[0],dust=b[0],minpoint=float((a[4]/a[4].max()).min()),status=a[2]);open('socp2.jsonl','a').write(json.dumps(o)+'\n')
                print(nm,N,x,'K %.3f'%a[1],'min D: conserved %.4f %s | dust %.4f | min point weight/max %.4f'%(a[0],a[2],b[0],o['minpoint']),flush=True)
