"""V of the growing mode over one half echo: smallest value of V/(r^2 max) and behavior at the center, where V/r^2 -> phi_u dphi (center)."""
from common import *
for tag in TAGS:
    B,S=bgrun(tag,128,Tend=8.)
    P,C,h,R,u,t=hmap(B,S,4.,96); w,Ve=np.linalg.eig(P); g=Ve[:,np.argmax(w.real)].real; o=C.o
    out=march(C,h,R,u,t+HE,D=g[:,None],store=1,trim=False)[1]; print(tag); tab=[]
    y=np.geomspace(1e-4,1,4000)
    for k,s in enumerate(out):
        T=-np.log(B.us-s[0]); rc=min(float(C.rc(T))/s[1],1.); V=Vof(o,s[2],s[1],s[3])[:,0]; v=o.ev(V,y*rc); v=v/abs(v).max(); f=bgf(o,s[2],s[1]); z=y[:-1][v[1:]*v[:-1]<0]
        tab.append((T,f[2][0]*s[1],s[3][0,0]*np.exp(-2.674*(T-t)),len(z),z.max() if len(z) else 0,np.sign(v[-1]),rc))
    tab=np.array(tab)
    for q in tab[::max(1,len(tab)//40)]: print('T %.3f R phi_u(0) %+.3f dphi(0) e^-lam T %+.4f zeros %d outermost %.4f sign at cone %+d rc/R %.3f'%tuple(q))
    print('fraction of steps with a zero of V in (1e-4,1)r_c: %.3f, largest r/r_c of a zero: %.4f; sign at cone constant: %s'%((tab[:,3]>0).mean(),tab[:,4].max(),abs(tab[:,5].sum())==len(tab)))
