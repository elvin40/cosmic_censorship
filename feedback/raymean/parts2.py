"""Exact identity: kap/2-K-T = int (1+k)(Hin-Hout) ds + 1/2 int Dk[eta] ds on the ray V, ds=nu dy/r.
Also the partial mean M(r) of the scaled excess over [0,r] on the ray, and the pointwise excess D(r)=delta_r A/2 - A. Code ref.py, series in the amplitude."""
import sys;sys.path[:0]=['../refcode','../order2','../order_proof','../review_scan']
from core import *;import ref,red
def go(N,R,f):
    v,vp=ref.lin(R,N);A=ref.go(v,vp,np.vstack([f(v)]*2),store=2)[0];q=(N-1)//2;j=N-1;c=np.arange(q)      # cones y=v[2c]
    r,rd=A[c,1,:,j].T;nu,nud=-A[c,2,:,j].T;m,md=A[c,3,:,j].T;y=v[2*c]
    a=2*m/r/(1-2*m/r);ad=(2*md/r-2*m*rd/r**2)/(1-2*m/r)**2                 # a and its label derivative
    lamI=np.zeros(q);Hout=np.zeros(q)
    ky=a*nu/r;kyd=ad*nu/r+a*nud/r-a*nu*rd/r**2;w=2.                 # ref.py: derivatives per unit grid variable, cone spacing 2
    cum=lambda g:np.r_[0,np.cumsum((g[1:]+g[:-1])*w/2)]+0
    K=cum(ky);Kd=cum(kyd)
    # last cell to the center: K_y ~ linear to 0 
    KV=K[-1]+ky[-1]*w/2;KdV=Kd[-1]+kyd[-1]*w/2
    Kr=KV-K;Krd=KdV-Kd;As=Kr+np.log1p(a);Asd=Krd+ad/(1+a)                 # A on the ray and label derivative
    dAdr=np.gradient(As,r);D=.5*(Asd-dAdr*rd)-As                          # excess at fixed radius
    # Hin(s): relative entropy on [0,r]; Hout on the cone
    rr=np.r_[0,r[::-1]];AA=np.r_[0,As[::-1]];DD=np.r_[0,D[::-1]];e=np.exp(AA);tz=lambda g:np.r_[0,np.cumsum(np.diff(rr)*(g[1:]+g[:-1])/2)]
    E=tz(e);Ae=tz(AA*e);Hin=np.zeros_like(E);Hin[1:]=Ae[1:]/E[1:]-np.log(E[1:]/rr[1:]);M=np.zeros_like(E);M[1:]=tz(DD*e)[1:]/E[1:];Hin=Hin[1:][::-1];M=M[1:][::-1]
    for i in c:
        ro=A[i,1,0,2*i:];mo=A[i,3,0,2*i:];ro=ro-ro[0];Z=np.where(ro>0,ro,1);Nn=1-2*mo/Z
        # g from dM/(N r)=theta^2 dr/r
        x=1/(Nn*Z);x[0]=0;L=np.r_[0,np.cumsum(np.diff(2*mo)*(x[1:]+x[:-1])/2)];g=np.exp(L);t=lambda g:np.sum(np.diff(ro)*(g[1:]+g[:-1])/2);Hout[i]=t(L*g)/t(g)-np.log(t(g)/ro[-1])
    ds=nu/r;I=lambda g:np.sum((g[1:]+g[:-1])*w/2)+g[-1]*w/2
    T=I(np.exp(-K)*nu*((1+a)*np.log1p(a)-a))/v[-1];gap=KdV/2-KV-T
    p1=I(ds*(1+a)*(Hin-Hout));kdot=.5*(ad+0)                                # Dk[hdot]/2 at the same label; total int = d/dt int k ds
    khh=(1+a)*np.log1p(a)-(1+a)*Hout                                       # Dk[h]/2
    p2=KdV/2-I(ds*khh)
    s=slice(0,int(.97*q));return KV,gap,p1,p2,I(ds*(1+a)*Hin),I(ds*(1+a)*Hout),M[s].min(),y[s][np.argmin(M[s])],D[s].min(),y[s][np.argmin(D[s])]
if __name__=='__main__':
    print('data x N |  K, gap, part1, part2, (gap-p1-p2)/gap | intHin intHout | min partial mean (y) | min pointwise excess (y)')
    for nm,f0 in red.FAM.items():
        for R in ((3.,) if nm!='one' else (3.,1.5)):
            v=np.linspace(0,R,401);s=thr(v,f0(v))
            for x in (.1,.5,.9,.99):
                for N in (401,801):
                    q=go(N,R,lambda v:x*s*f0(v));print('%-6s %.1f %.2f %d | %.3e %.4e %.4e %.4e %.4f | %.3e %.3e | %.3e (%.2f) | %.3e (%.2f)'%(nm,R,x,N,q[0],q[1],q[2],q[3],(q[1]-q[2]-q[3])/q[1],*q[4:]),flush=True)
