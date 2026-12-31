"""Closed trapped spheres enclosing O in the slice w=r+2cxy=1 (spacelike where lambda=r+eps S>0) of the two-parameter family S=eps rho^2+c rho^2 cos 2psi.
Surface: disc sigma=+-Z0 for rho<rho1, then tilt angle a from 0 to pi/2 with d rho/d a = beta rho cos a. Mean curvature vector H must be timelike and past directed."""
import numpy as np, sympy as sp, sys
r,x,y,s,e,c=sp.symbols('r x y s e c',real=True); X=(r,x,y,s)
S=e*(x*x+y*y)+c*(x*x-y*y); D=r*r+S*S
f=-(e*(x*x+y*y)+c*(x*x-y*y))         # B = rho^2 * f dpsi = f (x dy - y dx); check curl
B=[0,-y*f,x*f]; assert sp.expand(sp.diff(B[2],x)-sp.diff(B[1],y)+4*S)==0
l=[0,B[1],B[2],1]; W=[1,-sp.diff(S,y),sp.diff(S,x),0]
g=sp.Matrix(4,4,lambda i,j:(D if i==j and i in(1,2) else 0)+sp.Rational(1,2)*(l[i]*W[j]+l[j]*W[i])+(r+e*S)/D*l[i]*l[j])
gf=sp.lambdify((r,x,y,e,c),g,'numpy'); dgf=sp.lambdify((r,x,y,e,c),[[[sp.diff(g[i,j],k) for k in X] for j in range(4)] for i in range(4)],'numpy')
def Hvec(P,Pa,Pb,Paa,Pab,Pbb,ep,cc):
    G=np.array(gf(*P[:3],ep,cc),float); d=np.array(dgf(*P[:3],ep,cc),float); Gi=np.linalg.inv(G)
    Gam=.5*(d+d.transpose(0,2,1)-np.einsum('bca->abc',d)); Gu=np.einsum('am,mbc->abc',Gi,Gam)
    E=np.array([Pa,Pb]); h=E@G@E.T; hi=np.linalg.inv(h); dd=[[Paa,Pab],[Pab,Pbb]]
    H=sum(hi[i,j]*(dd[i][j]+np.einsum('abc,b,c',Gu,E[i],E[j])) for i in(0,1) for j in(0,1)); H=H-sum(hi[i,j]*(H@G@E[j])*E[i] for i in(0,1) for j in(0,1))
    return H@G@H,H,np.linalg.eigvalsh(h).min(),(r_:=P[0]+ep*(ep*(P[1]**2+P[2]**2)+cc*(P[1]**2-P[2]**2)))
def test(ep,cc,rho1,beta,na=24,nb=16):
    worst=-1e99; ok=True; mn=1e9
    pts=[]
    for rh in np.linspace(.02,rho1,14): pts+= [(rh,'d',1,0,0,0)]
    for a in np.linspace(0,np.pi/2,na):
        rh=rho1*np.exp(beta*np.sin(a)); pts.append((rh,'c',a,0,0,0))
    for q in pts:
        for b in np.linspace(0,np.pi,nb,endpoint=False)+.01:
            C,Sn=np.cos(b),np.sin(b); rh=q[0]
            if q[1]=='d': r1,r2,z1,z2=1.,0.,0.,0.
            else:
                a=q[2]; r1=beta*rh*np.cos(a); r2=beta*r1*np.cos(a)-beta*rh*np.sin(a)
                # sigma' = sin a * beta*rho * ratio, ratio=sqrt(g_rr/g_zz) of the c=0 metric at r=1
                gz=(1+ep**2*rh**2)/(1+ep**2*rh**4); gp=rh**2*(1+ep**2*rh**4)/(1+ep**2*rh**2); A=ep*rh**2*(rh**2-1)/(1+ep**2*rh**2)
                rat=lambda R:np.sqrt((1+ep**2*R**4)/((1+ep**2*R**2)/(1+ep**2*R**4)/(1+ (1+ep**2*R**2)/(1+ep**2*R**4)*(ep*R**2*(R**2-1)/(1+ep**2*R**2))**2/(R**2*(1+ep**2*R**4)/(1+ep**2*R**2)))))
                zf=lambda R,t:-np.sin(t)*beta*R*rat(R); z1=zf(rh,a); z2=(zf(rh+1e-5*r1,a+1e-5)-zf(rh-1e-5*r1,a-1e-5))/2e-5
            s2,c2=np.sin(2*b),np.cos(2*b)
            P=[1-cc*rh**2*s2,rh*C,rh*Sn,0]; Pa=[-2*cc*rh*r1*s2,r1*C,r1*Sn,z1]; Pb=[-2*cc*rh**2*c2,-rh*Sn,rh*C,0]; Paa=[-2*cc*(r1*r1+rh*r2)*s2,r2*C,r2*Sn,z2]; Pab=[-4*cc*rh*r1*c2,-r1*Sn,r1*C,0]; Pbb=[4*cc*rh**2*s2,-rh*C,-rh*Sn,0]
            HH,H,hm,sm=Hvec(*[np.array(v,float) for v in (P,Pa,Pb,Paa,Pab,Pbb)],ep,cc)
            H0=H[0]; ok&=(HH<0)&(H0+2*cc*(P[1]*H[2]+P[2]*H[1])>0)&(hm>0)&(sm>0); worst=max(worst,HH)
    return bool(ok),worst
if __name__=='__main__':
    for ep in (0,.05,.1,.3,.6,1,2,3,5):
        for fr in ((0,.3,.6,.9,1.2,2) if ep else (0,.03,.1,.3,1)):
            cc=fr*ep**2/np.sqrt(1+ep**2) if ep else fr
            res=[(rho1,beta) for rho1 in (1.5,2,3,5,8,15) for beta in (.5,1,2,3,5) if test(ep,cc,rho1,beta,10,6)[0]]
            print(ep,round(cc,4),'eps^2/sqrt(1+eps^2)=',round(ep**2/np.sqrt(1+ep**2),4),'trapped sphere found' if res else 'not found',res[:1], test(ep,cc,*res[0]) if res else '',flush=True)
