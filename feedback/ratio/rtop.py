"""Fixed-radius ratio, deep approach to the threshold and near-double thresholds, three resolutions. rtop.log. Also min of kappa_r/K."""
from radius2 import *
def dbl(del_):
    a,b,c,e,sg,q=1,.3,3.,.5,1,.8109
    return lambda v:(lambda x,y:x*thr(np.asarray(v),x)+sg*q0*(1+del_)*y*thr(np.asarray(v),y))(G(v,a,b),G(v,c,e))
q0=.8109
def job(z):
    k,eps,N=z
    if k[:2]=='D_': L[k]=(4.5,dbl(float(k[2:])))
    c,ex=centre(k,eps);v=grid(k,N,c,eps,ex);h=L[k][1](v+1e-300);h=h*thr(v,h,1e-14)*(1-eps);C,K,kap,A,S=d(v,h,h,True);o=info(v,h)
    kd,X1,r,mu,KK,ka=S[0],S[3],S[5],S[6],S[7],S[8];i,j=np.indices((N,N))
    with np.errstate(all='ignore'): q=np.where((i<j-1)&(KK>1e-6)&(j>N//12),(ka-mu/(1-mu)*X1/2/kd)/KK,9e9)
    a=np.unravel_index(np.nanargmin(q),q.shape);f=lambda x:'rho_r %.4f rho_y %.4f (v %.3f r/v %.3f mu %.3g K %.3g P_r %.3g kr %.3g)'%(x['rho'],x['rho_y'],x['v'],x['r_v'],x['mu'],x['K'],x['P'],x['kr'])
    return '%-16s eps %.0e N %4d vK %.3f c %.3f Kmax %.2f'%(k,eps,N,o['vK'],c,o['Kmax'])+' | upto vK: '+f(o['b'])+' | beyond: '+(f(o['a']) if 'a' in o else '-')+' | min kappa_r/K %.4f at y %.3f v %.3f'%(q[a],v[a[0]],v[a[1]])
if __name__=='__main__':
    J=[(k,e,N) for k in ('ker_0.05_1_1.5','dbl3_-0.001','pair') for e in (1e-3,1e-5,1e-8) for N in (301,601,1201)]+[('D_%g'%x,1e-7,N) for x in (1e-2,1e-3,1e-4,1e-5,1e-6) for N in (301,601,1201)]
    with get_context('fork').Pool(5) as p:
        for r in p.imap(job,J): print(r,flush=True)
