"""Leading mode of the loops of loops.py: gap, sign of the mass response at C (fixed label) and of the central redshift response over the half period, in the continuing sign frame. usage: loops_lead.py"""
from loops import *
def lead(g,h,lab):
    J=g.o.rhs(h,True)[1]; e=H/g.n/2; I=np.eye(g.o.nx); W=np.linalg.solve(I-e*J,I+e*J); M=I
    for w in W: M=w@M
    Q=M[1:,1:]-M[:1,1:]; r,V=np.linalg.eig(Q); o=np.argsort(-abs(r)); r=r[o]; A=g.o.A; xi=g.o.xi; x=g.o.x
    if abs(r[0].imag)>1e-6: print(lab,'rates',np.round(np.log(abs(r[:3]))/H,3),'leading multiplier not real:',np.round(r[0],3)); return
    v=np.r_[0,V[:,o[0]].real]; q=[];dA=[]
    for i,w in enumerate(W):
        th=h[i]-A@h[i]; y=w@v; vm=(v+y)/2; tau=vm-A@vm; G=np.exp(x*(A@(th*th*xi))); gb=A@G; U=x*(A@(2*th*tau*xi)); m=U-(A@(G*U))/gb; q.append(m[-1]/abs(tau).max()); a=G/gb-1; dA.append((g.o.I@((1+a)*m*xi))[-1]/abs(tau).max()); v=y/abs(y).max()
    q=np.array(q); s=np.sign(q.sum()); print(lab,'rates',np.round(np.log(abs(r[:3]))/H,3),'sign of leading multiplier %+d'%np.sign(r[0].real),'| response of log(1+a) at C / sup|tau|: [%.3f,%.3f]'%((s*q).min(),(s*q).max()),'| response of int a dx/x on [0,1]: [%.3f,%.3f]'%((s*np.array(dA)).min(),(s*np.array(dA)).max()),'| theta_C [%.2f,%.2f]'%((h-h@A.T)[:,-1].min(),(h-h@A.T)[:,-1].max()),flush=True)
if __name__=='__main__':
    g=Grid(4,18,400)
    for s in (.5,.54,.56,.58,.6,.8,1.): lead(g,s*g.h0,'amplitude %.2f'%s)
    p=np.load(D+'/data/loop2.npz')['p']; lead(g,g.h0+g.basis(p,14,12),'loop2')
