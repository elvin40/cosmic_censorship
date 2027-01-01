"""Window of the cycle against two overlaps: threshold with sin^2(axis at the last node, leading adjoint), returned constant with cos^2(axis of the first cone, leading direct)."""
from chainlib import *
for nm in ('3','4','5C','6A','6B','7b'):
    s=prepare(Sol(nm).prep()); S=segs(s.b,nm,NG[nm]); R,L,_=true(s,S); a,e=s.ks[0],s.ks[-1]; o=[]
    for lab,U in (('L0',s.aL),('R0',s.aR)): G,b,t=chain(s,S,U); o.append('%s: threshold %.3f, overlap %.3f; returned %.3f, overlap %.3f'%(lab,t,1-(U[e]@fn(s.fr[e],L[e]))**2,b,(U[a]@s.fr[a].ax(R[a]))**2))
    sv=np.linalg.svd(red(s.PW,s.fr[e],s.fr[a]),compute_uv=False); print(nm,' | '.join(o),'| second/first singular value of the window %.3f'%(sv[1]/sv[0]),flush=True)
