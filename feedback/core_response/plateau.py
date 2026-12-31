"""(1) loss of the majorant: where do the signs 2 theta rho*>=1, 2 theta chi*<=1 (cooperative system) hold on x>=x_i, as a fraction of (t, log x)?  (2) growth of the front factor T(q) of the mass wave with U-frequency q (formula (3.2) of CORE_REFLECTION)."""
from kern import *
al,be=np.sqrt(3)/2,(2+np.sqrt(3))*np.sqrt(3)/2; T=lambda q:(lambda p:-1+2*np.sqrt(3)*(be/(be+p)-al/(al+p)))(.75/q); print('T(q)',' '.join('%.4f:%.4f'%(q,T(q)) for q in (.52,.58,.615,.636,.75,.866)))
for a in sys.argv[1:]:
    o=G(a,3.,.5,START,gam=GAM); F=o.F; n=o.n; W=C=0; hist=[]
    for j in range(n):
        k=np.arange(o.I[j],o.K); l=np.log(o.X[j,k]); w=np.gradient(l); s=(2*F['ka'][j,k]*o.rho[j,k]>=1)&(1-2*F['th'][j,k]*o.chi[j,k]>=0); hist.append((s*w).sum()/w.sum()); W+=w.sum(); C+=(s*w).sum()
    h=np.array(hist); nu=(o.lam-1)*o.H/np.log(2+np.sqrt(3)); L=2+np.sqrt(3); print(a,'fraction with both signs: %.2f; all of x>=x_i during %.2f of H'%(C/W,(h>.999).mean()),'| U-frequency nu/U at the front, U=2HL/(L-1): %.3f'%(nu*(L-1)/(2*o.H*L)),flush=True)
