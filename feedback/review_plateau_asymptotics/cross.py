"""Cross-check of fast.maxexit by a different exact method: for the exactly transported adjoint axis, the constant follows from the trust-region value lib.minA."""
from chainlib import *; from lib import minA
for nm in ('3','5C'):
    s=prepare(Sol(nm).prep()); S=segs(s.b,nm,NG[nm]); R,L,_=true(s,S); raw={k:(lambda G,B:G.pr(np.where(G.i,B/np.where(G.i,G.r,1),0)))(s.fr[k],L[k]) for k in s.ks}; U={k:un(raw[k]) for k in raw}; G,b,_=chain(s,S,U); A=1/(.4*raw[s.ks[0]]@raw[s.ks[0]]); H=[.4]
    for k in s.ks[:-1]: M=red(S[k],s.fr[k],s.fr[k+1]); A=minA(M.T@M,raw[k],A); c=(raw[k+1]@(M@U[k]))/(raw[k]@U[k]); A/=c*c; H.append(1/(A*(raw[k+1]@raw[k+1])))
    H=np.array(H); print(nm,'inertia test',np.round(G[::4],4),'trust-region',np.round(H[::4],4),'largest difference %.1e'%abs(G-H).max(),flush=True)
