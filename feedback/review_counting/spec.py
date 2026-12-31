"""Smooth interiors: zeros of w(p0)-curve(p0) in K; all rates in a complex box by winding number of a Wronskian. Cone side: power series in p of Y (coordinate p, not t); center side: ODE with complex lambda.
Y''+(2a+2-2lam)Y'-2lam a Y=0, '=d/dxi=2q p'(p) d/dp. Control: two matching points, two series lengths, two contour samplings."""
import sys
from css import *
def curve(K,M):                                 # p' u_p = w' order by order, u=w-1
    kap=K/(1-K);a=1/K;A=np.zeros(M);A[0]=1
    for n in range(1,M):                        # residual with A_n=0 and solve linear
        P=np.arange(M)*0.; P[1]=1; m=lambda x,y:np.convolve(x,y)[:M]; w2=m(A,A); Q=2*A+a*w2;Q[0]+=1
        dw=-kap*A+m(P,m(A,a*w2+2*A)-A); dw[0]+=kap; dp=-P-m(m(P,P),Q); r=dw-m(dp,np.r_[np.arange(1,M)*A[1:],0]); A[n]=-r[n]/(n-kap)
    return A
def cone(K,lam,p0,M):
    q=1-K; A=curve(K,M);m=lambda x,y:np.convolve(x,y)[:M];P=np.eye(M)[1];one=np.eye(M)[0];w2=m(A,A);Q=one+2*A+w2/K
    inv=lambda a:(lambda b:[b.__setitem__(n,-np.dot(a[1:n+1],b[n-1::-1][:n])/a[0]) for n in range(1,M)] and b)(np.r_[1/a[0],np.zeros(M-1)])
    d=-one-m(P,Q)                                # p'=p d
    D=lambda f:m(d,np.arange(M)*f)               # d/dl
    S=m(A,one+2*q*P)-K*one; al=2*q*(P+m(D(S),inv(S))-m(D(A),inv(A+K*one)))
    # c1 theta^2 Y+c2 theta Y -2 lam al Y=0, theta=p d/dp; d/dxi=2q d theta
    d2=4*q*q*m(d,d); d1=4*q*q*m(d,np.arange(M)*d)+2*q*m(d,2*al+2*one); e1=2*q*2*d
    lam=np.atleast_1d(lam).astype(complex); y=np.zeros((M,len(lam)),complex); 
    pr=np.ones(len(lam),complex); J=int(np.ceil(2/q))+2
    y[0]=1
    for n in range(1,M):
        r=sum(((n-j)**2*d2[j]+(n-j)*(d1[j]-lam*e1[j]))*y[n-j]-2*lam*al[j]*y[n-j] for j in range(1,n+1)); den=n*n*d2[0]+n*(d1[0]-lam*e1[0]); y[n]=-r/den
        if n<=J: pass
    for j in range(1,J+1): pr=pr*(1+(lam-1)/(q*j))          # removes the simple poles lam=1-qj
    pn=p0**np.arange(M); Y=(pn@y)*pr; dd=2*q*(pn@d); Yp=dd*((np.arange(M)*pn)@y)*pr; return Y,Yp,A@pn
def center(K,lam,p0):
    q=1-K; lam=np.atleast_1d(lam).astype(complex); n=len(lam)
    def f(l,s):
        p=np.exp(s[0].real); b=bg(K,p,s[1].real); Y=s[2:2+n];V=s[2+n:]; return np.r_[b[0]/p,b[3],V/(2*q),((2*lam-2-2*b[6])*V+2*lam*b[6]*Y)/(2*q)]
    x=1e-4; p,w=start(K,x); l0=-np.log(1-x); ev=lambda l,s:s[0].real-np.log(p0); ev.terminal=True
    s=solve_ivp(f,[l0,60],np.r_[np.log(p),w,1+lam*l0/(2*q),lam].astype(complex),method='DOP853',rtol=1e-12,atol=1e-14,events=ev).y[:,-1]; return s[2:2+n],s[2+n:],s[1].real
def W(K,lam,p0=.02,M=45): Y,V,c=cone(K,lam,p0,M); Z,U,w=center(K,lam,p0); return (Y*U-V*Z)
def mism(K,p0,M=45): return center(K,[0.],p0)[2]-curve(K,M)@p0**np.arange(M)
def box(K,x0,x1,H,N,**k):
    t=np.linspace(0,1,N,endpoint=False); z=np.r_[x0+(x1-x0)*t-1j*H,x1-1j*H+2j*H*t,x1+(x0-x1)*t+1j*H,x0+1j*H-2j*H*t]; v=W(K,z,**k); d=np.angle(np.roll(v,-1)/v); return d.sum()/2/np.pi,abs(d).max()
if __name__=='__main__':
    print('smooth values, exact 1/3 and zeros of w-curve, matching at p0=.03 and .015')
    Ks=[]
    for n in range(0,6):
        a,b=n+.03,n+.97; f=lambda ka,p0:mism(ka/(1+ka),p0)*p0**(-ka); g=np.linspace(a,b,48); z=[]
        for p0 in (.03,.015):
            v=[f(x,p0) for x in g]; z.append([brentq(f,g[i],g[i+1],args=(p0,),xtol=1e-13) for i in range(47) if v[i]*v[i+1]<0])
        print('n',n,[['%.10f'%(x/(1+x)) for x in q] for q in z],'sign near left end %+d, right end %+d'%(np.sign(v[0]),np.sign(v[-1])),flush=True); Ks.append(z[0][0]/(1+z[0][0]))
    Ks[0]=1/3
    for n,K in enumerate(Ks):
        S=np.linspace(-.004,2.2,900)+1e-6
        for p0,M in ((.02,45),(.01,30)):
            v=W(K,S,p0=p0,M=M).real; r=[brentq(lambda s:W(K,[s],p0=p0,M=M)[0].real,S[i],S[i+1],xtol=1e-11) for i in range(899) if v[i]*v[i+1]<0]
            print('n %d K %.10f p0 %.3f M %d real rates'%(n,K,p0,M),np.round(r,6),'| winding number, box Re in (-0.1,2.5), |Im|<H (max phase step):',*['H %g: %.4f (%.2f)'%(H,*box(K,-.1 if n<4 else -.02,2.5,H,N,p0=p0,M=M)) for H,N in ((3,400),(3,800),(12,1500))],flush=True)
