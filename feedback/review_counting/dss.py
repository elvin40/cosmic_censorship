"""Claim 8. Saved threshold runs only (crit_run_*.npz), own cone tracing and curve finding. Bondi: Z=r^2(gb phi_r/phi_u-1)^2; poles phi_u|_r=0, zeros A=0."""
import sys; sys.path.insert(0,'..'); sys.dont_write_bytecode=True
import numpy as np
from evo import *
from scipy.integrate import solve_ivp
HE=3.4453/2
for tag in ('200_0.35_3.0','200_0.6_3.5'):
    o=Ops(200); z=np.load(f'../crit_run_{tag}.npz'); U,RR,H=z['u'],z['R'],z['H']
    h0=H[:,0]; e=[U[i]-(U[i+1]-U[i])*0 for i in range(1,len(U)-1) if (h0[i]-h0[i-1])*(h0[i+1]-h0[i])<0]   # extrema of phi at the center
    e=[]
    for i in range(1,len(U)-1):
        if (h0[i]-h0[i-1])*(h0[i+1]-h0[i])<0: c=np.polyfit(U[i-1:i+2]-U[i],h0[i-1:i+2],2); e.append(U[i]-c[1]/2/c[0])
    e=np.array(e); rho=np.exp(-HE); j=[i for i in range(3,len(e)-1) if abs((e[i+1]-e[i])/(e[i]-e[i-1])/rho-1)<.05]; i=j[-1]; us=e[i]+(e[i]-e[i-1])*rho/(1-rho)
    F=[]
    for k in range(len(U)):
        h=H[k];b,g,gb=o.geo(h); F.append((g,gb,b/RR[k],o.A@(.5*gb*(o.D@h)+.5*o.x*(o.B@g)*b)/RR[k]))
    gbf=lambda u,r:(lambda k,f:(1-f)*o.ev(F[k][1],min(r/RR[k],1))[0]+f*o.ev(F[k+1][1],min(r/RR[k+1],1))[0])(*(lambda k:(k,(u-U[k])/(U[k+1]-U[k])))(min(max(np.searchsorted(U,u)-1,0),len(U)-2)))
    T1=-np.log(us-e[i]); s=solve_ivp(lambda t,y:[-np.exp(-t)/2*gbf(us-np.exp(-t),np.exp(y[0]))/np.exp(y[0])],[T1,1.],[np.log(2*np.exp(-T1))],max_step=.02,rtol=1e-7,dense_output=True)
    print(tag,'u*',us,'T of phase control',T1); rows=[]
    for k in range(len(U)):
        if U[k]>=us: break
        T=-np.log(us-U[k]); 
        if not (T1-1.2-2*HE<T<T1-1.2+1e-9): continue
        rc=np.exp(s.sol(T)[0]); y=np.linspace(2e-3,.999,3000); r=y*rc
        if rc>RR[k]: continue
        g,gb,pr,pu=[o.ev(f,r/RR[k]) for f in F[k]]; N0=gb*pr-pu; zz=lambda v:[r[i]-v[i]*(r[i+1]-r[i])/(v[i+1]-v[i]) for i in np.where(v[1:]*v[:-1]<0)[0]]
        P,Z0=zz(pu),zz(N0); orders=[]
        for r0,kind in [(a,'P') for a in P]+[(a,'Z') for a in Z0]:
            d=np.array([1e-5,1e-4,1e-3])*rc; q=[(lambda r_:r_**2*((o.ev(F[k][1],r_/RR[k])*o.ev(F[k][2],r_/RR[k]))/o.ev(F[k][3],r_/RR[k])-1)**2)(np.array([r0+x])) [0] for x in d]; orders.append((kind,np.polyfit(np.log(d),np.log(q),1)[0]))
        rows.append((T,U[k],rc,P,Z0,orders,[float(o.ev(F[k][1],a/RR[k])[0]) for a in P]))
    n=len(rows); print(' snapshots',n,'over T',round(rows[0][0],2),round(rows[-1][0],2),'(2 half echoes)')
    ph=lambda r:((r[0]-rows[0][0])/HE)%1
    print(' fraction with number of poles 0,1,2:',[sum(len(r[3])==m for r in rows)/n for m in (0,1,2)],' zeros of A 0,1,2,3:',[round(sum(len(r[4])==m for r in rows)/n,3) for m in range(4)])
    print(' T: poles r/r_c | zeros r/r_c'); 
    for r in rows[::max(1,n//18)]: print('  %.3f'%r[0],np.round(np.array(r[3])/r[2],3),np.round(np.array(r[4])/r[2],3))
    od=[x for r in rows for x in r[5]]; print(' local power of Z at phi_u=0: median %.3f, at A=0: median %.3f'%(np.median([x[1] for x in od if x[0]=='P']),np.median([x[1] for x in od if x[0]=='Z'])))
    # causal character of the pole curve: dr/du against -gb/2
    c=[(r[0],r[1],r[3][0],r[6][0],r[2]) for r in rows if len(r[3])==1]; sg=[(round(a[0],2),round(a[2]/a[4],2),'spacelike' if (b[2]-a[2])/(b[1]-a[1])<-.5*a[3] else 'timelike') for a,b in zip(c,c[1:]) if b[0]-a[0]<.1 and b[2]<a[2]]
    print(' pole curve character (T, r/r_c):',sg[::max(1,len(sg)//14)])
