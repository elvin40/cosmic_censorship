"""Checks for KERR_INTERIOR.md: blueshift thresholds, exponent bookkeeping, window model. Run: python3 check.py"""
import math, cmath
M=1.0
print("a/M  kappa_minus  kappa_plus  Omega_minus-Omega_plus")
for a in (.1,.5,.9,.99):
    s=math.sqrt(1-a*a); rp,rm=1+s,1-s
    km=(rp-rm)/(2*(rm*rm+a*a)); kp=(rp-rm)/(2*(rp*rp+a*a))
    print(a,round(km,4),round(kp,4),round(a/(rm*rm+a*a)-a/(rp*rp+a*a),4))
# rates: metric difference v^-m, curvature v^-p. Luk-Sbierski: q=2p-1 (sharp tail), need (q-2) weight: 2m-1>=q-2-0 -> m>=p-1; q>=7 -> p>=4
print("\np (tail)  q=2p-1  Luk-Sbierski needs metric rate m>=p-1  Gurriaran needs m>p/2")
for p in (4,5,6,7): print(p,2*p-1,p-1,p/2)
assert [2*p-1 for p in (4,6)]==[7,11]      # Remark 4.8: q=7 and q=11
# tidal model: P(v)=int e^{kv} v^-p cos(wv) dv ; I = int e^{-kv} P^2 dv ~ e^{kv} v^{-2p}
def model(k,w,p,V,n=200000,v0=10.):
    h=(V-v0)/n; P=I=0.
    for i in range(n):
        v=v0+(i+.5)*h; P+=math.exp(k*v)*v**-p*math.cos(w*v)*h; I+=math.exp(-k*v)*P*P*h
    return I
k,w,p=1.,.7,6
r=[model(k,w,p,V)*V**(2*p)*math.exp(-k*V) for V in (30,40,50,60)]
print("\nI(V) V^{2p} e^{-kV}:",[round(x,3) for x in r]); assert min(r)>.02 and max(r)<5
# window lemma: bad amplitudes |t|<=2 sqrt(K)/beta, beta=c a_n e^{k v/2} v^{-N}
print("\nlog10 of bad proportion, K=1e6, pulse a_n v^-N = exp(-(log v)^2):")
for v in (100,200,400): print(v, round((math.log(2e3)+math.log(v)**2-k*v/2)/math.log(10),1))
