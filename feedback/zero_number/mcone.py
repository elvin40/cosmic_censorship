"""Cone C_m = {psi : m[psi-cV] >= 0 on (0,1] for some c} (count 0 modulo the shift). Data: m = narrow bump g >= 0 at y (theta != 0 on its support). Violation of an image: min over c of max(-w)/max|w|, w = weighted m[psi-cV]; 0 = in the cone. 
usage: mcone.py names"""
from count import *
def viol(u,w):
    k=abs(w)>1e-13*abs(w).max(); r=u[k]/w[k]; cs=np.unique(np.r_[0,np.quantile(r,np.linspace(0,1,600)),1e9,-1e9]); W=u[:,None]-w[:,None]*cs; q=(-W).max(0)/abs(W).max(0); return max(q.min(),0.)
for nm in sys.argv[1:]:
    b=BG(nm,'O'); n,st,nx=b.n,b.st,b.nx; Q=[np.eye(nx)]; M=np.eye(nx); C=np.eye(nx); C[:,0]-=1; X=b.x; o=b.o; e=b.rc[0]; ya=np.arcsinh(X/e); keep=X>.02*b.rc.min(); P0=[0,NS//4,NS//2,3*NS//4]; act=[]
    pos=np.linspace(.25,.985,16)*ya[-1]; res=[]; md=None
    for i in range(2*n):
        if i<n and i%st==0 and i//st in P0:
            th,a=b.th[i],b.a[i]; L=[];ys=[]
            for c in pos:
                g=np.exp(-((ya-c)/.05)**2); s=abs(ya-c)<.2
                if np.ptp(np.sign(th[s]))==0 and abs(th[s]).min()>.02:
                    s=abs(ya-c)<.35; t=np.where(s&(X>0),(X*(o.D@g)+(1+a)*g)/(2*np.where(abs(th)<1e-9,1,th)),0); L.append(t+o.I@(t*o.xi)); ys.append(X[abs(ya-c).argmin()])
            P=np.array(L).T; act.append([i//st,ys,P-P[:1]])
        E=b.step(i%n)
        for q in act: q[2]=C@(E@q[2]); q[2]/=abs(q[2]).max(0)
        if (i+1)%st==0:
            for q in act:
                T=(i+1)//st-q[0]
                if T in (NS//8,NS//4,NS//2,NS):
                    j=(i+1)%n; u=variables(b,j,q[2])['m'][keep]; w=variables(b,j,b.V[j][:,None])['m'][keep,0]; res.append((T/NS,q[0]/NS,0.,[(round(float(y),2),round(viol(u[:,k],w),3)) for k,y in enumerate(q[1])]))
    print(nm)
    for T in sorted(set(r[0] for r in res)):
        R=[r for r in res if r[0]==T]; al=[(v,y,r[1]) for r in R for y,v in r[3]]; mx=max(al); print('  time %.3f H: images outside the cone (violation > 0.01): %d of %d bumps; largest %.2f from a bump at y=%.2f, start phase %.2f'%(T,sum(v>.01 for v,_,_ in al),len(al),*mx),flush=True)
