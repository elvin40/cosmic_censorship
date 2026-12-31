"""alt.py with the grid clustered only at the last ray, core e1: limit of the infimum as finer scales at V are allowed."""
import alt;from alt import *
def st(N,n,e): v=two(N,.5,e,2.5);B=spl(v,n)[:-1];return v,B,form(v,0*v,B,0*v)
alt.setup=st
if __name__=='__main__':
    with get_context('fork').Pool(4) as p:
        for a,o,h,d in p.imap(job,[(s,N,n,e) for N,n in ((400,20),(800,20)) for e in (.03,3e-3,3e-4,3e-5) for s in (1,3)]): print(a,o,flush=True);np.savez('alt2_%d_%d_%g.npz'%(a[0],a[1],a[3]),h=h,d=d)
