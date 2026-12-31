"""Perfect fluid p=k rho: sign of d_t m at fixed r (= -(1+k) N U m_r, sign of -U) inside the sonic point and to x=50 x_s. U<0 iff W<1.
Larson-Penston branch (no rate above the translation rate) against Hunter/Evans-Coleman branch (one)."""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'../../larson_penston')
from rlp import *
for nm,st,es in (('Larson-Penston',LP0,[0.,.001,.004,.008,.01,.02,.03,.04,.05,.06,.07,.08,.09,.1]),('Hunter A',HA0,[0.,.001,.004,.008,.01])):
    P=path(es,st)
    for e in es:
        if e not in (0.,.001,.01,.03,.05,.1): continue
        p=P[e]; x=np.linspace(max(p.xs*.021,1e-6),p.xs*.979,4000); W=p(x)[1]; s=solve_ivp(rhs,(p.xs*1.06,50*p.xs),[q(.06*p.xs) for q in p.s],method='DOP853',rtol=1e-10,atol=1e-13,args=(e,)); Wo=s.y[1]
        m=colloc_modes(p,n=(60,76) if nm[0]=='H' else (26,34))[0]; print(nm,'k %.3f'%e,'W-1 inside: min %.3f max %.3f, sign changes %d; outside max W-1 %.4f'%((W-1).min(),(W-1).max(),np.sum(np.diff(np.sign(W-1))!=0),Wo.max()-1),'| rates >=0',np.round(m,4),'translation %.4f'%((1-e)/(1+e)),flush=True)
