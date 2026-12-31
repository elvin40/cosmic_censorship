# quick test: is K = -log(d_v r) along amplitude lines a self-concordant barrier?  |K'''| <= c * K''^(3/2), c bounded up to the threshold (c = 2 for -log of a concave quadratic)
import sys,numpy as np
sys.path.insert(0,'review_scan')
from dn import run,grid
N=int(sys.argv[1]) if len(sys.argv)>1 else 801
v=grid(3.,N)
fam=[v*np.exp(-((v-1.2)/.35)**2),np.exp(-((v-1.0)/.3)**2)-.7*np.exp(-((v-2.0)/.25)**2),np.sin(6*v)*np.exp(-((v-1.5)/.6)**2)]
for k,h0 in enumerate(fam):
    lo,hi=0.,50.
    for _ in range(45):
        m=(lo+hi)/2
        if run(v,m*h0)[0]==0: lo=m
        else: hi=m
    h=.002*lo;ss=np.arange(.05*lo,.9985*lo,h)
    K=np.array([run(v,s*h0)[2] for s in ss])           # K at arrival, per ray
    j=np.arange(N//10,N,N//40)
    K=K[:,j]
    d2=(-K[4:]+16*K[3:-1]-30*K[2:-2]+16*K[1:-3]-K[:-4])/(12*h*h)
    d3=(K[4:]-2*K[3:-1]+2*K[1:-3]-K[:-4])/(2*h**3)
    g=np.exp(-K);g2=(-g[4:]+16*g[3:-1]-30*g[2:-2]+16*g[1:-3]-g[:-4])/(12*h*h)
    s=ss[2:-2]/lo
    for a,b in ((.05,.5),(.5,.8),(.8,.9),(.9,.95),(.95,.98),(.98,.99),(.99,.9985)):
        m=(s>=a)&(s<b)
        r=np.abs(d3[m])/np.maximum(d2[m],1e-300)**1.5
        print('N',N,'fam',k,'s/s* %.3f-%.4f'%(a,b),'max K %.2f'%K[2:-2][m].max(),'min K\'\' %.2e'%d2[m].min(),'max |K\'\'\'|/K\'\'^1.5 %.3f'%r.max(),'| max (e^-K)\'\' %.2e (<=0 means concave)'%g2[m].max(),flush=True)
