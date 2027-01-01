"""Scan of the entry weight. ceiling = cos^2(u_e, image of the axis under the rest map), threshold = sin^2(u_e, P^T u_x): for maps of rank one the loop closes if and only if threshold<ceiling.
Then the loop with full matrices. usage: entry.py tau_e tau_x names..."""
from quad import *
te,tx=float(sys.argv[1]),float(sys.argv[2]); qx=(2.,-2.,1.); A1=(0,-1,-2,-3,-4,-5); GG=(1.,3.)
for nm in sys.argv[3:]:
    R=Run(nm,48); i,j=R.node(te),R.node(tx); Sp=R.map(i,j); Sl=R.map(j,i+48); f=R.f(i); Fx=Fr(R,j,qx)
    for g in GG:
        o=[]
        for a1 in A1:
            Fe=Fr(R,i,(2.,a1,g),f=f); P=pieces(R,Fe,Fx,Sp,70); L=pieces(R,Fx,Fe,Sl,70); q,T=data(R,Fe,70); S1=Fx.pr(Fx.r[:,None]*(Sp@T)); l=q@(S1.T@Fx.u); l/=np.linalg.norm(l)
            q2,T2=data(R,Fx,70); v=Fe.pr(Fe.r[:,None]*(Sl@T2))@(q2.T@Fx.u); v/=np.linalg.norm(v); w=loop(P,L); o.append('a1 %d: %.3f<%.3f cos2(l,v) %.2f loop %.2f'%(a1,1-(Fe.u@l)**2,(Fe.u@v)**2,(l@v)**2,w[0]))
        print(nm,'entry %.2f exit %.2f g %.0f |'%(R.tau[i],R.tau[j],g),' | '.join(o),flush=True)
