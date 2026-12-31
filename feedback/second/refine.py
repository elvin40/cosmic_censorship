"""refinement and variation of all numerical choices; start: evolution guess at K=16 -> refine"""
from refdata import *; from multiprocessing import get_context
h,x,_,XL=load_lead(); ln0=np.load('sol/lines_lead.npz')['ln']
def go(a):
    K,kw,lnk,H0=a; ln=ln0 if lnk is None else np.load(lnk)['ln']; s=Two(K,ln=ln,**kw); u=from_h(s,h,x,H0,XL)
    try: u,tr,ok=s.newton(u,verb=False)
    except Exception as e: return a,None,None,repr(e)
    return a,u,s.info(u),(ok,tr[-1][0],[float('%.1e'%t[0]) for t in tr])
if __name__=='__main__':
    ln2=mk(h,x,3.7,XL,kc=8); np.savez('sol/lines_lead_b.npz',ln=ln2)
    b=dict(xm=.2); A=[(K,b,None,3.85) for K in (12,16,24,32,48,64)]+[(48,dict(xm=q),None,3.85) for q in (.1,.3,.5)]+[(48,dict(xm=.2,y0=y,ordC=o),None,3.85) for y,o in ((.01,14),(.04,14),(.02,10),(.02,18))]+[(48,dict(xm=.2,rtol=1e-13),None,3.85),(48,dict(xm=.2,x0=.01),None,3.85),(48,dict(xm=.2,nt=192),None,3.85),(48,b,'sol/lines_lead_b.npz',3.85)]
    with get_context('fork').Pool(4) as P:
        for a,u,i,t in P.imap(go,A):
            if u is None: print(a,t); continue
            K=a[0]; print(a[:3],t[0],'res %.2e'%t[1],'P %.10f a %.9f mu %.6f'%(i['P'],i['a'],i['mu']),'amin %.5f amax %.5f swing %.5f'%(i['amin'],i['amax'],i['swing']),'tails %.1e %.1e'%(i['tail0'],i['tail1']),t[2],flush=True)
            if a[1]==b and a[2] is None: np.savez('sol/second_K%d.npz'%K,u=u,K=K,ln=ln0,xm=.2)
