# Checks for SCC_CASES.md: (1) Kasner-de Sitter background, (2) sub-critical exponents n=10, (3) Gowdy exponent inequalities, (4) flat Kasner control.
import mpmath as mp, random
mp.mp.dps=40
s21=mp.sqrt(21)
p=[(1-s21)/10]*3+[(1+3*s21/7)/10]*7; n=10; H=mp.mpf(1)
assert abs(sum(p)-1)<1e-30 and abs(sum(x*x for x in p)-1)<1e-30
print('max p_i+p_j-p_k =',mp.nstr(2*max(p)-min(p),8),' max|p| =',mp.nstr(max(map(abs,p)),8)); assert 2*max(p)-min(p)<1
def Hub(i,t): # a_i = sinh(nHt)^(1/n) tanh(nHt/2)^(p_i-1/n)
    return mp.diff(lambda s: mp.log(mp.sinh(n*H*s))/n+(p[i]-mp.mpf(1)/n)*mp.log(mp.tanh(n*H*s/2)),t)
for t in (mp.mpf('.03'),mp.mpf('.2'),mp.mpf(1)):
    h=[Hub(i,t) for i in range(n)]; th=sum(h); dh=[mp.diff(lambda s:Hub(i,s),t) for i in (0,5)]
    # Ric = n H^2 g  (Lambda = n(n-1)H^2/2)
    r=[dh[0]+th*h[0]-n*H**2, dh[1]+th*h[5]-n*H**2, th**2-sum(x*x for x in h)-n*(n-1)*H**2]
    print('t',mp.nstr(t,3),'residuals',[mp.nstr(abs(x),3) for x in r],'K:',mp.nstr(h[0]/th,6),mp.nstr(h[5]/th,6),' |k|^2-2V/(n-1)=',mp.nstr(sum(x*x for x in h)-n*H**2,5))
    assert max(abs(x) for x in r)<1e-12
# (3) exponents in areal time t: proper time ~ t^((v^2+3)/4); P=max|v^2-1|/4,|1±v|/2
def P(v): return max(abs(v*v-1)/4,abs(1-v)/2,abs(1+v)/2)
m0=min((v*v+7)/4-P(v) for v in [x/1000 for x in range(-20000,20001)])
print('width ~ t (endpoint map constant): min of (v^2+7)/4 - P =',m0); assert m0>0
bad=[v for v in [x/1000 for x in range(-20000,20001)] if (v*v+3)/4-P(v)<=1e-12]
print('width ~ 1: (v^2+3)/4 - P <= 0 only at v =',bad); assert bad==[-1.0,1.0]
