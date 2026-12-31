"""Task 1: P-Q against the full Jacobian (pointwise and as a flow). usage: check.py names"""
from ker import *
for nm in sys.argv[1:]:
    b=Bg(nm); x=b.x; r=[]
    for i in range(0,b.n,b.n//10):
        O=b.ops(i,True); e=[]
        for p in (np.cos(3*x),x*np.exp(-x),np.cos(5*x)): L=O['J']@p; R=(O['T']+O['K'])@p; e.append(abs(L-R).max()/abs(O['K']@p).max())
        r.append(max(e))
    print(nm,'nx',b.q.n,'steps',b.n,'relative error of the memory term at 10 phases: max %.1e median %.1e'%(max(r),np.median(r)),flush=True)
    y=np.stack([np.ones_like(x),np.cos(2*x)],1); z=b.o.I@y; m=0
    for i in range(b.n):
        O=b.ops(i+.5,True); z=cn(O['Jc'],b.dt,z); z-=z[:1]; K=O['T']+(O['K']+O['Km'])-O['Km']; y=cn(K,b.dt,y); Z=b.o.D@z
        if (i+1)%(b.n//4)==0: print('  t/H %.2f relative difference of the two flows (sup of p) '%((i+1)/b.n),abs(y-Z).max(0)/abs(Z).max(0),'growth rate so far',np.log(abs(Z).max(0))/(i+1)/b.dt,flush=True)
