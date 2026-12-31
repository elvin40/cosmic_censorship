"""Lyapunov exponents (rates per unit t) of the stored echoing solutions by orthogonal iteration (QR at every block), so that small multipliers are not lost by rounding.
Sign of the multiplier is relative to the map psi(t+H) (sign change of the background removed). Equal rates in a pair = nonreal pair; the angle comes from the block of the periodic triangular form.
usage: [ALT=ne,k,eps] spec.py name [k]   Finished cases are skipped (res in data/spec_<name>.json)"""
import os,sys; sys.dont_write_bytecode=True; os.environ.setdefault('OMP_NUM_THREADS','3'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','3')
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); import numpy as np, json, state
G=dict(s1A=(200,12,12,.05),s1B=(240,16,14,.04),s2A=(300,24,12,.025),s2B=(400,34,14,.02),s3A=(380,28,12,.015),s3B=(500,36,14,.01),s4A=(560,34,12,.012),s4C=(700,40,14,.008),s5A=(800,44,12,.005),s5B=(1000,52,14,.003),d32A=(500,24,12,.03),d32B=(500,34,14,.03),**{k+'B':(400,34,14,.04) for k in ('d21','d31','d41','d51','d61')},**{k+'A':(300,24,12,.05) for k in ('d21','d31','d41','d51','d61')})
nm=sys.argv[1]; k=int(sys.argv[2]) if len(sys.argv)>2 else 14; ALT=os.environ.get('ALT',''); f=D+'/data/spec%s_%s.json'%('alt' if ALT else '',nm)
if os.path.exists(f): print(open(f).read()); sys.exit()
n,ne,kk,eps=G[nm]
if ALT: ne,kk,eps=(float(v) if '.' in v else int(v) for v in ALT.split(','))
c=state.St(nm if nm[:2]!='s1' else '../../center_tools/st/'+nm,n=n,ne=ne,k=kk,eps=eps); nb=max(10,int(c.H*6)); cut=np.linspace(0,n,nb+1).astype(int); E=[]
for a,b in zip(cut[:-1],cut[1:]):
    Q=np.eye(c.s.nx)
    for i in range(a,b): Q=c.step(i)@Q
    E.append(Q)
k=min(k,c.s.nx); Q=np.linalg.qr(np.random.default_rng(0).normal(size=(c.s.nx,k)))[0]; out=[]
def angle(R): return R
for p in range(60):
    P=np.eye(k); L=np.zeros(k); lam=[]
    for A in E:
        Q,R=np.linalg.qr(A@Q); s=np.sign(np.diag(R)); Q=Q*s; R=s[:,None]*R; L+=np.log(np.diag(R)); lam.append(R)
    out.append(L/c.H)
    if p==30: Q0=Q.copy()
r=np.mean(out[-20:],0); sd=np.std(out[-20:],0)
# monodromy in the final frame, evaluated per diagonal block: M=Q^T S Q; block (i,i+1) for pairs
Q1=Q; X=Q.copy(); 
for A in E:
    X,R=np.linalg.qr(A@X); 
    s=np.sign(np.diag(R)); X*=s
W=Q1.T@X                      # nearly diagonal +-1 for real multipliers, rotation blocks for pairs
res=dict(name=nm,H=c.H,sg0=c.sg0,kappa=float(c.s.kap),rates=r.tolist(),sd=sd.tolist(),W=np.diag(W).tolist(),nx=c.s.nx); json.dump(res,open(f,'w'))
print(nm,'H %.4f kappa %.5f 1-kappa %.5f nx %d'%(c.H,c.s.kap,1-c.s.kap,c.s.nx)); print(' '.join('%+.4f(%.0e,%+.2f)'%q for q in zip(r,sd,np.diag(W))),flush=True)
