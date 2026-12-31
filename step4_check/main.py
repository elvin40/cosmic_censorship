from evolve import *
from scipy.optimize import curve_fit
import sys
claim={(.05,2):.9612,(.1,2):.9195,(.2,2):.8249,(.3,2):.7103,(.05,3):.9559,(.1,3):.9097,(.2,3):.8105,(.3,3):.7033}
print('A: pre-registered fit 4<=T<=8 of log|Phi(.5)| at h=.04,.02,.01, order | same fit, h=.01: Phi(.3) Psi0(.5) p(.5) J(.5)\nB (added after run 1): slope of log|Phi(.5)| on 12<=T<=16 at h=.04,.02,.01 | Phi(.3) Phi(.9) Psi0(.5) J(.5)',flush=True)
for l in (2,3):
  for K in (.05,.1,.2,.3,1/3):
    R=[run(K,l,ds,16) for ds in (.04,.02,.01)]
    for j,data in enumerate('pJ'):
      for nm,a,b,oth in (('A',4,8,((.3,'Phi'),(.5,'Psi0'),(.5,'p'),(.5,'J'))),('B',12,16,((.3,'Phi'),(.9,'Phi'),(.5,'Psi0'),(.5,'J')))):
        z=[slope(T,r[j][.5]['Phi'],a,b) for T,r,_ in R]; T,r,_=R[-1]; r=r[j]; o=np.log2(abs((z[0]-z[1])/(z[1]-z[2])))
        print(f"{nm} l={l} k2={K:.4f} data={data} "+' '.join(f'{q:+.5f}' for q in z)+f' ord {o:.1f} | '+' '.join(f'{slope(T,r[q][n],a,b):+.4f}' for q,n in oth)+f" | claim {claim.get((K,l),'no growth')}",flush=True)
K1=.5761319757  # analytic interior; published 0.577 (gr-qc/0207096), refined in k_selfsimilar/NOTES.md
f=lambda T,A,a,w,c:A*np.exp(a*(T-4))*np.cos(w*T+c)
for ds in (.04,.02,.01):
    T,r,_=run(K1,2,ds,12); m=T>=4-1e-9
    for j,data in enumerate('pJ'):
        o=[]
        for q in ('Phi','Psi0'):
            y=r[j][.5][q][m]; y=y/abs(y).max(); fits=[]
            for c in (0,1.5,3,4.5):
                try: fits.append(curve_fit(f,T[m],y,p0=[.3,.15,.6,c],maxfev=5000)[0])
                except RuntimeError: pass
            b=min(fits,key=lambda P:np.sum((f(T[m],*P)-y)**2)); o+=[b[1],abs(b[2])]
        print(f'control k2={K1:.6f} data={data} h={ds}: Phi rate {o[0]:.4f} freq {o[1]:.4f} | Psi0 rate {o[2]:.4f} freq {o[3]:.4f}   (claim 0.189, 0.580)',flush=True)
