"""Convexity of sqrt S on lines near the threshold (jets of review_four/s4.py). For h=f*h_thr and direction d: G=1-S1^2/(4 S0 S2) at all labels.
Records c=min G/(S/(v-y)), min S2/Q_d (Q_d weak form), and labels. Two grids; every line/direction is one row of near.jsonl (skip if done)."""
import sys,os,json;sys.path.insert(0,'../review_four');from s4 import *;from multiprocessing import get_context
R=1.
def prof(k):
    g=np.random.default_rng(k)
    if k==0: return lambda v:v*np.exp(-((v-.4)/.12)**2)
    if k==1: return lambda v:np.tanh((v-.35)/.05)
    c=g.normal(size=10)/np.arange(1,11)**.7;return lambda v:sum(a*np.cos(np.pi*(i+1)*v) for i,a in enumerate(c))
def dire(q,k): 
    if q==0: return prof(k)
    g=np.random.default_rng(1000*k+q);c=g.normal(size=14)/np.arange(1,15)**.3;return lambda v:sum(a*np.cos(np.pi*(i+1)*v) for i,a in enumerate(c))
def critray(h):
    v,vp=lin(R,601);s=thr(v,vp,h(v),1e-8);K=run(v,vp,s*(1-1e-6)*h(v)[None],False,False)[2][0];return v[np.argmax(K)]
def look(v,h0,SS,W,N):
    i=np.arange(0,N,2)[:,None];j=np.arange(N)[None];g=6;M=(j>=i+g)&(i>=4);S0,S1,S2=SS[:,0],SS[:,1],SS[:,2];dv=v[None]-v[i]
    M&=(S0>1e-7*dv)
    with np.errstate(all='ignore'): G=1-S1**2/(4*S0*S2);c=np.where(M,np.where(S2>0,G/(S0/dv),-1e3),1e9);c2=np.where(M,S2/W[:,2],1e9)
    a=np.unravel_index(c.argmin(),c.shape);b=np.unravel_index(c2.argmin(),c2.shape);L=lambda a:[round(float(v[2*a[0]]),5),round(float(v[a[1]]),5)]
    return [float(c[a]),*L(a),float(S0[a]/dv[a]),float(c2[b]),*L(b)]
def job(z):
    k,q,N=z;h=prof(k);d=dire(q,k);vc=critray(h);v,vp=sinhgrid(R,N,vc,2e-4,.7);H=h(v)-h(v[:1]);s=thr(v,vp,H,1e-13);D=d(v)-d(v[:1]);D=D/np.ptp(D)*np.ptp(H)*s;o=[]
    W=run(v,vp,ser(0*H,D,0*H))[1]
    for e in 10.**-np.arange(.5,9.1,.25):
        KK,SS,Kc,c=run(v,vp,ser(s*(1-e)*H,D,0*H));
        if c!=-1: continue
        o.append([float(e)]+look(v,H,SS,W,N))
    return dict(k=k,q=q,N=N,vc=float(vc),rows=o)
if __name__=='__main__':
    F='near.jsonl';done={(r['k'],r['q'],r['N']) for r in map(json.loads,open(F))} if os.path.exists(F) else set()
    J=[(k,q,N) for k in range(int(sys.argv[1])) for q in range(3) for N in (301,601)];J=[z for z in J if z not in done]
    with get_context('spawn').Pool(3) as P,open(F,'a') as f:
        for r in P.imap_unordered(job,J): f.write(json.dumps(r)+'\n');f.flush()
