"""(1) exact equations for p=psi_x and N against the stored full linearization L (C label: b=b_c-b_c(1)); (2) front: common factor of delta mu/D on both sides; Riccati function W and the coefficient of the equation for E."""
from coop import *
def chk(key,d):
    c=CN(key); s=c.s; i=c.ph(d); x=s.x; o=(x>.05*c.rc[i]); D_=s.o.D; n=s.m; dt=s.H/n
    for nm,psi in (('smooth1',np.tanh(x/c.rc[i])**2*np.cos(x)),('smooth2',np.sqrt(x*x+c.rc[i]**2)+.3*np.sin(3*x))):
        th=s.th[i]; B=s.B[i]; a=s.G[i]/B-1; xi=s.o.xi; h=s.hs[i]; hx=D_@h; sg=x*hx; tp=sg-th; A=s.o.A; z=zeta(s,i)
        p=D_@psi; tau=psi-A@psi; m=Rm(s,i)@psi; bc=s.o.I@(((1+a)*m)*xi); b=bc-bc[np.argmax(x)]; X=np.where(x>0,x,1)
        Ch=(a-1)*(sg+a*th)+x*(D_@sg)+a*tp+(1+a)*(th**2-a)*th
        rhs=(B-x)*(D_@p)+(2*a*B/X-1)*p+B/X**2*(3*((1+a)*th**2-a)*tau+(1+a)*(2*sg-3*th+th**3)*m+Ch*b); lhs=D_@(s.L[i]@psi)
        Nof=lambda j:2*s.th[j][:,None]*s.Th-(s.G[j]/s.B[j]-1)[:,None]*Rm(s,j)
        Nt=(Nof((i-2)%n)-8*Nof((i-1)%n)+8*Nof((i+1)%n)-Nof((i+2)%n))/(12*dt)@psi+Nof(i)@(s.L[i]@psi); N=Nof(i)@psi
        Z=-(s.o.I@((B*(tau+(1+a)*z*m))*xi))/B; Ac=(1+a)*(2*th**2+z**2)-1-2*a; C=a*(th**2+z**2)+2*th*(tp+z); T=np.where(abs(th)>0,th,1)
        r2=(B-x)*(D_@N)+B/X*((2*a+z/T)*N+Ac*m+(th+a*z)*(2*Z+m/T)+C*b)
        print('  sol %s d %.1f %s: p eq max error %.1e (scale %.1e) ; N eq %.1e (scale %.1e)'%(key,d,nm,abs(lhs-rhs)[o].max(),abs(lhs)[o].max(),abs(Nt-r2)[o].max(),abs(Nt)[o].max()))
if __name__=='__main__':
    for k in ('2','3','4'): chk(k,1.); chk(k,2.)
    import sympy as sp
    src=open(D+'/../cone_uniform/front.py').read().split('disp=')[0]; exec(src)
    a=ratio(-1,1)[0]; b=ratio(1,1)[0]; dp=R(3,4)*((k-1)**2+2)
    red=lambda e:sp.factor(sp.simplify(sp.rem(sp.numer(sp.together(e)),m**2-dp,m)/sp.rem(sp.denom(sp.together(e)),m**2-dp,m)))
    print('a/(m+3/2):',red(a/(m+R(3,2)))); print('b/(3/2-m):',red(b/(R(3,2)-m)))
    for K in (R(1,3),R(3,2),R(5,2),R(3)): mm=sp.sqrt(dp.subs(k,K)); print('   k',K,[sp.N(e.subs(k,K).subs(m,mm),8) for e in (a/(m+R(3,2)),b/(R(3,2)-m))])
    y=np.linspace(-12,12,240001); W=np.empty_like(y); W[0]=1.5; h=y[1]-y[0]; V_=lambda t:.25/np.cosh(t)**2; f=lambda t,w:V_(t)+2.25-w*w
    for j in range(len(y)-1): k1=f(y[j],W[j]); k2=f(y[j]+h/2,W[j]+h/2*k1); k3=f(y[j]+h/2,W[j]+h/2*k2); k4=f(y[j+1],W[j]+h*k3); W[j+1]=W[j]+h/6*(k1+2*k2+2*k3+k4)
    print('W range',W.min(),W.max(),'coefficient of E: 3/2+V-2W prime: min',(1.5+V_(y)-2*(V_(y)+2.25-W*W)).min())
