import sys; sys.argv=[sys.argv[0]]
from trap import *; from multiprocessing import get_context
def job(a):
    nm,u,i,nt,cfl=a; sp,xm,m=data(np.array(u),True,i,nt,cfl); o=[]
    for xm2 in (min(xm,1.5),1.1):
        v,vp=clus(xm2,6401,1.,.01,.3); A,E,C,T,last,n=go(v,vp,sp(v),trap=True); o.append('xmax %.2f '%xm2+('trapped label %.4f t=%.2f err %.0e'%(v[int(T[1])],-np.log(T[2]),T[5]) if np.isfinite(T[0]) else 'none: last center label %.4f max mu %.3f'%(v[max(last,0)],np.nanmax(C[:,4]))))
    return '%s phase %.2f data nt %d cfl %.1f: '%(nm,i,nt,cfl)+' ; '.join(o)
if __name__=='__main__':
    u4=np.load('st/rising_C4.npz')['u'].tolist(); u3=json.load(open('st/ref_HT_22.json'))[-1]['u']
    J=[('rising',u4,0.,nt,c) for nt,c in ((80,1.2),(120,.8),(160,.5),(240,.5))]+[('sol3',u3,i,nt,c) for i in (0.,.5) for nt,c in ((128,1.2),(192,.5))]
    with get_context('fork').Pool(3) as p:
        for r in p.imap(job,J): print(r,flush=True)
