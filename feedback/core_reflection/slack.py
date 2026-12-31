"""Margin of the kernel inequality for x<=X1: worst over y of max_beta min_{x != y} (K+beta S_b)(x,y)/scale(y), scale=max|K(.,y)|. >=0 means that (H2) holds. Two grids, two skip widths around the diagonal."""
from coop2 import *
def slack(x,K,q,lam,kmax,wid):
    l=np.log(x); h=np.gradient(l); M=K/h[None,:]; v=2*q['th']*q['Ch']+lam(q['X'])[0]*q['C']; w=(9,0,0)
    for y in range(2,kmax):
        o=(abs(l-l[y])>wid)&(np.arange(len(x))<kmax); r=np.where(np.arange(len(x))>y,M[:,y],0.)[o]; vv=v[o]; sc=abs(r).max()+1e-12
        R=linprog([0,-1],A_ub=np.c_[-vv,np.ones(len(r))*sc],b_ub=r,bounds=[(None,None),(None,1)],method='highs'); t=R.x[1] if R.status==0 else np.nan
        if not t>=w[0]:
            i0=np.where(o)[0]; w=(t,x[y],x[i0[(r+R.x[0]*vv).argmin()]])
    return w
if __name__=='__main__':
    for key in sys.argv[1].split(','):
        c=CN(key)
        for d in (.65,1.,1.5):
            i=c.ph(d)
            for L in ((-1,1.5,12.),(-.7,.3,4.)):
                o=[]
                for n in (160,320):
                    x,K,q=coop(c,i,step(*L),n); k=int(np.searchsorted(x,{'2':.5,'3':.65}.get(key[0],.9 if key[0] in '45' else .5)))
                    o.append('n %d: '%n+' '.join('%+.1e (y %.3f x %.3f)'%slack(x,K,q,step(*L),k,wd) for wd in (.03,.06)))
                print('sol',key,'d',d,'lam',L,' | '.join(o),flush=True)
