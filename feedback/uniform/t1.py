from fields import *; import time
from multiprocessing import Pool
f,P=Bs()
def j(q):
    nn,d,X,dT=q; t=time.time(); b=B2(f(grid(P,nn)),P,X=X,d=d,L=50.,dT=dT); r,rec,k=lyap(b); return q,np.round(r,4),round(k['a'],4),round(k['CE'],3),winmin(rec,P,1.72),k['prev'],round(time.time()-t)
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap_unordered(j,[(400,.025,8.,.02),(800,.025,8.,.02),(800,.015,8.,.02),(800,.0125,7.,.01),(400,.015,8.,.02)]): print(*r,flush=True)
