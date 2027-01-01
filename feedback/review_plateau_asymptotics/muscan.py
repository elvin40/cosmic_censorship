"""Why lib.maxexit of the earlier review gives smaller constants than the exact S-lemma test: smallest eigenvalue on a fine grid of multipliers."""
from chainlib import *; import fast,lib
for nm in ('4','6A'):
    s=prepare(Sol(nm).prep()); S=segs(s.b,nm,NG[nm])
    for k in (s.ks[3],s.ks[len(s.ks)//2]):
        M=red(S[k],s.fr[k],s.fr[k+1]); U=s.aL; i=s.fr[k].i; a=M.T@U[k+1]; G=M.T@M; u=U[k]; n=i.sum(); x=lib.maxexit(M,u,U[k+1],.4,s.fr[k]); y=fast.maxexit(M,u,U[k+1],.4); g=x+.75*(y-x); I=np.ix_(i,i); E=1e6*np.outer(s.fr[k].e,s.fr[k].e)
        L=np.linspace(-3,1.5,400); v=[np.linalg.eigvalsh(((np.outer(a,a)-g*G)/(a@a)/np.exp(l)+.4*np.eye(len(u))-np.outer(u,u)+E)[I])[0] for l in L]; v=np.array(v); ok=L[v>0]
        # direct attack: worst vector found by the eigenvector of the test just above y, pushed to the boundary of the cone
        print(nm,'tau %.2f: earlier routine %.4f, inertia test %.4f; at g=%.4f dense smallest eigenvalue: max %.2e, positive for log mu in [%.3f,%.3f] (length %.3f)'%(s.tn[k],x,y,g,v.max(),ok.min() if len(ok) else 0,ok.max() if len(ok) else 0,np.ptp(ok) if len(ok) else 0),flush=True)
