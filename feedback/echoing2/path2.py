"""Top two rates on (i) 12 rough alternating interiors, (ii) the straight path in center functions from 0.3*(one harmonic) to the threshold center function, (iii) grid check of path.py at d=0.01."""
from path import *
def jobr(s):
    P,c=center_of(s,480); S=march(c,P,L=60.); g=gap(S); r=two(S,g[0],.02,nt=max(9,int(9*P0/P)) if P<P0 else 9); return 'rough seed %d P/P0 %.1f'%(s,P/P0),'<a> %.4f'%g[0],'top rates',np.round(r[0],3),np.round(r[1],3),'1-<a> %.3f'%(1-g[0])
def jobp(q):
    c,s,d=q; U=np.arange(480)*P0/480; z=.3*np.cos(2*np.pi*U/P0); S=march((1-s)*z+s*c,P0,L=40.)
    if S is None: return 'path 2',s,'no interior'
    g=gap(S); r=two(S,g[0],d); return 'path 2 s %.2f d %.2f'%(s,d),'<a> %.4f'%g[0],'top rates',np.round(r[0],3),np.round(r[1],3),'1-<a> %.3f'%(1-g[0])
if __name__=='__main__':
    from multiprocessing import Pool
    c=thr(480)
    with Pool(8) as p:
        for r in p.imap(jobr,[1,3,4,7,8,10,11,16,20,22,32,35]): print(*r,flush=True)
        for r in p.imap(jobp,[(c,s,.02) for s in (0,.1,.2,.3,.4,.5,.6,.7,.8,.9)],1): print(*r,flush=True)
        for r in p.imap(job,[(c,s,.01) for s in (.5,.9,1.)],1): print(*r,flush=True)
