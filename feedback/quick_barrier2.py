# smoke test: barrier ratio and concavity of e^-K in amplitude, closer to threshold and on harder data
import sys,numpy as np
sys.path.insert(0,'review_scan')
from dn import run,grid
N=int(sys.argv[1]) if len(sys.argv)>1 else 801
v=grid(3.,N);G=lambda c,w:np.exp(-((v-c)/w)**2)
fam={'one pulse':v*G(1.2,.35),'two opposite':G(1.,.3)-.7*G(2.,.25),'packet':np.sin(6*v)*G(1.5,.6),
 'far shells':G(.5,.12)+.9*G(2.5,.12),'core+weak far':G(.4,.15)+.15*G(2.3,.4),'high freq':np.sin(25*v)*G(1.5,.5),
 'rough C0 tent':np.maximum(0,1-np.abs(v-1.3)/.4),'sign flip steps':np.tanh(40*(v-1))*G(1.2,.5)}
for name,h0 in fam.items():
    lo,hi=0.,200.
    for _ in range(48):
        m=(lo+hi)/2
        if run(v,m*h0)[0]==0: lo=m
        else: hi=m
    out=[]
    for dl in (1e-1,1e-2,1e-3,1e-4):
        h=.1*dl*lo;K=np.array([run(v,lo*(1-dl)+q*h)[2] if False else run(v,(lo*(1-dl)+q*h)*h0)[2] for q in (-2,-1,0,1,2)])
        K=K[:,N//10:]
        d1=(K[0]-8*K[1]+8*K[3]-K[4])/(12*h);d2=(-K[4]+16*K[3]-30*K[2]+16*K[1]-K[0])/(12*h*h);d3=(K[4]-2*K[3]+2*K[1]-K[0])/(2*h**3)
        g=np.exp(-K);g2=(-g[4]+16*g[3]-30*g[2]+16*g[1]-g[0])/(12*h*h)
        ok=d2>1e-9*d2.max();r=(np.abs(d3[ok])/d2[ok]**1.5).max();j=K[2].argmax()
        c=d1[j]*dl*lo   # local power: K ~ -c log(dl)
        out.append('d=%.0e: Kmax %.2f ratio %.2f c %.3f 2/sqrt(c) %.1f concave %s minK\'\'/max %.1e'%(dl,K[2].max(),r,c,2/np.sqrt(max(c,1e-9)),bool((g2<=1e-9*np.abs(g2).max()).all()),d2.min()/d2.max()))
    print('N',N,name,'s*=%.5f'%lo);[print('   ',o) for o in out];sys.stdout.flush()
