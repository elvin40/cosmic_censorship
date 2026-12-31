# Exact check: Phi >= E*kappa/60 + theta*E^2 + (tau/2)*Y with theta=1/400, tau=9/1000 (surplus in the certificate of W4_PROOF.md Section 4)
import io,contextlib
src=open('../w4_proof/certificate.py').read()
with contextlib.redirect_stdout(io.StringIO()): exec(src)       # runs all assertions of the original certificate
th,tau=R(1,400),R(9,1000)
F1s=F1-th*P**2; T1s=expand(D1+2*F1s+fl(F1s))
assert expand(T1s-(T1-2*th*P*be**2))==0                          # changing V1 changes T1 by -2 theta P beta^2 only
assert all(z>0 for z in minors(qP-2*th*be**2,(b,g,U)))           # q_P - 2 theta beta^2 is positive definite
assert t**2<4*(1-kap-x)*(2-tau)                                  # P[(19/20)g^2+(11/4)rho g beta+(2-tau)rho^2 beta^2]>=0
print('surplus certificate verified: theta',th,'tau',tau,'; slack',N(4*(1-kap-x)*(2-tau)-t**2))
