"""Error propagation in l. All inputs are upper bounds on cells (lower for RL,QL), all operations are on nonnegative numbers, results are inflated by UP.
Relative rounding error of each step is below 1e-12 (under 1000 operations with nonnegative operands, numpy exp/expm1 error below 4 ulp assumed), UP=1+1e-10.
Cells: U in [i D, (i+1) D], i=0..nc-1, nc D >= half period; l in [j D,(j+1) D]. All moduli are periodic with the half period."""
import numpy as np
UP=1+1e-10
def shift(e): r=np.empty_like(e); r[:-1]=e[1:]; r[-1]=max(e[0],e[1]); return r          # cell i+1; the last one lies in cells 0,1 of the next half period
def propagate(c,D,Dphi,e0h=0.,e0q=0.,cap=.05,hist=False):
    """c: dict of arrays [j,i]: th,K,G,Q,QL,RL (R at the lower line of the cell),h,ph ; KL (optional) lower bound of K: d|dh|/dl <= -K|dh|+...; per-j vectors eh,eq,eph,eG,eK (residual bounds), jq (jump of log Q at the lower line); for j=0 eK is the bound of eK/l; T=sup|dtheta/dl| in cell 0.
    Returns final bounds dict or None if no closed bound is found."""
    J,nc=c['th'].shape; z=np.zeros(nc); Eh,Eq=z+e0h,z+e0q; qm=Eq.copy(); hm=Eh.copy(); S1,S2,S3,S4,Ga=[z.copy() for _ in range(5)]; Sp=0.; H=[]; Qinf=np.inf; habs=0.
    for j in range(J):
        th,K,G,Q,QL,RL,h,ph=[c[k][j] for k in ('th','K','G','Q','QL','RL','h','ph')]; a=j*D; Qinf=min(Qinf,QL.min()); habs=np.maximum(habs,h)
        gh,gq=1.05*np.maximum(Eh,shift(Eh))+1e-13,1.05*np.maximum(Eq,shift(Eq))+1e-13; epm=c['eph'][:j+1].max(); Eq=(Eq+c['jq'][j])*UP
        gq=1.05*np.maximum(Eq,shift(Eq))+1e-13
        for it in range(200):
            qb=np.maximum(qm,gq); hb=np.maximum(hm,gh); x1=np.expm1(gq)
            if max(qb.max(),hb.max())>cap: return None
            E2=np.exp(2*qb)
            A=E2*(hb+(habs+ph)*np.expm1(qb)+epm/Qinf); s1,s2,s3=Q*gh,Q*h*x1,Q*x1
            if j:
                B=0.
                for k in range(4): B=np.maximum(B,(S1+S2+ph*S3+Sp+(k+1)/4*D*(s1+s2+ph*s3+c['eph'][j]))/(RL+k/4*D*QL*(1-1e-10)))
                A=np.minimum(A,E2*B)
            ep=A; et=gh+ep; l=a+D
            if j:
                d2=et*(2*th+np.minimum(et,Dphi*l+th)); ga=Ga+D*(Q/RL*(E2*d2+th**2*np.expm1(2*qb))+c['eG'][j]); w=np.exp(ga+gq)
                s4=G*Q*(w*d2+th**2*np.expm1(ga+gq))+c['eK'][j]; B=0.
                for k in range(4): B=np.maximum(B,(S4+(k+1)/4*D*s4)/(RL+k/4*D*QL*(1-1e-10))**2)
                eK=E2*B+np.expm1(2*qb)*K
            else:
                T=c['T']; ga=D*(Q/QL*(E2*et*(Dphi+3*T)+T*T*D*np.expm1(2*qb))+c['eG'][0]); w=np.exp(ga+gq)
                s4l=G*Q*(w*et*(Dphi+3*T)+T*T*D*np.expm1(ga+gq))+c['eK'][0]; eK=E2*s4l/2/QL**2+np.expm1(2*qb)*K; s4=s4l*D
            sh=(K+eK)*ep+th*eK+c['eh'][j]; sq=eK+c['eq'][j]; ms=np.maximum(sh,shift(sh)); mq=np.maximum(sq,shift(sq))
            kl=np.maximum(c['KL'][j]-eK,0) if 'KL' in c else z; dm=np.exp(-D*np.minimum(kl,shift(kl))); nh=(np.maximum(Eh,shift(Eh))+D*ms)*UP; nq=(np.maximum(Eq,shift(Eq))+D*mq)*UP
            if (nh<=gh).all() and (nq<=gq).all(): break
            gh,gq=np.maximum(gh,1.02*nh),np.maximum(gq,1.02*nq)
        else: return None
        S1,S2,S3,S4,Ga=[v*UP for v in (S1+D*s1,S2+D*s2,S3+D*s3,S4+D*s4,ga)]; Sp=(Sp+D*c['eph'][j])*UP
        qm=np.maximum(qm,nq); hm=np.maximum(hm,nh); Eh,Eq=(shift(Eh)*dm+D*ms)*UP,(shift(Eq)+D*mq)*UP
        if hist: H.append((a+D,nh.max(),nq.max(),ep.max(),eK.max(),ga.max()))
    return dict(h=nh,q=qm*UP,ph=ep*UP,K=eK*UP,Ga=ga*UP,S3=S3,hist=H)
