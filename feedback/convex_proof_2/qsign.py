"""Sign of Q for nondecreasing data; is monotonicity preserved by the flow; number of negative eigenvalues; restriction to ker DK and ker Dk."""
from flow import *
L={'v':lambda v:v,'v2':lambda v:v**2,'v6':lambda v:v**6,'sqrt':lambda v:(v+.01)**.5,'e6':lambda v:np.exp(6*(v-1)),'tanh.5':lambda v:np.tanh(12*(v-.5)),'tanh.2':lambda v:np.tanh(20*(v-.2)),'tanh.8':lambda v:np.tanh(15*(v-.8)),'2steps':lambda v:np.tanh(20*(v-.2))+np.tanh(20*(v-.7)),'1-e-(v/.15)2':lambda v:-np.exp(-(v/.15)**2),'control':lines()['control'],'cos5':lines()['cos5']}
def minhx(x,h):
    """min over cones of min h_v/max h_v"""
    from gauge import fields
    O=fields(x,h,0*h);m=9
    for i in range(len(x)-5): q=np.diff(O[1,0][i,i:]);m=min(m,q.min()/abs(np.diff(h)).max())
    return m
if __name__=='__main__':
    for nm,f in L.items():
        for s in (.5,.9,.99,.999):
            o=[]
            for N in (201,301):
                x=np.linspace(0,1,N);h=f(x);h=h*EL.thr(x,h,1e-10)*s;p,K=grad(x,h);Q,W=Qmat(x,h,p,16);w,U=np.linalg.eigh(W);T=U[:,1:]/np.sqrt(w[1:]);q=T.T@Q@T;E=np.linalg.eigvalsh(q);b,bx=basis(x,16);a=T.T@(b@p);kk=T.T@np.array([Xk(x,h,np.gradient(h,x),b[i],bx[i])[1][1] for i in range(16)])
                def res(*c): Z=sl.null_space(np.array(c));return np.linalg.eigvalsh(Z.T@q@Z)[0]
                o.append('K %.3f Q %.3f..%.2f neg %d; on ker DK %.3f, ker DK & Dk %.3f'%(K,E[0],E[-1],(E<0).sum(),res(a),res(a,kk)))
            print(nm,s,'min h_v on cones/max %.4f'%minhx(x,h),' | '.join(o),flush=True)
