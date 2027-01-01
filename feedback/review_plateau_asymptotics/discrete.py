"""Task 5: discrete eigenvalue of the frozen core above the edge (own operator, no potential, long grid) and its effect on the rate: integral over the part g<0.150 of the hyperbola g=c^2/(3u^2), ds=du H/2."""
from exactop import *
Fz=FrozenX(700,18.); E={}
for g in (.16,.15,.14,.13,.12,.11,.10,.09,.08,.07,.06,.05,.04):
    w=np.linalg.eigvals(Fz.scaled(g)[0]); w=np.sort(w[abs(w.imag)<1e-8].real)[::-1][:3]; E[g]=max(w[0]-le(g),0); print('g %.3f k %.2f edge %.4f leading %.4f difference %+.4f second %+.4f 1/delta %.3f'%(g,(1+g)/(1-g),le(g),w[0],w[0]-le(g),w[1]-le(g),1/scat(g)),flush=True)
gs=np.array(sorted(E)); es=np.array([E[g] for g in gs])
for end in (.14,.12,.11,.10,.08,.05):
    u=np.linspace(2.08/np.sqrt(3*.15),2.08/np.sqrt(3*end),400); g=2.08**2/3/u**2; print('end of the curve at g=%.2f: change of the limit of the rate <= %.4f (in units of intrinsic time over H)'%(end,np.trapezoid(np.interp(g,gs,es),u/2)))
