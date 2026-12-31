"""KN/137: position of N by integrating null generators' surface (eikonal ODE from both poles), and |Ric| on and inside N."""
from ident import *; from scipy.integrate import solve_ivp
for n in (12,8):
    c=np.load(f'cand137_{n}.npy'); S=Solver(n,True); zz=np.linspace(-1,1,4001); V=S.B.jets(0*zz,zz)[:,0]@c; s=np.where(np.diff(np.sign(V)))[0]; print('n',n,'poles z=',zz[s])
    def coef(th,R):
        x,z=np.array([R*np.sin(th)]),np.array([R*np.cos(th)]); G=np.linalg.inv(full(S.B.jets(x,z)@c))[0]; er=np.array([0,np.sin(th),0,np.cos(th)]); et=np.array([0,np.cos(th),0,-np.sin(th)])/R
        return er@G@er,er@G@et,et@G@et           # F=r-R(th): grr-2 R' grt+R'^2 gtt=0
    for sg,z0,tpole in ((1,zz[s[-1]],0),(-1,zz[s[0]],np.pi)):
        for branch in (1,-1):
            def f(q,y):
                th=tpole+sg*q; a,b,d=coef(th,y[0]); disc=b*b-a*d; return [sg*(b+branch*np.sqrt(max(disc,0)))/d]
            H=.03; q=1e-3; y=abs(z0); Q=[q]; Yv=[y]
            while q<1.75 and .2<y<1.04:
                k1=f(q,[y])[0]; k2=f(q+H/2,[y+H/2*k1])[0]; y+=H*k2; q+=H; Q.append(q); Yv.append(y)
            class sol: t=np.array(Q); y=np.array([Yv])
            i=np.unique(np.linspace(0,len(sol.t)-1,11).astype(int)); th=tpole+sg*sol.t; ds=[coef(a,r) for a,r in zip(th[i],sol.y[0][i])]
            U=S.B.jets(sol.y[0]*np.sin(th),sol.y[0]*np.cos(th))@c; Rc=np.abs(ricci_all(U)).max(1); I,_,_v=IJ(U)
            print(' pole',sg,'branch',branch,'theta',np.round(th[i],2),'R',np.round(sol.y[0][i],3),'disc',np.round([b*b-a*d for a,b,d in ds],3),'|Ric|',['%.0e'%v for v in Rc[i]],'curv',np.round(np.sqrt(np.abs(I[i])/6),2),flush=True)
