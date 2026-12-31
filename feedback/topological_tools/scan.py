"""Dilation-invariant scalars F and their derivative along the leading mode v at every phase (sup-normalized v). Point selection by A(x)=int_0^x a dx/x=log(gbar(x)/gbar(0)) (strictly increasing).
G(l)=log(1+a) where A=l ; (int_0^x theta^2 dx/x = A+log(1+a), so it gives the same test.) reports min and max over the period of dF(v), after a common sign (fixed by m at the maximum of a at t0)."""
from modes import *
def parts(r):
    h,d,A,x=r['hs'],r['d'],r['A'],r['x']; xi=np.r_[0,1/x[1:]]; th,a,m=fields(r); tau=d-d@A.T
    J=((th*th*xi)@A.T)*x; dJ=((2*th*tau*xi)@A.T)*x; L=((a*xi)@A.T)*x; dL=(((1+a)*m*xi)@A.T)*x; return th,a,m,J,dJ,L,dL
if __name__=='__main__':
    for nm in sys.argv[1:]:
        r=comp(nm); th,a,m,J,dJ,L,dL=parts(r); n=len(a)-1; j=np.arange(n+1); k=1+a[:,1:].argmax(1); s=np.sign(m[0,k[0]]); x=r['x']
        ls=np.linspace(.05,.98*L[:,-1].min(),25); R=[]
        for l in ls:
            row=[]
            for i in range(n+1):
                q=lambda f:np.interp(l,L[i],f[i]); sh=q(dL)/q(a); row.append((s*(q(m)-(q(th)**2-q(a))*sh),np.interp(l,L[i],x)))
            R.append(np.array(row))
        R=np.array(R); g=R[:,:,0]
        for lab,y in (('G',g),):
            lo=y.min(1); b=lo.argmax(); ok=ls[lo>0]; print('%-7s %s: best level %.3f (x in [%.3f,%.3f]): min %.4f max %.4f ; positive at all phases for levels %s (range tested 0.05..%.2f)'%(nm,lab,ls[b],R[b,:,1].min(),R[b,:,1].max(),lo[b],y[b].max(),'none' if not len(ok) else '%.2f..%.2f (%d of 25)'%(ok.min(),ok.max(),len(ok)),ls[-1]),flush=True)
