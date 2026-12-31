"""Tuned run at (i,j) on the fixed grid with N rays: print center field, max mu, its position relative to the critical ray, r_C, and exponent a on C, against T. args i j A N"""
from fix import *
i,j,A,N=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); r=fgrid(N); r=r[r<5.55]
q=tune(pt(i,j),r,A*(1-1e-4),A*(1+1e-4)); print(pr(q))
T=np.arange(0,9.01,.25); us=q['us']; s=us-np.exp(-T); s=s[s>=0]; T=T[-len(s):]
d=data(q['c'],q['hi'],r); o=run(r,d,s,.9); H=o[3]; k=min(o[2],len(r)-1); n=len(r); ph=np.empty(n);g=np.empty(n);gb=np.empty(n)
print('   T     phi_c   dphi/dT  mumax  r(mumax)/rC  rC/(u*-u)  t=-log rC   a_C  phi_C   gb_out')
p=None
for t,S in zip(T,o[4]):
    m=np.isfinite(S[0]); R,h=S[0][m],S[1][m]
    if not len(R): break
    mm,im,h0=geom(R,h,len(R),ph,g,gb); kc=max(k-(n-len(R)),0); 
    print('%6.2f %8.4f %8s %6.3f %8.3f %8.3f %8.3f %7.3f %7.3f %9.3f'%(t,h0,'' if p is None else '%.3f'%((h0-p[1])/(t-p[0])),mm,R[im]/R[kc],R[kc]/np.exp(-t),-np.log(R[kc]),g[kc]/gb[kc]-1,ph[kc],gb[len(R)-1])); p=(t,h0)
