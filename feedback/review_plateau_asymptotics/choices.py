"""Task 4: each free choice varied alone, then 10 random combinations (the same for every solution). Output: back in the first cone / smallest on the way, axes L0 and R0. usage: choices.py NAME"""
from chainlib import *; nm=sys.argv[1]; N=NG[nm]; S={48:segs(load(nm,N),nm,N)}
base=dict(g0=.4,step=1,tail=4.,floor=1e-3,mem=1.,off=1.,S0=.8,width=.15,te=-2.,poly=0,smooth=2e-3)
def go(lab,**c):
    q={**base,**c}
    try:
        s=Sol(nm,poly=q['poly'],smooth=q['smooth']).prep(mem=q['mem'],off=q['off'] or 1.); prepare(s,S0=q['S0'],te=q['te'],floor=q['floor'],tail=q['tail'],width=q['width'],endfac=q['off']>0)
        o=[chain(s,S[48],U,q['g0'],q['step']) for U in (s.aL,s.aR)]; print('%-3s %-34s '%(nm,lab)+' | '.join('%s %.3f -> %.3f (min %.3f) threshold %.3f %s'%(a,G[-1],b,G.min(),th,'closes' if b>q['g0'] else 'LOST') for a,(G,b,th) in zip(('L0','R0'),o)),flush=True)
    except Exception as e: print(nm,lab,'error',type(e).__name__,e,flush=True)
go('base'); V=dict(g0=(.1,.2,.3,.5,.6,.7),step=(2,4,8),tail=(2.,3.,6.,8.),floor=(1e-4,1e-2),mem=(0.,.5,2.,4.),off=(0.,.5,2.,3.),S0=(.4,1.2,1.8,2.5),width=(.08,.3),te=(-1.3,-1.6,-2.5),poly=(6,),smooth=(5e-4,8e-3))
for k,vs in V.items():
    for v in vs: go('%s=%g'%(k,v),**{k:v})
rng=np.random.default_rng(11)
for i in range(10): c={k:float(rng.choice(v+(base[k],))) for k,v in dict(g0=(.2,.3,.5),tail=(3.,6.),floor=(1e-4,1e-2),mem=(.5,2.),off=(.5,2.),S0=(.6,1.2),width=(.08,.3),te=(-1.6,-2.3)).items()}; go('random %d '%i+','.join('%g'%x for x in c.values()),**c)
