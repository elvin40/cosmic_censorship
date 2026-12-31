"""Stronger property of K_N: is the mass response on C, sigma^j*q(t), positive for every element during the whole next half period?  q(t)=delta log(1+a_C). Prints min over the cone of q(t)/JN(1)(t0) and the phase of the smallest value of q(t)/q_mode(t). usage: keys K delta kap"""
from imgN import *
K=tuple(float(q) for q in sys.argv[2].split(':')); d,kap=float(sys.argv[3]),float(sys.argv[4])
for key in sys.argv[1].split(','):
    c=CN(key); i=c.ph(d); T=c.setN(i); x0=kap*c.rc[i]; X=c.X; P=c.po[:,c.ix]*X; f=T@P; j=c.J@f; e=c.s.o.ev(np.array([x0]))[0]@j; t=f[c.ix]; jj=j[c.ix]; o=X>=x0; w=(X[~o]/x0)[:,None]
    A=np.vstack([(t[o]-K[0]*jj[o])/X[o][:,None],(K[1]*jj[o]-t[o])/X[o][:,None],K[3]*w*e-t[~o],t[~o]-K[2]*w*e]); A/=abs(A).max(1)[:,None]; one=c.s.mean@f
    Q=c.map(i); wq,V=np.linalg.eig(Q); r=V[:,wq.real.argmax()].real; r/=c.s.mean@T@r; s0=np.sign(c.s.th[i][-1]); S=np.eye(c.s.nx); res=[]
    for n in range(c.n+1):
        a=(i+n)%c.n; q=Rm(c.s,a)[-1]@S*s0*(1 if i+n<c.n else c.sg)
        if n%(c.n//50)==0 or n==c.n:
            L=q@P; sol=linprog(L/abs(L).max(),A_ub=-A,b_ub=np.zeros(len(A)),A_eq=one[None],b_eq=[1.],bounds=(-1e6,1e6),method='highs'); res.append((n/c.n,sol.fun*abs(L).max()/(q@r) if sol.status==0 else np.nan,q@r))
        S=c.E[a]@S
    R=np.array(res); b=R[:,1].argmin(); print('case',key,'delta',d,'kap',kap,'min over cone of q(t)/q_mode(t): %.4f at t0+%.2f H; mode q positive at all phases: %s; at end %.4f'%(R[b,1],R[b,0],(R[:,2]>0).all(),R[-1,1]),flush=True)
